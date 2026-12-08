"""The served backend description and the names derived from it (R001).

Tool names are deterministic path derivatives -- ``<method>_<path slug>`` --
so the served surface can be checked against the published catalog without
reimplementing the provider. Long names are shortened with a sha256 suffix
inside the MCP name limit, less the namespace prefix; the pin has no
collisions, and the catalog-parity test asserts uniqueness over all
operations.
"""

from __future__ import annotations

import hashlib
import re
from functools import cache
from typing import Any

__all__ = [
    "CLASS_KEY",
    "NAMESPACE",
    "backend_document",
    "file_parts",
    "operation_classes",
    "operation_count",
    "operation_id",
    "served_names",
    "tool_names",
]

from .backend_spec import CLASS_KEY, METHODS

NAMESPACE = "frigate"


@cache
def backend_document() -> dict[str, Any]:
    """The backend description, repaired from the pinned document at first use."""
    from .backend_spec import served_document

    return served_document()


def _operations() -> list[tuple[str, str, str, dict[str, Any]]]:
    """``(operationId, method, path, operation)`` in document order."""
    found = []
    for path, item in backend_document()["paths"].items():
        for method in METHODS:
            operation = item.get(method)
            if isinstance(operation, dict) and "operationId" in operation:
                found.append((operation["operationId"], method, path, operation))
    return found


def operation_count() -> int:
    """The number of operations the backend document describes."""
    return len(_operations())


@cache
def operation_classes() -> dict[str, str]:
    """operationId -> ``read`` or the governance class of the write."""
    return {op_id: operation[CLASS_KEY] for op_id, _, _, operation in _operations()}


@cache
def file_parts() -> dict[str, frozenset[str]]:
    """operationId -> the multipart fields carried as base64 text."""
    schemas = backend_document()["components"]["schemas"]
    parts = {}
    for op_id, _, _, operation in _operations():
        content = operation.get("requestBody", {}).get("content", {})
        schema = content.get("multipart/form-data", {}).get("schema", {})
        ref = schema.get("$ref") if isinstance(schema, dict) else None
        if ref:
            schema = schemas.get(ref.rsplit("/", 1)[1], {})
        names = frozenset(
            name
            for name, prop in schema.get("properties", {}).items()
            if isinstance(prop, dict) and prop.get("contentEncoding") == "base64"
        )
        if names:
            parts[op_id] = names
    return parts


#: The longest served name: the MCP limit, less the namespace prefix.
MAX_NAME = 64 - len(NAMESPACE) - 1


def _slug(path: str) -> str:
    slugged = re.sub(r"[^0-9A-Za-z]+", "_", path.strip("/"))
    slugged = re.sub(r"_+", "_", slugged).strip("_").lower()
    # The document's root path slugs to nothing; the provider would strip the
    # trailing underscore off ``get_``, so the catalog names it explicitly.
    return slugged or "root"


def _short(name: str) -> str:
    if len(name) <= MAX_NAME:
        return name
    digest = hashlib.sha256(name.encode()).hexdigest()[:6]
    return f"{name[: MAX_NAME - 7].rstrip('_')}_{digest}"


@cache
def tool_names() -> dict[str, str]:
    """operationId -> tool name (before the namespace), shortened when long."""
    return {
        op_id: _short(f"{method}_{_slug(path)}")
        for op_id, method, path, _ in _operations()
    }


@cache
def served_names() -> dict[str, str]:
    """operationId -> the tool name the connector serves, namespace applied.

    The tools are registered on the connector server itself under these
    names, so the served surface is the server's own (the connector-surface
    probe counts it); the namespace is part of the name, never of a mount.
    """
    return {op_id: f"{NAMESPACE}_{name}" for op_id, name in tool_names().items()}


@cache
def _operations_by_name() -> dict[str, str]:
    return {name: op_id for op_id, name in tool_names().items()}


def operation_id(tool_name: str) -> str:
    """The operationId behind a tool name, namespaced or not."""
    prefix = f"{NAMESPACE}_"
    name = tool_name[len(prefix) :] if tool_name.startswith(prefix) else tool_name
    return _operations_by_name().get(name, name)
