"""The backend API as one typed tool per operation (CONN-FRIGATE-MCP-R001).

fastmcp's OpenAPI provider turns the pinned published document (repaired in
memory by ``backend_spec.normalize``) into tools named
``frigate_<method>_<path slug>``. ``register_backend`` registers those tools
directly on the connector server, so the served surface is the server's own:
every tool is counted where any reader counts tools, and the namespace is
part of each name rather than of a mount. The tools run through the governed
client from ``auth.build_client``, so the governance middleware sees only
backend calls.

Governance (CONN-FRIGATE-MCP-R007): every call is refused with a typed
result while the backend is not configured or its settings are unusable;
every write needs the operator's write switch and a confirmation (elicited,
or ``confirm=true``), and every write decision is written to the audit log.

Effects (CONN-FRIGATE-MCP-R012): :mod:`frigate_mcp.effects` declares each tool
at registration. A GET it declares destructive needs the same confirmation,
decided by the SDK guard; it changes nothing, so it needs no write switch.
"""

from __future__ import annotations

import base64
import binascii
import copy
import logging
import warnings
from dataclasses import dataclass
from typing import Any

import mcp.types as mt
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from fastmcp.server.middleware import Middleware, MiddlewareContext
from fastmcp.server.providers.openapi import OpenAPIProvider
from fastmcp.server.providers.openapi.routing import HTTPRoute
from fastmcp.tools import Tool, ToolResult
from mcp.types import InputRequiredResult
from scion_sdk.mcp.confirmation import confirmation_refusal, ctx_confirm_destructive
from scion_sdk.mcp.destructive import guard_destructive

from .backend_catalog import (
    CLASS_KEY,
    NAMESPACE,
    backend_document,
    file_parts,
    operation_classes,
    operation_count,
    operation_id,
    served_names,
    tool_names,
)
from .effects import DESTRUCTIVE_READS, declare_effect
from .error_authority import FRIGATE_CONFIG_INVALID, FRIGATE_NOT_CONFIGURED

__all__ = [
    "CLASS_KEY",
    "CONFIRM_PARAMETER",
    "FRIGATE_CONFIG_INVALID",
    "FRIGATE_NOT_CONFIGURED",
    "NAMESPACE",
    "WRITES_DISABLED",
    "BackendGovernance",
    "Gate",
    "backend_document",
    "build_provider",
    "file_parts",
    "operation_classes",
    "operation_count",
    "operation_id",
    "register_backend",
    "tool_names",
]

CONFIRM_PARAMETER = "confirm"
WRITES_DISABLED = "WRITES_DISABLED"
INVALID_UPLOAD = "INVALID_UPLOAD"

CONFIRM_SCHEMA = {
    "type": "boolean",
    "default": False,
    "description": (
        "Explicitly confirm this call. Needed only when the client cannot "
        "answer a confirmation prompt."
    ),
}

REFUSAL_SCHEMA = {
    "type": "object",
    "properties": {
        "cancelled": {"const": True},
        "operation": {"type": "string"},
        "reason": {"type": "string"},
        "write_class": {"type": "string"},
    },
    "required": ["cancelled", "operation"],
}

_audit = logging.getLogger("frigate_mcp.audit")


def _write_class(route: HTTPRoute) -> str:
    return str(route.extensions.get(CLASS_KEY, "write"))


def _component(route: HTTPRoute, component: Any) -> None:
    """Tag each tool with its class and admit the refusal in its replies."""
    if not isinstance(component, Tool):
        return
    component.tags = set(component.tags) | {"backend", _write_class(route)}
    if component.output_schema is not None:
        # A governance refusal is a valid typed result of every tool, so the
        # output schema admits it beside the operation's own response schema.
        # The pin's response schemas carry no enums (verified), so no widening
        # beyond the refusal alternative is needed.
        schema = copy.deepcopy(component.output_schema)
        output = {k: v for k, v in schema.items() if k != "$defs"}
        widened: dict[str, Any] = {"type": "object", "anyOf": [output, REFUSAL_SCHEMA]}
        if "$defs" in schema:
            widened["$defs"] = schema["$defs"]
        component.output_schema = widened


def _refusal(operation: str, reason: str, klass: str) -> ToolResult:
    payload = {
        "cancelled": True,
        "operation": operation,
        "reason": reason,
        "write_class": klass,
    }
    return ToolResult(structured_content=payload)


