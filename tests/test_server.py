"""Served surface, config reads and packaging hygiene (R008).

The server builds from the declared connector with its packaged content
registered; the read-only config surface is served; the package imports
cleanly without a live service. Construction lists the surface without any
network call; config reads dispatch over the production path with the
transport mocked.
"""

from __future__ import annotations

import httpx
import pytest
from fastmcp import Client
from mcp.shared.exceptions import MCPError
from scion_sdk.mcp.call_context import APPROVAL_META_KEY

from frigate_mcp import auth

from .conftest import FIXTURE_TOKEN, ORIGIN, TOKEN_ENV, Recorder, json_reply

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R008")

#: The request metadata the gateway sends for a call a person approved.
APPROVED = {APPROVAL_META_KEY: "approval-under-test"}

CONFIG = {
    "cameras": {"front_door": {"enabled": True, "detect": {"enabled": True}}},
    "version": "0.18.4",
    "database_path": "/config/frigate.db",
}

EXPECTED_PROMPTS = {
    "connector-status",
    "frigate-mcp-operator",
    "frigate-mcp-security-operator",
    "frigate-mcp-nvr-administrator",
}


def configure(
    monkeypatch, *, base_url: str = ORIGIN, token_ref: str | None = f"env://{TOKEN_ENV}"
):
    monkeypatch.setenv(TOKEN_ENV, FIXTURE_TOKEN)
    if base_url:
        monkeypatch.setenv("FRIGATE_MCP_BASE_URL", base_url)
    else:
        monkeypatch.delenv("FRIGATE_MCP_BASE_URL", raising=False)
    if token_ref is None:
        monkeypatch.delenv("FRIGATE_MCP_API_KEY", raising=False)
    else:
        monkeypatch.setenv("FRIGATE_MCP_API_KEY", token_ref)


async def test_production_server_serves_the_whole_surface(monkeypatch):
    from scion_sdk.connector import build_server

    configure(monkeypatch)
    _args, mcp = build_server("frigate_mcp", command_args=[])
    async with Client(mcp) as mc:
        tools = await mc.list_tools()
        prompts = {prompt.name for prompt in await mc.list_prompts()}
        resources = {str(resource.uri) for resource in await mc.list_resources()}
    assert len(tools) == 179
    assert all(tool.name.startswith("frigate_") for tool in tools)
    assert EXPECTED_PROMPTS <= prompts
    assert any(uri.startswith("ontology://") for uri in resources)
    assert any(uri.startswith("skill://frigate-operations") for uri in resources)


async def test_config_reads_dispatch_over_the_production_path(monkeypatch):
    from scion_sdk.connector import build_server

    recorder = Recorder(json_reply(CONFIG))
    real_build = auth.build_client

    def governed_with_mock(settings, *, transport=None):
        return real_build(settings, transport=httpx.MockTransport(recorder.handler))

    monkeypatch.setattr("frigate_mcp.mcp.build_client", governed_with_mock)
    configure(monkeypatch)
    _args, mcp = build_server("frigate_mcp", command_args=[])
    async with Client(mcp) as mc:
        result = await mc.call_tool("frigate_get_config", {})
        await mc.call_tool("frigate_get_config_raw", {"confirm": True}, meta=APPROVED)
        await mc.call_tool("frigate_get_config_schema_json", {})
        await mc.call_tool(
            "frigate_get_config_raw_paths", {"confirm": True}, meta=APPROVED
        )
    assert [request.url.path for request in recorder.requests] == [
        "/api/config",
        "/api/config/raw",
        "/api/config/schema.json",
        "/api/config/raw_paths",
    ]
    assert result.structured_content["version"] == CONFIG["version"]
    (camera,) = result.structured_content["cameras"]
    assert camera["name"] == "front_door"
    assert camera["enabled"] is True
    assert camera["detect_enabled"] is True
    assert "database_path" not in result.structured_content
    auth.close_client()


@pytest.mark.spec("CONN-FRIGATE-MCP-R012")
async def test_the_served_server_asks_approval_for_a_destructive_read(monkeypatch):
    """On the served server a destructive read needs the gateway's approval too."""
    from scion_sdk.connector import build_server

    recorder = Recorder(json_reply(CONFIG))
    real_build = auth.build_client

    def governed_with_mock(settings, *, transport=None):
        return real_build(settings, transport=httpx.MockTransport(recorder.handler))

    monkeypatch.setattr("frigate_mcp.mcp.build_client", governed_with_mock)
    configure(monkeypatch)
    _args, mcp = build_server("frigate_mcp", command_args=[])
    async with Client(mcp) as mc:
        with pytest.raises(MCPError, match="approval_required"):
            await mc.call_tool("frigate_get_config_raw", {"confirm": True})
    assert recorder.request_count == 0
    auth.close_client()


async def test_server_starts_without_configuration(monkeypatch):
    from scion_sdk.connector import build_server

    configure(monkeypatch, base_url="", token_ref=None)
    _args, mcp = build_server("frigate_mcp", command_args=[])
    async with Client(mcp) as mc:
        result = await mc.call_tool("frigate_get_version", {})
    payload = result.structured_content
    assert payload["cancelled"] is True
    assert payload["reason"] == "FRIGATE_NOT_CONFIGURED"
    auth.close_client()


def test_package_imports_cleanly_without_a_service():
    import importlib

    import frigate_mcp

    for module in (
        "frigate_mcp.auth",
        "frigate_mcp.backend",
        "frigate_mcp.backend_catalog",
        "frigate_mcp.backend_spec",
        "frigate_mcp.bounds",
        "frigate_mcp.connector_contracts",
        "frigate_mcp.error_authority",
        "frigate_mcp.mcp",
        "frigate_mcp.media",
        "frigate_mcp.ontology",
    ):
        importlib.import_module(module)
    assert frigate_mcp.connector is not None
    assert frigate_mcp.connector.tools == "frigate_mcp.mcp"
    assert "Frigate" in frigate_mcp.connector.instructions
