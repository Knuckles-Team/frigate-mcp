"""Declared effects and closed configuration models (R012).

The tables below name every served tool with its effect. A tool in neither
table fails the enumeration, so a new operation cannot ship unclassified.
"""

from __future__ import annotations

import json
import secrets

import httpx
import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError
from pydantic import ValidationError
from scion_sdk.mcp.destructive import is_declared_destructive
from scion_sdk.mcp.tool_surface import registered_tools

from frigate_mcp.effects import UNEXPECTED_REPLY, ConfigSchemaSummary, ConfigSummary

from .conftest import json_reply

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R012")

READ_TOOLS = frozenset(
    {
        "frigate_get_audio_labels",
        "frigate_get_auth",
        "frigate_get_camera_name",
        "frigate_get_camera_name_grid_jpg",
        "frigate_get_camera_name_label_best_jpg",
        "frigate_get_camera_name_label_clip_mp4",
        "frigate_get_camera_name_label_snapshot_jpg",
        "frigate_get_camera_name_label_thumbnail_jpg",
        "frigate_get_camera_name_latest_extension",
        "frigate_get_camera_name_ptz_info",
        "frigate_get_camera_name_recordings",
        "frigate_get_camera_name_recordings_frame_time_snapshot_format",
        "frigate_get_camera_name_recordings_summary",
        "frigate_get_camera_name_search_motion_job_id",
        "frigate_get_cases",
        "frigate_get_cases_case_id",
        "frigate_get_cases_case_id_download",
        "frigate_get_chat_tools",
        "frigate_get_classification_attributes",
        "frigate_get_classification_name_dataset",
        "frigate_get_classification_name_train",
        "frigate_get_config",
        "frigate_get_config_schema_json",
        "frigate_get_debug_replay_status",
        "frigate_get_event_ids",
        "frigate_get_events",
        "frigate_get_events_event_id",
        "frigate_get_events_event_id_clip_mp4",
        "frigate_get_events_event_id_preview_gif",
        "frigate_get_events_event_id_snapshot_clean_webp",
        "frigate_get_events_event_id_snapshot_jpg",
        "frigate_get_events_event_id_thumbnail_extension",
        "frigate_get_events_explore",
        "frigate_get_events_search",
        "frigate_get_events_summary",
        "frigate_get_exports",
        "frigate_get_exports_export_id",
        "frigate_get_faces",
        "frigate_get_ffmpeg_presets",
        "frigate_get_ffprobe",
        "frigate_get_ffprobe_snapshot",
        "frigate_get_genai_models",
        "frigate_get_go2rtc_streams",
        "frigate_get_go2rtc_streams_stream_name",
        "frigate_get_jobs_export",
        "frigate_get_jobs_export_export_id",
        "frigate_get_keyframe_analysis",
        "frigate_get_labels",
        "frigate_get_logs_service",
        "frigate_get_media_sync_status_job_id",
        "frigate_get_metrics",
        "frigate_get_notifications_pubkey",
        "frigate_get_nvinfo",
        "frigate_get_onvif_probe",
        "frigate_get_plus_models",
        "frigate_get_preview_file_name_thumbnail_jpg",
        "frigate_get_preview_file_name_thumbnail_webp",
        "frigate_get_preview_year_month_day_hour_camera_name_tz_name",
        "frigate_get_profile",
        "frigate_get_profile_active",
        "frigate_get_profiles",
        "frigate_get_recognized_license_plates",
        "frigate_get_recordings_storage",
        "frigate_get_recordings_summary",
        "frigate_get_recordings_unavailable",
        "frigate_get_reolink_detect",
        "frigate_get_review",
        "frigate_get_review_activity_motion",
        "frigate_get_review_event_event_id",
        "frigate_get_review_event_id_preview",
        "frigate_get_review_ids",
        "frigate_get_review_review_id",
        "frigate_get_review_review_id_clip_mp4",
        "frigate_get_review_summary",
        "frigate_get_root",
        "frigate_get_stats",
        "frigate_get_stats_history",
        "frigate_get_sub_labels",
        "frigate_get_timeline",
        "frigate_get_timeline_hourly",
        "frigate_get_triggers_status_camera_name",
        "frigate_get_users",
        "frigate_get_vainfo",
        "frigate_get_version",
        "frigate_get_vlm_monitor",
        "frigate_get_vod_event_event_id",
        "frigate_get_vod_year_month_day_hour_camera_name",
        "frigate_get_vod_year_month_day_hour_camera_name_tz_name",
    }
)

