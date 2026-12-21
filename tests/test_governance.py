"""Guarded writes (R007): typed refusals, confirmation, audit.

Every non-GET operation is classified into a write class and refused with a
typed result unless the operator write switch is enabled and the call carries
explicit confirmation (elicitation or ``confirm=true``); every write decision
is audited. Config writes, camera controls and destructive deletes are writes
like any other.
"""

from __future__ import annotations

import logging

import httpx
import pytest
from fastmcp import Client

from frigate_mcp.backend import CONFIRM_PARAMETER, WRITES_DISABLED
from frigate_mcp.backend_catalog import operation_classes, tool_names
from frigate_mcp.effects import DESTRUCTIVE_READS
from frigate_mcp.error_authority import FRIGATE_CONFIG_INVALID

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R007")

AUDIT_LOGGER = "frigate_mcp.audit"

#: One representative operation per write class.
CLASS_REPRESENTATIVES = {
    "write": "frigate_put_go2rtc_streams_stream_name",
    "training": "frigate_post_faces_reprocess",
    "export": "frigate_post_exports_batch",
    "account": "frigate_post_login",
    "camera-control": "frigate_put_camera_camera_name_set_feature_sub_command",
    "config": "frigate_post_config_save",
}

DELETE_ALL_EVENTS = "frigate_delete_events"
DELETE_ALL_RESPONSE = {
    "success": True,
    "deleted_events": ["1700000000.1-abc123"],
    "not_found_events": [],
}


def json_reply(payload):
    return lambda request: httpx.Response(200, json=payload)


def served_name(operation_id: str) -> str:
    return f"frigate_{tool_names()[operation_id]}"


async def test_unconfigured_refuses_read_and_write(backend):
    server, recorder = backend(json_reply({}), configured=False)
    async with Client(server) as mc:
        read = await mc.call_tool("frigate_get_events", {})
        write = await mc.call_tool(DELETE_ALL_EVENTS, {"confirm": True})
    for result, klass in ((read, "read"), (write, "write")):
        payload = result.structured_content
        assert payload["cancelled"] is True
        assert payload["reason"] == "FRIGATE_NOT_CONFIGURED"
        assert payload["write_class"] == klass
    assert recorder.request_count == 0


async def test_invalid_settings_refuse_every_call(backend):
    server, recorder = backend(json_reply({}), refusal=FRIGATE_CONFIG_INVALID)
    async with Client(server) as mc:
        result = await mc.call_tool("frigate_get_events", {})
    assert result.structured_content["reason"] == FRIGATE_CONFIG_INVALID
    assert recorder.request_count == 0


async def test_switch_off_refuses_writes_while_reads_flow(backend):
    server, recorder = backend(json_reply([]), allow_writes=False)
    async with Client(server) as mc:
        read = await mc.call_tool("frigate_get_events", {})
        write = await mc.call_tool(DELETE_ALL_EVENTS, {"confirm": True})
    assert read.structured_content is not None
    assert recorder.request_count == 1
    payload = write.structured_content
    assert payload["cancelled"] is True
    assert payload["reason"] == WRITES_DISABLED
    assert payload["write_class"] == "write"
    assert payload["operation"] == DELETE_ALL_EVENTS
    assert recorder.request_count == 1


async def test_unconfirmed_write_is_refused(backend, caplog):
    server, recorder = backend(json_reply({}), allow_writes=True)
    with caplog.at_level(logging.INFO, logger=AUDIT_LOGGER):
        async with Client(server) as mc:
            result = await mc.call_tool(DELETE_ALL_EVENTS, {})
    payload = result.structured_content
    assert payload["cancelled"] is True
    assert payload["operation"] == DELETE_ALL_EVENTS
    assert payload["write_class"] == "write"
    assert "confirm" in payload.get("reason", "")
    assert recorder.request_count == 0
    audit = [
        record.getMessage() for record in caplog.records if record.name == AUDIT_LOGGER
    ]
    assert "unconfirmed" in audit


async def test_confirmed_write_is_sent_and_audited(backend, caplog):
    server, recorder = backend(json_reply(DELETE_ALL_RESPONSE), allow_writes=True)
    with caplog.at_level(logging.INFO, logger=AUDIT_LOGGER):
        async with Client(server) as mc:
            result = await mc.call_tool(DELETE_ALL_EVENTS, {"confirm": True})
    assert result.structured_content["success"] is True
    assert recorder.request_count == 1
    request = recorder.requests[0]
    assert request.method == "DELETE"
    assert request.url.path == "/api/events/"
    # The confirmation argument never travels to the backend.
    assert CONFIRM_PARAMETER.encode() not in request.content
    assert CONFIRM_PARAMETER.encode() not in request.url.query
    sent = [
        record
        for record in caplog.records
        if record.name == AUDIT_LOGGER and record.getMessage() == "sent"
    ]
    assert sent, "the audited send must be logged"
    assert sent[-1].write_class == "write"


@pytest.mark.parametrize("klass", sorted(CLASS_REPRESENTATIVES))
async def test_every_write_class_refuses_without_the_switch(backend, klass):
    server, recorder = backend(json_reply({}), allow_writes=False)
    async with Client(server) as mc:
        result = await mc.call_tool(CLASS_REPRESENTATIVES[klass], {"confirm": True})
    payload = result.structured_content
    assert payload["reason"] == WRITES_DISABLED
    assert payload["write_class"] == klass
    assert recorder.request_count == 0


async def test_every_write_tool_schema_carries_confirm(backend):
    server, _recorder = backend(json_reply({}))
    async with Client(server) as mc:
        tools = {tool.name: tool for tool in await mc.list_tools()}
    classes = operation_classes()
    assert set(CLASS_REPRESENTATIVES.values()) <= set(tools)
    for operation_id, klass in classes.items():
        tool = tools[served_name(operation_id)]
        properties = tool.input_schema.get("properties", {})
        confirmed = klass != "read" or tool.name in DESTRUCTIVE_READS
        assert (CONFIRM_PARAMETER in properties) is confirmed, operation_id
        if confirmed:
            assert properties[CONFIRM_PARAMETER]["type"] == "boolean"
            assert properties[CONFIRM_PARAMETER]["default"] is False


async def test_audit_log_records_every_write_decision(backend, caplog):
    server, _recorder = backend(json_reply(DELETE_ALL_RESPONSE), allow_writes=True)
    with caplog.at_level(logging.INFO, logger=AUDIT_LOGGER):
        async with Client(server) as mc:
            await mc.call_tool(DELETE_ALL_EVENTS, {})
            await mc.call_tool(DELETE_ALL_EVENTS, {"confirm": True})
    decisions = [
        record.getMessage() for record in caplog.records if record.name == AUDIT_LOGGER
    ]
    assert decisions == ["unconfirmed", "sent"]
