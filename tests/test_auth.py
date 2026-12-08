"""Credential boundary (R002): server-side references, cookie placement.

The Frigate token resolves server-side from an ``env://`` or ``openbao://``
reference through the SDK credential API and travels only as the
``frigate_token`` cookie. A literal is refused by the grammar, plaintext
credential traffic needs the operator switch, no tool schema accepts a
credential, and committed environment files hold references only.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import httpx
import pytest
from fastmcp import Client, FastMCP
from scion_sdk.credentials.references import (
    SecretReferenceError,
    parse_secret_reference,
)
from scion_sdk.credentials.resolver import CredentialUnavailableError

from frigate_mcp import auth
from frigate_mcp.auth import (
    PLACEHOLDER_ORIGIN,
    TOKEN_COOKIE,
    FrigateCookieAuth,
    FrigateSettings,
    build_client,
    frigate_auth,
)
from frigate_mcp.backend import register_backend
from frigate_mcp.error_authority import FRIGATE_CONFIG_INVALID

from .conftest import FIXTURE_TOKEN, ORIGIN, TOKEN_ENV

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R002")

ROOT = Path(__file__).resolve().parent.parent

#: The connector's own credential plumbing never appears as a tool argument:
#: no top-level parameter may carry these names. (The published catalog does
#: define caller-owned business parameters with credential-ish words --
#: ``api_key`` on ``POST /genai/probe`` is the caller's GenAI provider key and
#: ``token`` on ``GET /auth/first_time_login`` is the NVR's one-time setup
#: token -- catalog parity owns both; they are never the connector's token.)
FORBIDDEN_CREDENTIAL_NAMES = frozenset(
    {
        "frigate_token",
        "cookie",
        "authorization",
        "credential",
        "credentials",
        "secret",
    }
)


def make_settings(
    base_url: str = ORIGIN,
    token_ref: str = f"env://{TOKEN_ENV}",
    *,
    allow_writes: bool = False,
    allow_plaintext: bool = False,
) -> FrigateSettings:
    settings = FrigateSettings.__new__(FrigateSettings)
    settings.base_url = base_url
    settings.token_ref = token_ref
    settings.allow_writes = allow_writes
    settings.allow_plaintext = allow_plaintext
    return settings


async def test_reference_resolves_and_the_cookie_travels(backend):
    server, recorder = backend(lambda request: httpx.Response(200, json=[]))
    async with Client(server) as mc:
        await mc.call_tool("frigate_get_events", {})
    assert recorder.request_count == 1
    cookie = recorder.requests[0].headers["cookie"]
    assert cookie == f"{TOKEN_COOKIE}={FIXTURE_TOKEN}"


async def test_resolved_token_wins_over_any_jar(governed):
    client, recorder = governed(lambda request: httpx.Response(200, json=[]))
    client.cookies.set(
        TOKEN_COOKIE, "hostile-jar-token", domain="frigate.example.invalid", path="/"
    )
    await client.get("/events")
    assert recorder.requests[0].headers["cookie"] == f"{TOKEN_COOKIE}={FIXTURE_TOKEN}"


def test_literal_reference_is_refused_by_the_grammar():
    with pytest.raises(SecretReferenceError):
        frigate_auth(make_settings(token_ref="raw-secret-value"))


def test_missing_reference_is_unavailable(monkeypatch):
    monkeypatch.delenv("FRIGATE_MCP_ABSENT_VARIABLE", raising=False)
    with pytest.raises(CredentialUnavailableError):
        frigate_auth(make_settings(token_ref="env://FRIGATE_MCP_ABSENT_VARIABLE"))


def test_openbao_reference_grammar_is_accepted():
    parsed = parse_secret_reference("openbao://secret/data/frigate#token")
    assert parsed is not None


def test_plaintext_http_requires_the_operator_switch(monkeypatch):
    monkeypatch.setenv(TOKEN_ENV, FIXTURE_TOKEN)
    with pytest.raises(ValueError):
        build_client(make_settings(base_url="http://frigate.example.invalid/api"))
    client = build_client(
        make_settings(
            base_url="http://frigate.example.invalid/api", allow_plaintext=True
        ),
        transport=httpx.MockTransport(lambda request: httpx.Response(200, json={})),
    )
    assert client is not None
    auth.close_client()


@pytest.mark.parametrize(
    "base_url",
    [
        "ftp://frigate.example.invalid",
        "https://frigate.example.invalid/api?a=1",
        "https://frigate.example.invalid/api#frag",
        "not-a-url",
    ],
)
def test_rejected_origins(base_url):
    # No token reference: the origin rules apply to the URL itself.
    with pytest.raises(ValueError):
        build_client(make_settings(base_url=base_url, token_ref=""))


def test_unconfigured_client_sits_on_the_placeholder_origin():
    client = build_client(
        make_settings(base_url=""),
        transport=httpx.MockTransport(lambda request: httpx.Response(200, json={})),
    )
    assert str(client.base_url) == PLACEHOLDER_ORIGIN
    auth.close_client()


async def test_unusable_settings_refuse_instead_of_raising(monkeypatch):
    from frigate_mcp import mcp as mcp_module

    monkeypatch.setattr(auth, "load_config", lambda: None)
    monkeypatch.setenv("FRIGATE_MCP_BASE_URL", "http://frigate.example.invalid/api")
    monkeypatch.setenv("FRIGATE_MCP_API_KEY", f"env://{TOKEN_ENV}")
    monkeypatch.delenv("FRIGATE_MCP_ALLOW_PLAINTEXT", raising=False)
    client, gate = mcp_module._backend_gate()
    assert gate.refusal == FRIGATE_CONFIG_INVALID
    assert gate.configured is False
    server = FastMCP("frigate-mcp-under-test")
    register_backend(server, client, gate)
    async with Client(server) as mc:
        result = await mc.call_tool("frigate_get_events", {})
    assert result.structured_content["reason"] == FRIGATE_CONFIG_INVALID
    auth.close_client()


async def test_literal_token_refuses_at_the_gate(monkeypatch):
    from frigate_mcp import mcp as mcp_module

    monkeypatch.setattr(auth, "load_config", lambda: None)
    monkeypatch.setenv("FRIGATE_MCP_BASE_URL", ORIGIN)
    monkeypatch.setenv("FRIGATE_MCP_API_KEY", "raw-secret-value")
    client, gate = mcp_module._backend_gate()
    assert gate.refusal == FRIGATE_CONFIG_INVALID
    auth.close_client()


async def test_no_tool_schema_accepts_the_connector_credential(backend):
    server, _recorder = backend(lambda request: httpx.Response(200, json={}))
    async with Client(server) as mc:
        tools = await mc.list_tools()
    assert len(tools) > 0
    for tool in tools:
        schema = tool.input_schema or {}
        leaked = FORBIDDEN_CREDENTIAL_NAMES & set(schema.get("properties", {}))
        assert not leaked, (tool.name, leaked)
        assert FIXTURE_TOKEN not in json.dumps(schema), tool.name
        assert FIXTURE_TOKEN not in (tool.description or ""), tool.name


def test_committed_env_files_hold_references_only():
    text = (ROOT / ".env.example").read_text(encoding="utf-8")
    checked = False
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, _, value = line.partition("=")
        if name == "FRIGATE_MCP_API_KEY":
            checked = True
            assert value == "" or re.match(r"(env|openbao)://", value), line
    assert checked, ".env.example must declare FRIGATE_MCP_API_KEY"


def test_cookie_auth_redacts_the_token():
    cookie_auth = FrigateCookieAuth(FIXTURE_TOKEN)
    assert FIXTURE_TOKEN not in repr(cookie_auth)