DESTRUCTIVE_TOOLS = frozenset(
    {
        "frigate_delete_camera_name_region_grid",
        "frigate_delete_cameras_camera_name",
        "frigate_delete_cases_case_id",
        "frigate_delete_classification_name",
        "frigate_delete_events",
        "frigate_delete_events_event_id",
        "frigate_delete_events_event_id_retain",
        "frigate_delete_go2rtc_streams_stream_name",
        "frigate_delete_recordings_start_start_end_end",
        "frigate_delete_review_review_id_viewed",
        "frigate_delete_trigger_embedding_camera_name_name",
        "frigate_delete_users_username",
        "frigate_delete_vlm_monitor",
        "frigate_get_auth_first_time_login",
        "frigate_get_camera_name_start_start_ts_end_end_ts_clip_mp4",
        "frigate_get_camera_name_start_start_ts_end_end_ts_preview_gif",
        "frigate_get_camera_name_start_start_ts_end_end_ts_preview_mp4",
        "frigate_get_config_raw",
        "frigate_get_config_raw_paths",
        "frigate_get_logout",
        "frigate_get_media_sync_current",
        "frigate_get_preview_camera_name_start_start_ts_end_end_ts",
        "frigate_get_preview_camera_name_start_start_ts_end_end_ts_frames",
        "frigate_get_vod_camera_name_start_start_ts_end_end_ts",
        "frigate_get_vod_clip_camera_name_start_start_ts_end_end_ts",
        "frigate_patch_cases_case_id",
        "frigate_patch_export_event_id_rename",
        "frigate_post_camera_name_plus_frame_time",
        "frigate_post_camera_name_search_motion",
        "frigate_post_camera_name_search_motion_job_id_cancel",
        "frigate_post_cases",
        "frigate_post_chat_completion",
        "frigate_post_chat_execute",
        "frigate_post_classification_generate_examples_object",
        "frigate_post_classification_generate_examples_state",
        "frigate_post_classification_name_dataset_categorize",
        "frigate_post_classification_name_dataset_category_create",
        "frigate_post_classification_name_dataset_category_delete",
        "frigate_post_classification_name_dataset_category_reclassify",
        "frigate_post_classification_name_train",
        "frigate_post_classification_name_train_delete",
        "frigate_post_config_save",
        "frigate_post_debug_replay_start",
        "frigate_post_debug_replay_start_from_export",
        "frigate_post_debug_replay_stop",
        "frigate_post_description_generate",
        "frigate_post_events_camera_name_label_create",
        "frigate_post_events_event_id_attributes",
        "frigate_post_events_event_id_description",
        "frigate_post_events_event_id_plus",
        "frigate_post_events_event_id_recognized_license_plate",
        "frigate_post_events_event_id_retain",
        "frigate_post_events_event_id_sub_label",
        "frigate_post_export_camera_name_start_start_time_end_end_time",
        "frigate_post_export_custom_camera_name_start_start_time_e_9a3c0a",
        "frigate_post_exports_batch",
        "frigate_post_exports_delete",
        "frigate_post_exports_reassign",
        "frigate_post_faces_name_create",
        "frigate_post_faces_name_delete",
        "frigate_post_faces_name_reclassify",
        "frigate_post_faces_name_register",
        "frigate_post_faces_recognize",
        "frigate_post_faces_reprocess",
        "frigate_post_faces_train_name_classify",
        "frigate_post_genai_probe",
        "frigate_post_login",
        "frigate_post_media_sync",
        "frigate_post_notifications_register",
        "frigate_post_restart",
        "frigate_post_review_summarize_start_start_ts_end_end_ts",
        "frigate_post_reviews_delete",
        "frigate_post_reviews_viewed",
        "frigate_post_trigger_embedding",
        "frigate_post_users",
        "frigate_post_vlm_monitor",
        "frigate_put_audio_transcribe",
        "frigate_put_camera_camera_name_set_feature",
        "frigate_put_camera_camera_name_set_feature_sub_command",
        "frigate_put_classification_name_dataset_old_category_rename",
        "frigate_put_config_set",
        "frigate_put_events_event_id_description_regenerate",
        "frigate_put_events_event_id_end",
        "frigate_put_events_event_id_false_positive",
        "frigate_put_faces_old_name_rename",
        "frigate_put_go2rtc_streams_stream_name",
        "frigate_put_lpr_reprocess",
        "frigate_put_reindex",
        "frigate_put_trigger_embedding_camera_name_name",
        "frigate_put_users_username_password",
        "frigate_put_users_username_role",
    }
)

