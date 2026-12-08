"""Event query and detection-metadata contract (R004).

The events surface serves the documented query contract (time range, camera,
label/sub-label, ``has_clip``/``has_snapshot``, score/speed bounds, sort,
timezone, limit/offset) and exposes event detection metadata (objects, boxes,
scores) as typed response fields.
"""

from __future__ import annotations

import httpx
import pytest
from fastmcp import Client

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R004")

EVENT_ID = "1700000000.1-abc123"

#: A complete ``EventResponse`` -- every field the published schema requires.
#: ``data`` carries the typed detection metadata: objects, boxes and scores.
EVENT = {
    "id": EVENT_ID,
    "label": "person",
    "sub_label": None,
    "camera": "front_door",
    "start_time": 1700000000.0,
    "end_time": 1700000030.0,
    "false_positive": None,
    "zones": ["driveway"],
    "thumbnail": "front_door/person/thumbnail.gif",
    "has_clip": True,
    "has_snapshot": True,
    "retain_indefinitely": False,
    "plus_id": None,
    "model_hash": "d41d8cd98f00b204",
    "detector_type": "onnx",
    "model_type": "yolo",
    "data": {
        "score": 0.92,
        "objects": [
            {
                "label": "person",
                "score": 0.92,
                "box": [0.10, 0.20, 0.55, 0.90],
                "region": [0.10, 0.20, 0.55, 0.90],
                "attributes": {},
            }
        ],
        "result": {"id": EVENT_ID, "camera": "front_door", "label": "person"},
    },
}


def events_reply(payload):
    return lambda request: httpx.Response(200, json=payload)


async def test_event_query_sends_the_typed_parameters(backend):
    server, recorder = backend(events_reply([EVENT]))
    arguments = {
        "camera": "front_door",
        "label": "person",
        "zone": "driveway",
        "after": 1700000000.0,
        "before": 1700000900.0,
        "limit": 25,
        "offset": 50,
        "has_clip": 1,
        "has_snapshot": 0,
        "min_score": 0.5,
        "max_score": 0.95,
        "min_speed": 0.1,
        "max_speed": 3.0,
        "timezone": "utc",
    }
    async with Client(server) as mc:
        result = await mc.call_tool("frigate_get_events", arguments)
    assert recorder.request_count == 1
    request = recorder.requests[0]
    assert request.method == "GET"
    assert request.url.path == "/api/events"
    params = request.url.params
    for name, value in arguments.items():
        assert params[name] == str(value), name
    # Array responses are served wrapped in the ``result`` envelope; the
    # typed items validate against the pinned EventResponse schema.
    payload = result.structured_content
    assert isinstance(payload, dict) and "result" in payload
    assert payload["result"][0]["id"] == EVENT_ID


async def test_event_get_returns_the_typed_event(backend):
    server, recorder = backend(events_reply(EVENT))
    async with Client(server) as mc:
        result = await mc.call_tool(
            "frigate_get_events_event_id", {"event_id": EVENT_ID}
        )
    request = recorder.requests[0]
    assert request.url.path == f"/api/events/{EVENT_ID}"
    payload = result.structured_content
    assert payload["id"] == EVENT_ID
    assert payload["camera"] == "front_door"
    assert payload["label"] == "person"
    assert payload["start_time"] == 1700000000.0
    assert payload["has_clip"] is True
    assert payload["retain_indefinitely"] is False


async def test_detection_metadata_is_typed_response_data(backend):
    server, _recorder = backend(events_reply(EVENT))
    async with Client(server) as mc:
        result = await mc.call_tool(
            "frigate_get_events_event_id", {"event_id": EVENT_ID}
        )
    detection = result.structured_content["data"]["objects"][0]
    assert detection["label"] == "person"
    assert detection["score"] == 0.92
    assert detection["box"] == [0.10, 0.20, 0.55, 0.90]


async def test_event_output_schema_declares_the_response_fields(backend):
    server, _recorder = backend(events_reply(EVENT))
    async with Client(server) as mc:
        tools = {tool.name: tool for tool in await mc.list_tools()}
    schema = tools["frigate_get_events_event_id"].output_schema
    assert schema is not None
    response_branch = next(
        branch
        for branch in schema["anyOf"]
        if "cancelled" not in branch.get("properties", {})
    )
    properties = response_branch["properties"]
    for field in (
        "id",
        "label",
        "camera",
        "start_time",
        "end_time",
        "false_positive",
        "zones",
        "thumbnail",
        "has_clip",
        "has_snapshot",
        "retain_indefinitely",
        "data",
    ):
        assert field in properties, field


async def test_event_search_contract(backend):
    server, recorder = backend(events_reply([EVENT]))
    arguments = {
        "query": "person",
        "search_type": "thumbnail",
        "limit": 10,
        "offset": 0,
        "min_score": 0.5,
        "max_score": 0.9,
        "min_speed": 0.1,
        "max_speed": 3.0,
        "timezone": "utc",
        "sort": "start_time",
    }
    async with Client(server) as mc:
        await mc.call_tool("frigate_get_events_search", arguments)
    request = recorder.requests[0]
    assert request.url.path == "/api/events/search"
    params = request.url.params
    for name, value in arguments.items():
        assert params[name] == str(value), name


async def test_event_explore_and_summary(backend):
    def respond(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/events/explore":
            return httpx.Response(200, json=[EVENT])
        return httpx.Response(200, json={})

    server, recorder = backend(respond)
    async with Client(server) as mc:
        explore = await mc.call_tool("frigate_get_events_explore", {"limit": 5})
        await mc.call_tool("frigate_get_events_summary", {})
    paths = [request.url.path for request in recorder.requests]
    assert paths == ["/api/events/explore", "/api/events/summary"]
    assert recorder.requests[0].url.params["limit"] == "5"
    # Explore serves typed events; the summary's empty catalog schema
    # passes its document through untouched.
    assert explore.structured_content["result"][0]["id"] == EVENT_ID
