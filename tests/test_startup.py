import importlib

import pytest


@pytest.mark.concept("FRIGATE-001")
def test_mcp_server_module_importable():
    """MCP server module imports cleanly at startup. CONCEPT:FRIGATE-001"""
    assert importlib.import_module("frigate_mcp.mcp_server") is not None