RAW_CONFIG_TOOLS = ("frigate_get_config_raw", "frigate_get_config_raw_paths")
WINDOW_CLIP = "frigate_get_camera_name_start_start_ts_end_end_ts_clip_mp4"


async def test_every_served_tool_has_its_declared_effect(backend):
    server, _recorder = backend(json_reply({}))
    served = registered_tools(server)

    assert not READ_TOOLS & DESTRUCTIVE_TOOLS
    assert set(served) == READ_TOOLS | DESTRUCTIVE_TOOLS
    for name, tool in served.items():
        destructive = name in DESTRUCTIVE_TOOLS
        assert is_declared_destructive(tool.fn) is destructive, name
        assert tool.annotations.destructive_hint is destructive, name
        assert tool.annotations.read_only_hint is not destructive, name
        assert ("confirm" in tool.parameters.get("properties", {})) is destructive, name


def minted(found: list[str]) -> str:
    """A secret that exists only for this run."""
    found.append(secrets.token_hex(16))
    return found[-1]


def config_reply(found: list[str]) -> dict:
    """A configuration reply with a secret in every place that can hold one."""
    url = f"rtsp://viewer:{minted(found)}@camera.invalid/stream"
    retention = {
        "record": {
            "enabled": True,
            "continuous": {"days": 0},
            "motion": {"days": 2.5},
            "alerts": {"retain": {"days": 30, "mode": "motion"}},
            "detections": {"retain": {"days": 10, "mode": minted(found)}},
            "export": {"hwaccel_args": minted(found)},
        },
        "snapshots": {
            "enabled": False,
            "retain": {"default": 7, "objects": {"person": 14, "car": url}},
        },
    }
    camera = {
        "enabled": True,
        "friendly_name": minted(found),
        "detect": {"enabled": True},
        "audio": {"enabled": False},
        "objects": {
            "track": ["person", "car"],
            "genai": {"api_key": minted(found)},
        },
        "zones": {"porch": {"coordinates": minted(found)}},
        "ffmpeg": {"inputs": [{"path": url}], "output_args": minted(found)},
        "ffmpeg_cmds": [{"cmd": url}],
        "live": {"streams": {"main": url}},
        "mqtt": {"password": minted(found)},
        "onvif": {"user": minted(found), "password": minted(found)},
        "notifications": {"email": minted(found)},
        "webui_url": url,
        "base_config": {"ffmpeg": {"inputs": [{"path": url}]}},
        "profiles": {"night": {"ffmpeg": {"inputs": [{"path": url}]}}},
        **retention,
    }
    return {
        "version": "0.18-0",
        "cameras": {"front_door": camera},
        **retention,
        "go2rtc": {"streams": {"front_door": [url]}},
        "mqtt": {"user": minted(found), "password": minted(found)},
        "genai": {"default": {"api_key": minted(found), "base_url": url}},
        "proxy": {"auth_secret": minted(found)},
        "auth": {"admin_first_time_login": minted(found)},
        "notifications": {"email": minted(found)},
        "environment_vars": {"TOKEN": minted(found)},
        "database": {"path": minted(found)},
        "a_field_added_later": minted(found),
    }


RETENTION = {
    "continuous_days": 0.0,
    "motion_days": 2.5,
    "alerts_days": 30.0,
    "alerts_mode": "motion",
    "detections_days": 10.0,
    "detections_mode": None,
    "snapshot_days": 7.0,
    "snapshot_object_days": [{"object": "person", "days": 14.0}],
}


def assert_absent(found: list[str], result) -> None:
    served = json.dumps(result.structured_content) + str(result.content)
    assert not [secret for secret in found if secret in served]