def _decode_files(operation: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """Turn base64 file parts of an upload into binary multipart parts."""
    decoded = dict(arguments)
    for name in file_parts().get(operation, ()):
        if not isinstance(decoded.get(name), str):
            continue
        try:
            content = base64.b64decode(decoded[name], validate=True)
        except binascii.Error as exc:
            raise ToolError(f"{INVALID_UPLOAD}: {name} is not base64") from exc
        decoded[name] = (name, content, "application/octet-stream")
    return decoded


@dataclass(frozen=True)
class Gate:
    """The operator's switches the governance applies."""

    configured: bool
    allow_writes: bool
    #: The refusal code every call answers with; set when the settings are
    #: present but unusable (``FRIGATE_CONFIG_INVALID``).
    refusal: str | None = None


class BackendGovernance(Middleware):
    """Typed refusals and audit for every backend call."""

    def __init__(self, gate: Gate) -> None:
        self.configured = gate.configured
        self.allow_writes = gate.allow_writes
        self.refusal = gate.refusal

    async def on_call_tool(
        self,
        context: MiddlewareContext[mt.CallToolRequestParams],
        call_next,
    ):
        operation = operation_id(context.message.name)
        name = f"{NAMESPACE}_{tool_names().get(operation, operation)}"
        klass = operation_classes().get(operation)
        if klass is None:
            return await call_next(context)
        arguments = dict(context.message.arguments or {})
        confirm = arguments.pop(CONFIRM_PARAMETER, False) is True
        if self.refusal is not None:
            return _refusal(name, self.refusal, klass)
        if not self.configured:
            return _refusal(name, FRIGATE_NOT_CONFIGURED, klass)
        if klass == "read":
            if name not in DESTRUCTIVE_READS:
                return await call_next(context)
            return await self._destructive_read(
                context, call_next, name, arguments, confirm
            )
        return await self._write(
            context, call_next, operation, klass, arguments, confirm
        )

    async def _destructive_read(self, context, call_next, name, arguments, confirm):
        ctx = context.fastmcp_context
        refused = await guard_destructive(ctx, name, arguments, confirm=confirm)
        if isinstance(refused, InputRequiredResult):
            return refused
        if refused is not None:
            _audit.info("unconfirmed", extra={"tool": name, "write_class": "read"})
            return ToolResult(structured_content={**refused, "write_class": "read"})
        context.message.arguments = arguments
        _audit.info("sent", extra={"tool": name, "write_class": "read"})
        return await call_next(context)

    async def _write(self, context, call_next, operation, klass, arguments, confirm):
        name = f"{NAMESPACE}_{tool_names()[operation]}"
        ctx = context.fastmcp_context
        if not self.allow_writes:
            _audit.info(
                "refused",
                extra={"tool": name, "write_class": klass, "reason": WRITES_DISABLED},
            )
            return _refusal(name, WRITES_DISABLED, klass)
        decision = await ctx_confirm_destructive(
            ctx, name, confirmation_arguments=arguments, explicit_confirm=confirm
        )
        if isinstance(decision, InputRequiredResult):
            return decision
        if decision is not True:
            _audit.info("unconfirmed", extra={"tool": name, "write_class": klass})
            payload = confirmation_refusal(ctx, name)
            payload["write_class"] = klass
            return ToolResult(structured_content=payload)
        context.message.arguments = _decode_files(operation, arguments)
        _audit.info("sent", extra={"tool": name, "write_class": klass})
        return await call_next(context)


def build_provider(client: Any, *, validate_output: bool = True) -> OpenAPIProvider:
    """The catalog provider: one tool per operation, named as it is served.

    ``validate_output=False`` builds the same surface with permissive output
    schemas; the catalog-parity tests use it to dispatch every operation
    against a plain fake backend without synthesizing 179 conforming bodies.
    """
    with warnings.catch_warnings():
        # The SDK's governed client is the httpx client fastmcp still accepts
        # through its documented deprecation bridge; scion-sdk 0.15.x has no
        # governed httpx2 client builder yet, so the bridge is the only way to
        # keep SDK governance (TLS, retry policy, bounds) on the wire. The
        # filter is scoped to that one warning; every other warning stays.
        # Unblock plan: drop the filter when scion-sdk ships a governed
        # httpx2 client builder and the provider takes it natively.
        warnings.filterwarnings(
            "ignore",
            message=".*httpx.AsyncClient.*deprecated",
            category=DeprecationWarning,
        )
        return OpenAPIProvider(
            backend_document(),
            client=client,
            mcp_component_fn=_component,
            mcp_names=served_names(),
            validate_output=validate_output,
        )


def register_backend(
    mcp: FastMCP, client: Any, gate: Gate, *, validate_output: bool = True
) -> None:
    """Register every catalog tool and the governance on ``mcp`` itself.

    Each tool is registered as :func:`frigate_mcp.effects.declare_effect`
    serves it.

    The provider pre-creates its tools at construction and truncates long
    names to its own convention; each tool is renamed to the served name the
    catalog derives and registered directly on the server (never through a
    mounted sub-server), so the tools the server serves are exactly the tools
    the catalog describes, readable from the server alone the way the
    connector-surface standard counts them. Each tool holds its own client,
    route and director references, so the provider itself is not kept.
    """
    provider = build_provider(client, validate_output=validate_output)
    served = served_names()
    for tool in provider._tools.values():
        # The served name comes from the catalog, keyed by the route's
        # operation id; the provider's own truncation never reaches the wire.
        tool.name = served[tool._route.operation_id]
        mcp.add_tool(
            declare_effect(
                tool,
                method=tool._route.method,
                refusal=REFUSAL_SCHEMA,
                confirm=(CONFIRM_PARAMETER, CONFIRM_SCHEMA),
            )
        )
    mcp.add_middleware(BackendGovernance(gate))
