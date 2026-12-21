"""Snapshot, clip and playback retrieval (R005): bounded binary-safe handling.

The published document declares every response ``application/json`` -- even
the endpoints that really serve binary media. The client layer converts an
unambiguously binary 2xx body into a deterministic JSON envelope carrying the
exact bytes (base64), media type, size and sha256; everything else passes
through untouched, and the response bound still applies to the raw body.
"""

from __future__ import annotations

import base64
import hashlib

import httpx
import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError

from frigate_mcp.bounds import MAX_BYTES

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R005")

EVENT_ID = "1700000000.1-abc123"
CLIP = b"\x00\x00\x00\x18ftypmp42" + b"clip-payload" * 64
SNAPSHOT = b"\xff\xd8\xff\xe0jpeg-snap"
THUMBNAIL = b"GIF89a-thumb"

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
    "retain_indefinitely": True,
    "plus_id": None,
    "model_hash": "d41d8cd98f00b204",
    "detector_type": "onnx",
    "model_type": "yolo",
    "data": {"score": 0.92, "objects": []},
}


def binary_reply(content: bytes, content_type: str):
    def respond(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200, content=content, headers={"content-type": content_type}
        )

    return respond


async def envelope_of(result) -> dict:
    payload = result.structured_content
    assert set(payload) == {"media_type", "size_bytes", "sha256", "content_base64"}
    raw = base64.b64decode(payload["content_base64"])
    assert payload["size_bytes"] == len(raw)
    assert payload["sha256"] == hashlib.sha256(raw).hexdigest()
    return payload


async def test_event_clip_envelope(backend):
    server, recorder = backend(binary_reply(CLIP, "video/mp4"))
    async with Client(server) as mc:
        result = await mc.call_tool(
            "frigate_get_events_event_id_clip_mp4", {"event_id": EVENT_ID}
        )
    assert recorder.requests[0].url.path == f"/api/events/{EVENT_ID}/clip.mp4"
    payload = await envelope_of(result)
    assert payload["media_type"] == "video/mp4"
    assert base64.b64decode(payload["content_base64"]) == CLIP


@pytest.mark.parametrize(
    ("tool", "arguments", "content", "content_type", "path"),
    [
        (
            "frigate_get_events_event_id_snapshot_jpg",
            {"event_id": EVENT_ID},
            SNAPSHOT,
            "image/jpeg",
            f"/api/events/{EVENT_ID}/snapshot.jpg",
        ),
        (
            "frigate_get_events_event_id_snapshot_clean_webp",
            {"event_id": EVENT_ID},
            SNAPSHOT,
            "image/webp",
            f"/api/events/{EVENT_ID}/snapshot-clean.webp",
        ),
        (
            "frigate_get_events_event_id_thumbnail_extension",
            {"event_id": EVENT_ID, "extension": "gif"},
            THUMBNAIL,
            "image/gif",
            f"/api/events/{EVENT_ID}/thumbnail.gif",
        ),
        (
            "frigate_get_events_event_id_preview_gif",
            {"event_id": EVENT_ID},
            THUMBNAIL,
            "image/gif",
            f"/api/events/{EVENT_ID}/preview.gif",
        ),
        (
            "frigate_get_camera_name_latest_extension",
            {"camera_name": "front_door", "extension": "jpg"},
            SNAPSHOT,
            "image/jpeg",
            "/api/front_door/latest.jpg",
        ),
        (
            "frigate_get_camera_name_grid_jpg",
            {"camera_name": "front_door"},
            SNAPSHOT,
            "image/jpeg",
            "/api/front_door/grid.jpg",
        ),
        (
            "frigate_get_camera_name_label_clip_mp4",
            {"camera_name": "front_door", "label": "person"},
            CLIP,
            "video/mp4",
            "/api/front_door/person/clip.mp4",
        ),
        (
            "frigate_get_camera_name_recordings_frame_time_snapshot_format",
            {
                "camera_name": "front_door",
                "frame_time": "1700000000.0",
                "format": "jpg",
            },
            SNAPSHOT,
            "image/jpeg",
            "/api/front_door/recordings/1700000000.0/snapshot.jpg",
        ),
    ],
)
async def test_media_operations_carry_bounded_envelopes(
    backend, tool, arguments, content, content_type, path
):
    server, recorder = backend(binary_reply(content, content_type))
    async with Client(server) as mc:
        result = await mc.call_tool(tool, arguments)
    assert recorder.requests[0].url.path == path
    payload = await envelope_of(result)
    assert payload["media_type"] == content_type
    assert base64.b64decode(payload["content_base64"]) == content


@pytest.mark.parametrize(
    ("tool", "arguments", "path"),
    [
        (
            "frigate_get_vod_clip_camera_name_start_start_ts_end_end_ts",
            {
                "camera_name": "front_door",
                "start_ts": "1700000000.0",
                "end_ts": "1700000030.0",
            },
            "/api/vod/clip/front_door/start/1700000000.0/end/1700000030.0",
        ),
        (
            "frigate_get_vod_camera_name_start_start_ts_end_end_ts",
            {
                "camera_name": "front_door",
                "start_ts": "1700000000.0",
                "end_ts": "1700000030.0",
            },
            "/api/vod/front_door/start/1700000000.0/end/1700000030.0",
        ),
        (
            "frigate_get_camera_name_start_start_ts_end_end_ts_clip_mp4",
            {
                "camera_name": "front_door",
                "start_ts": "1700000000.0",
                "end_ts": "1700000030.0",
            },
            "/api/front_door/start/1700000000.0/end/1700000030.0/clip.mp4",
        ),
    ],
)
async def test_playback_reads_are_media_safe(backend, tool, arguments, path):
    server, recorder = backend(binary_reply(CLIP, "video/mp4"))
    async with Client(server) as mc:
        # The time-window media reads are declared destructive (R012).
        result = await mc.call_tool(tool, {**arguments, "confirm": True})
    assert recorder.requests[0].url.path == path
    payload = await envelope_of(result)
    assert base64.b64decode(payload["content_base64"]) == CLIP


async def test_non_binary_body_passes_through(backend):
    server, _recorder = backend(
        lambda request: httpx.Response(
            200,
            json={"detail": "no clip"},
            headers={"content-type": "application/json"},
        )
    )
    async with Client(server) as mc:
        result = await mc.call_tool(
            "frigate_get_events_event_id_clip_mp4", {"event_id": EVENT_ID}
        )
    assert result.structured_content == {"detail": "no clip"}


async def test_error_status_passes_through_to_the_provider(backend):
    server, _recorder = backend(
        lambda request: httpx.Response(
            404,
            json={"detail": "not found"},
            headers={"content-type": "application/json"},
        )
    )
    async with Client(server) as mc:
        with pytest.raises(ToolError):
            await mc.call_tool(
                "frigate_get_events_event_id_clip_mp4", {"event_id": EVENT_ID}
            )


async def test_media_is_still_bounded(backend):
    oversized = b"x" * (MAX_BYTES + 1)
    server, _recorder = backend(binary_reply(oversized, "video/mp4"))
    async with Client(server) as mc:
        with pytest.raises(ToolError):
            await mc.call_tool(
                "frigate_get_events_event_id_clip_mp4", {"event_id": EVENT_ID}
            )


async def test_retained_event_is_represented(backend):
    server, _recorder = backend(lambda request: httpx.Response(200, json=EVENT))
    async with Client(server) as mc:
        result = await mc.call_tool(
            "frigate_get_events_event_id", {"event_id": EVENT_ID}
        )
    assert result.structured_content["retain_indefinitely"] is True
