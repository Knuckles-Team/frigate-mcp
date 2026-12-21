---
name: frigate-operations
description: Operate a Frigate NVR through the frigate-mcp connector - review detection events with clips, thumbnails and snapshots; query timelines and typed detection metadata; retrieve recordings and playback windows; monitor camera status; govern configuration, retention, exports, accounts and model training.
license: MIT
tags: [frigate, nvr, cameras, events, security, mcp]
metadata:
  version: '0.1.0'
---

# Frigate operations

The frigate-mcp connector serves one tool per operation of the published
Frigate v0.18.4 OpenAPI catalog (`frigate_<method>_<path>` names). This skill
covers the workflows an operator actually runs.

## Auth and instance

- The connector is configured from the environment only:
  `FRIGATE_MCP_BASE_URL` (instance URL, e.g. `https://frigate.example/api`)
  and `FRIGATE_MCP_API_KEY` (a credential *reference*: `env://NAME` or
  `openbao://...`). The token travels as the `frigate_token` cookie; it is
  never a tool argument.
- Unconfigured or invalid configuration produces a structured refusal
  (`FRIGATE_NOT_CONFIGURED` / `FRIGATE_CONFIG_INVALID`) instead of an error.

## Review events

1. `frigate_get_events` — filter by `camera`, `label`, `sub_label`, `zone`,
   `after`/`before` (epoch seconds), `limit`/`offset`, `has_clip`,
   `has_snapshot`.
2. `frigate_get_event` for one event's full record (id, camera, label,
   times, zones, `data` with the typed detection metadata).
3. Media for triage: `frigate_get_event_clip_event_id_clip_mp4`,
   `frigate_get_event_thumbnail_event_id_thumbnail_extension`,
   `frigate_get_event_snapshot_event_id_snapshot_jpg`. Binary responses come
   back as a JSON envelope: `{media_type, size_bytes, sha256, content_base64}`.
4. Triage actions (all writes, see below): `frigate_put_event_false_positive_event_id_put`,
   `frigate_post_event_sub_label_event_id_sub_label_post`,
   `frigate_post_event_attributes_event_id_attributes_post`,
   `frigate_post_event_retain_event_id_retain_post` /
   `frigate_delete_event_retain`.

## Monitor cameras

- Status and live frames: `frigate_get_camera_name` (per-camera status),
  `frigate_get_camera_name_latest_extension`,
  `frigate_get_camera_name_grid_jpg`, `frigate_get_go2rtc_streams`.
- PTZ and motion search: `frigate_get_camera_name_ptz_info`,
  `frigate_post_camera_name_search_motion`,
  `frigate_get_camera_name_search_motion_job_id`.

## Recordings and timeline

- `frigate_get_timeline` / `frigate_get_timeline_hourly` for the detection
  timeline; `frigate_get_recordings_summary`,
  `frigate_get_recordings_storage`, `frigate_get_recordings_unavailable`.
- Playback windows: `frigate_get_vod_camera_name_start_start_ts_end_end_ts`,
  `frigate_get_vod_clip_camera_name_start_start_ts_end_end_ts_clip_mp4`.
- Exports: `frigate_get_exports`, `frigate_post_export_camera_name_start_start_time_end_end_time`,
  `frigate_get_jobs_export`.

## Detections and models

- Labels: `frigate_get_labels`, `frigate_get_sub_labels`,
  `frigate_get_audio_labels`; objects: `frigate_get_recognized_license_plates`,
  `frigate_get_faces`, `frigate_get_keyframe_analysis`.
- Training (writes): classification datasets and training under
  `frigate_post_classification_name_train`, face registration under
  `frigate_post_faces_name_register` (multipart file arrives as a base64
  text part).

## Writes, config and accounts

Every non-read tool is governance-gated:

- Writes are refused (`WRITES_DISABLED`) unless the operator enabled them
  (`FRIGATE_MCP_ALLOW_WRITES`), and each write needs `confirm=true` (or an
  elicitation) before it reaches the NVR.
- `frigate_get_config` and `frigate_get_config_schema_json` serve a summary:
  cameras, zones, tracked objects and retention, or the section outline.
- The raw configuration (`frigate_get_config_raw`,
  `frigate_get_config_raw_paths`) holds credentials, so it is destructive, as
  are logout, first-time login, the media sync job read and the time-window
  clip, preview and VOD reads. They need `confirm=true` but no write switch;
  a gateway also asks a person to approve them.
- Config changes go through `frigate_get_config_raw` → edit →
  `frigate_post_config_save` (the body is the YAML/JSON config text, plus the
  `save_option` query) or `frigate_put_config_set`.
- Accounts: `frigate_post_users`, `frigate_put_users_username_password`,
  `frigate_put_users_username_role`, `frigate_post_login`, `frigate_get_auth`.

## Pagination and errors

- List endpoints paginate with `limit`/`offset` (and time windows with
  `after`/`before`) exactly as the Frigate contract defines them; always pass
  them through rather than fetching everything.
- Non-2xx backend answers surface as tool errors; governance refusals are
  structured results (`cancelled`, `operation`, `reason`, `write_class`).
