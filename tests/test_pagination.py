"""Pagination and recording/timeline reads (R006).

The backend's ``limit``/``offset``/time-window pagination contract is served
as typed query parameters on the events, recordings and timeline surfaces,
and the response bound prevents unbounded collection fetches.
"""

from __future__ import annotations

import httpx
import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError

from frigate_mcp.bounds import MAX_BYTES

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R006")


def json_reply(payload):
    return lambda request: httpx.Response(200, json=payload)


async def test_events_pagination_passes_through(backend):
    server, recorder = backend(json_reply([]))
    arguments = {"limit": 10, "offset": 20, "after": 1000.0, "before": 2000.0}
    async with Client(server) as mc:
        await mc.call_tool("frigate_get_events", arguments)
    request = recorder.requests[0]
    assert request.url.path == "/api/events"
    params = request.url.params
    for name, value in arguments.items():
        assert params[name] == str(value), name


async def test_timeline_reads(backend):
    server, recorder = backend(json_reply({}))
    async with Client(server) as mc:
        await mc.call_tool(
            "frigate_get_timeline",
            {"camera": "front_door", "limit": 50, "source_id": "frigate"},
        )
        await mc.call_tool(
            "frigate_get_timeline_hourly",
            {
                "cameras": "front_door",
                "labels": "person",
                "after": 0.0,
                "before": 3600.0,
                "limit": 200,
                "timezone": "utc",
            },
        )
    timeline, hourly = recorder.requests
    assert timeline.url.path == "/api/timeline"
    assert timeline.url.params["camera"] == "front_door"
    assert timeline.url.params["limit"] == "50"
    assert timeline.url.params["source_id"] == "frigate"
    assert hourly.url.path == "/api/timeline/hourly"
    for name, value in {
        "cameras": "front_door",
        "labels": "person",
        "limit": "200",
        "timezone": "utc",
    }.items():
        assert hourly.url.params[name] == value, name


async def test_recordings_reads(backend):
    def respond(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/recordings/unavailable":
            # The catalog declares an array here; serve a valid empty one.
            return httpx.Response(200, json=[])
        return httpx.Response(200, json={})

    server, recorder = backend(respond)
    async with Client(server) as mc:
        await mc.call_tool(
            "frigate_get_recordings_summary", {"timezone": "utc", "cameras": "all"}
        )
        await mc.call_tool("frigate_get_recordings_storage", {})
        await mc.call_tool("frigate_get_recordings_unavailable", {})
        await mc.call_tool(
            "frigate_get_camera_name_recordings", {"camera_name": "front_door"}
        )
    paths = [request.url.path for request in recorder.requests]
    assert paths == [
        "/api/recordings/summary",
        "/api/recordings/storage",
        "/api/recordings/unavailable",
        "/api/front_door/recordings",
    ]
    assert recorder.requests[0].url.params["timezone"] == "utc"


async def test_response_bound_caps_unbounded_fetches(backend):
    oversized = b"x" * (MAX_BYTES + 1)

    def respond(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=oversized)

    server, _recorder = backend(respond)
    async with Client(server) as mc:
        with pytest.raises(ToolError):
            await mc.call_tool("frigate_get_events", {"limit": 100000})
