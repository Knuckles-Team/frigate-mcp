"""Replies in the shape the backend really sends are served (R014).

Every payload below has the fields of the backend's own handler at the pinned
release, not the fields its published document declares.
"""

from __future__ import annotations

import json

import httpx
import pytest
from fastmcp import Client

from frigate_mcp.bounds import MAX_BYTES, SUMMARY_MAX_BYTES, response_limit
from frigate_mcp.response_shapes import condense_event_summary, loosen_responses

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R014")

#: The list handlers select these columns: no thumbnail and no model fields.
LISTED_EVENT = {
    "id": "1700000000.1-abc123",
    "camera": "front_door",
    "label": "person",
    "zones": ["driveway"],
    "start_time": 1700000000.1,
    "end_time": None,
    "has_clip": True,
    "has_snapshot": True,
    "plus_id": None,
    "retain_indefinitely": False,
    "sub_label": None,
    "top_score": None,
    "false_positive": None,
    "box": None,
    "data": {"type": "object", "score": 0.9},
}
EXPLORED_EVENT = {**LISTED_EVENT, "event_count": 3}
REVIEW = {
    "id": "1700000000.1-seg",
    "camera": "front_door",
    "start_time": 1700000000.1,
    "end_time": None,
    "severity": "alert",
    "thumb_path": "/media/clips/review/thumb.webp",
    "data": {"objects": ["person"], "zones": []},
    "has_been_reviewed": False,
}
COUNTS = {
    "reviewed_alert": 0,
    "reviewed_detection": 0,
    "total_alert": 169,
    "total_detection": 122,
}
SUMMARY = {"last24Hours": COUNTS, "2026-12-17": {"day": "2026-12-17", **COUNTS}}
EMPTY_SUMMARY = {"last24Hours": dict.fromkeys(COUNTS)}


@pytest.mark.parametrize(
    ("tool", "arguments", "payload"),
    [
        ("frigate_get_events", {}, [LISTED_EVENT]),
        ("frigate_get_events_explore", {"limit": 2}, [EXPLORED_EVENT]),
        ("frigate_get_review", {}, [REVIEW]),
        ("frigate_get_review_summary", {}, SUMMARY),
        ("frigate_get_review_summary", {}, EMPTY_SUMMARY),
        ("frigate_get_review_summary", {}, {}),
    ],
)
async def test_real_replies_are_served_whole(backend, tool, arguments, payload):
    server, _recorder = backend(lambda request: httpx.Response(200, json=payload))
    async with Client(server) as mc:
        result = await mc.call_tool(tool, arguments)
    served = result.structured_content
    assert (served["result"] if isinstance(payload, list) else served) == payload


async def test_a_field_of_the_wrong_type_is_still_refused(backend):
    broken = {**LISTED_EVENT, "camera": 7}
    server, _recorder = backend(lambda request: httpx.Response(200, json=[broken]))
    async with Client(server) as mc:
        with pytest.raises(Exception, match="nvalid"):
            await mc.call_tool("frigate_get_events", {})


def _summary_row(track: int, count: int = 1, **fields) -> dict:
    row = {
        "camera": "front_door",
        "label": "person",
        "sub_label": None,
        "data": {"path_data": [[[0.5, 0.5], track]]},
        "day": "2026-12-17",
        "zones": ["driveway"],
        "count": count,
    }
    return {**row, **fields}


async def test_the_event_summary_adds_up_without_the_data_blob(backend):
    rows = [_summary_row(1), _summary_row(2, count=2), _summary_row(3, zones=[])]
    server, _recorder = backend(lambda request: httpx.Response(200, json=rows))
    async with Client(server) as mc:
        result = await mc.call_tool("frigate_get_events_summary", {})
        tools = {tool.name: tool for tool in await mc.list_tools()}
    served = result.structured_content["result"]
    assert [row["count"] for row in served] == [3, 1]
    assert all("data" not in row for row in served)
    assert "left out" in tools["frigate_get_events_summary"].description


async def test_a_summary_over_the_common_bound_is_served_small(backend):
    track = {"path_data": [[[0.5, 0.5], 1]] * 1000}
    rows = [_summary_row(0, data={**track, "n": n}) for n in range(1200)]
    assert len(json.dumps(rows)) > MAX_BYTES
    server, _recorder = backend(lambda request: httpx.Response(200, json=rows))
    async with Client(server) as mc:
        result = await mc.call_tool("frigate_get_events_summary", {})
    assert result.structured_content["result"][0]["count"] == 1200


def test_only_the_summary_reads_past_the_common_bound():
    def limit(path: str) -> int:
        return response_limit(httpx.Request("GET", f"https://nvr.example{path}"))

    assert limit("/api/events/summary") == SUMMARY_MAX_BYTES
    assert limit("/api/events") == MAX_BYTES


@pytest.mark.parametrize("reply", [{"success": False}, ["text"], None])
def test_an_unexpected_summary_reply_passes_through(reply):
    assert condense_event_summary(reply) == reply


def test_a_schema_a_request_uses_keeps_its_required_fields():
    shared = {
        "type": "object",
        "properties": {"a": {"type": "string"}},
        "required": ["a"],
    }
    ref = {"content": {"application/json": {"schema": {"$ref": "#/x/Shared"}}}}
    document = {
        "paths": {"/a": {"post": {"requestBody": ref, "responses": {"200": ref}}}},
        "components": {"schemas": {"Shared": shared}},
    }
    loosen_responses(document)
    assert document["components"]["schemas"]["Shared"] == shared