async def test_the_config_read_projects_its_allowlist_model(backend):
    found: list[str] = []
    config = config_reply(found)
    schema = {
        "title": "FrigateConfig",
        "type": "object",
        "required": ["cameras"],
        "properties": {
            "mqtt": {
                "title": "MQTT",
                "description": "Broker settings.",
                "type": "object",
                "default": {"password": minted(found)},
                "examples": [minted(found)],
            }
        },
        "$defs": {"MqttConfig": {"default": minted(found)}},
    }

    def respond(request: httpx.Request) -> httpx.Response:
        reply = schema if request.url.path.endswith("schema.json") else config
        return httpx.Response(200, json=reply)

    server, _recorder = backend(respond)
    async with Client(server) as mc:
        summary = await mc.call_tool("frigate_get_config", {})
        outline = await mc.call_tool("frigate_get_config_schema_json", {})
        tools = {tool.name: tool for tool in await mc.list_tools()}

    assert summary.structured_content == {
        "version": "0.18-0",
        "cameras": [
            {
                "name": "front_door",
                "enabled": True,
                "detect_enabled": True,
                "record_enabled": True,
                "snapshots_enabled": False,
                "audio_enabled": False,
                "zones": ["porch"],
                "tracked_objects": ["person", "car"],
                "retention": RETENTION,
            }
        ],
        "retention": RETENTION,
    }
    assert outline.structured_content == {
        "title": "FrigateConfig",
        "type": "object",
        "required": ["cameras"],
        "sections": [
            {
                "name": "mqtt",
                "title": "MQTT",
                "description": "Broker settings.",
                "type": "object",
            }
        ],
    }
    assert_absent(found, summary)
    assert_absent(found, outline)

    for name, model, raw in (
        ("frigate_get_config", ConfigSummary, config),
        ("frigate_get_config_schema_json", ConfigSchemaSummary, schema),
    ):
        with pytest.raises(ValidationError):
            model.model_validate(raw)
        served = tools[name].output_schema
        assert served["additionalProperties"] is False
        assert set(model.model_fields) <= set(served["properties"])
        assert all(
            branch["additionalProperties"] is False for branch in served["anyOf"]
        )


@pytest.mark.parametrize("reply", ["text", "list"])
async def test_a_reply_that_is_not_an_object_is_never_passed_through(backend, reply):
    secret = secrets.token_hex(16)

    def respond(request: httpx.Request) -> httpx.Response:
        if reply == "text":
            return httpx.Response(200, text=f"password: {secret}")
        return httpx.Response(200, json=[secret])

    server, _recorder = backend(respond)
    async with Client(server) as mc:
        with pytest.raises(ToolError, match=UNEXPECTED_REPLY) as failure:
            await mc.call_tool("frigate_get_config", {})
    assert secret not in str(failure.value)


async def test_value_bearing_config_reads_are_declared_destructive(
    backend, monkeypatch
):
    monkeypatch.delenv("SCION_ALLOW_DESTRUCTIVE", raising=False)
    content = {"mqtt": {"password": secrets.token_hex(16)}}
    server, recorder = backend(json_reply(content), allow_writes=False)
    async with Client(server) as mc:
        tools = {tool.name: tool for tool in await mc.list_tools()}
        for name in RAW_CONFIG_TOOLS:
            assert tools[name].annotations.destructive_hint is True
            refused = await mc.call_tool(name, {})
            assert refused.structured_content["cancelled"] is True
            assert "confirm=true" in refused.structured_content["reason"]
            assert refused.structured_content["write_class"] == "read"
        assert recorder.request_count == 0
        for name in RAW_CONFIG_TOOLS:
            served = await mc.call_tool(name, {"confirm": True})
            assert served.structured_content == content
    assert [request.url.query for request in recorder.requests] == [b"", b""]


async def test_a_confirmed_media_read_needs_no_write_switch(backend, monkeypatch):
    monkeypatch.delenv("SCION_ALLOW_DESTRUCTIVE", raising=False)
    window = {"camera_name": "front_door", "start_ts": 1.0, "end_ts": 2.0}

    def respond(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200, content=b"clip", headers={"content-type": "video/mp4"}
        )

    server, recorder = backend(respond, allow_writes=False)
    async with Client(server) as mc:
        refused = await mc.call_tool(WINDOW_CLIP, window)
        assert refused.structured_content["cancelled"] is True
        assert recorder.request_count == 0
        served = await mc.call_tool(WINDOW_CLIP, {**window, "confirm": True})
    assert served.structured_content["media_type"] == "video/mp4"
    assert recorder.request_count == 1
    assert b"confirm" not in recorder.requests[0].url.query
