"""Shared fixtures: the governed backend stack over a mocked transport.

Every outbound request in this suite goes through ``httpx.MockTransport``;
nothing here reaches a network or a live Frigate instance. The catalog tools
are registered on the server under their production names
(``frigate_<method>_<path slug>``), exactly as the connector serves them.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import httpx
import pytest
from fastmcp import FastMCP

ORIGIN = "https://frigate.example.invalid/api"
TOKEN_ENV = "FRIGATE_MCP_FIXTURE_TOKEN"
FIXTURE_TOKEN = "synthetic-fixture-token"  # sanitizer:ignore - synthetic fixture value; the suite mocks every transport


class Recorder:
    """The transport's view: every request received, and the reply to give."""

    def __init__(self, respond: Callable[[httpx.Request], httpx.Response]) -> None:
        self.requests: list[httpx.Request] = []
        self.respond = respond

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        return self.respond(request)

    @property
    def request_count(self) -> int:
        return len(self.requests)

    def clear(self) -> None:
        self.requests.clear()


def json_reply(
    payload: Any = None, status: int = 200
) -> Callable[[httpx.Request], httpx.Response]:
    """A respond callable answering every request with one JSON payload."""
    body = {} if payload is None else payload

    def respond(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status, json=body)

    return respond


@pytest.fixture
def backend(monkeypatch):
    """Build the governed backend server over a fake transport.

    ``make(respond, **knobs)`` returns ``(server, recorder)``. Knobs map onto
    the operator settings and the governance gate: ``configured``,
    ``allow_writes``, ``refusal``, ``validate_output``, ``base_url``,
    ``token_ref``.
    """
    from frigate_mcp import auth
    from frigate_mcp.backend import Gate, register_backend

    monkeypatch.setattr(auth, "load_config", lambda: None)
    monkeypatch.setenv(TOKEN_ENV, FIXTURE_TOKEN)

    def make(
        respond: Callable[[httpx.Request], httpx.Response],
        *,
        allow_writes: bool = False,
        configured: bool = True,
        refusal: str | None = None,
        validate_output: bool = True,
        base_url: str = ORIGIN,
        token_ref: str | None = f"env://{TOKEN_ENV}",
    ):
        if configured:
            monkeypatch.setenv("FRIGATE_MCP_BASE_URL", base_url)
        else:
            monkeypatch.delenv("FRIGATE_MCP_BASE_URL", raising=False)
        if token_ref is None:
            monkeypatch.delenv("FRIGATE_MCP_API_KEY", raising=False)
        else:
            monkeypatch.setenv("FRIGATE_MCP_API_KEY", token_ref)
        settings = auth.frigate_settings()
        recorder = Recorder(respond)
        client = auth.build_client(
            settings, transport=httpx.MockTransport(recorder.handler)
        )
        server = FastMCP("frigate-mcp-under-test")
        register_backend(
            server,
            client,
            Gate(configured=configured, allow_writes=allow_writes, refusal=refusal),
            validate_output=validate_output,
        )
        return server, recorder

    yield make
    auth.close_client()


@pytest.fixture
def governed(monkeypatch):
    """Build governed clients (no server) over a fake transport.

    ``make(respond, **knobs)`` returns ``(client, recorder)``; the knobs are
    the operator settings only. Used by the credential, bound and media
    tests that exercise the client layer directly.
    """
    from frigate_mcp import auth

    monkeypatch.setattr(auth, "load_config", lambda: None)
    monkeypatch.setenv(TOKEN_ENV, FIXTURE_TOKEN)

    def make(
        respond: Callable[[httpx.Request], httpx.Response],
        *,
        configured: bool = True,
        base_url: str = ORIGIN,
        token_ref: str | None = f"env://{TOKEN_ENV}",
        allow_writes: bool = False,
        allow_plaintext: bool = False,
    ):
        if configured:
            monkeypatch.setenv("FRIGATE_MCP_BASE_URL", base_url)
        else:
            monkeypatch.delenv("FRIGATE_MCP_BASE_URL", raising=False)
        if token_ref is None:
            monkeypatch.delenv("FRIGATE_MCP_API_KEY", raising=False)
        else:
            monkeypatch.setenv("FRIGATE_MCP_API_KEY", token_ref)
        monkeypatch.setenv("FRIGATE_MCP_ALLOW_WRITES", str(allow_writes))
        monkeypatch.setenv("FRIGATE_MCP_ALLOW_PLAINTEXT", str(allow_plaintext))
        settings = auth.frigate_settings()
        recorder = Recorder(respond)
        client = auth.build_client(
            settings, transport=httpx.MockTransport(recorder.handler)
        )
        return client, recorder

    yield make
    auth.close_client()
