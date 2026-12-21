"""Surface contracts: tool use, links, data locations and business roles.

Grouped by resource workflow over the pinned Frigate v0.18.4 catalog:
every served tool appears in exactly one contract step, and the refusal
codes are the connector's own governance codes plus the backend's
auth and existence errors. Drafted against the served surface;
edit freely.
"""

from __future__ import annotations

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        task="review-events",
        steps=(
            ToolStep(
                tool="frigate_delete_cases_case_id",
                params=(
                    "case_id",
                    "confirm",
                    "delete_exports",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_delete_events",
                params=(
                    "confirm",
                    "event_ids",
                ),
                result=(
                    "deleted_events",
                    "not_found_events",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_delete_events_event_id",
                params=(
                    "confirm",
                    "event_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_delete_events_event_id_retain",
                params=(
                    "confirm",
                    "event_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_delete_review_review_id_viewed",
                params=(
                    "confirm",
                    "review_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_cases",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_cases_case_id",
                params=("case_id",),
                result=(
                    "created_at",
                    "description",
                    "id",
                    "name",
                    "updated_at",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_cases_case_id_download",
                params=("case_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_event_ids",
                params=("ids",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events",
                params=(
                    "after",
                    "attributes",
                    "before",
                    "camera",
                    "cameras",
                    "event_id",
                    "favorites",
                    "has_clip",
                    "has_snapshot",
                    "in_progress",
                    "include_thumbnails",
                    "is_submitted",
                    "label",
                    "labels",
                    "limit",
                    "max_length",
                    "max_score",
                    "max_speed",
                    "min_length",
                    "min_score",
                    "min_speed",
                    "offset",
                    "recognized_license_plate",
                    "sort",
                    "sub_label",
                    "sub_labels",
                    "time_range",
                    "timezone",
                    "zone",
                    "zones",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_event_id",
                params=("event_id",),
                result=(
                    "camera",
                    "data",
                    "detector_type",
                    "end_time",
                    "false_positive",
                    "has_clip",
                    "has_snapshot",
                    "id",
                    "label",
                    "model_hash",
                    "model_type",
                    "plus_id",
                    "retain_indefinitely",
                    "start_time",
                    "sub_label",
                    "thumbnail",
                    "zones",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_explore",
                params=("limit",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_search",
                params=(
                    "after",
                    "attributes",
                    "before",
                    "cameras",
                    "event_id",
                    "has_clip",
                    "has_snapshot",
                    "include_thumbnails",
                    "is_submitted",
                    "labels",
                    "limit",
                    "max_score",
                    "max_speed",
                    "min_score",
                    "min_speed",
                    "offset",
                    "query",
                    "recognized_license_plate",
                    "search_type",
                    "sort",
                    "sub_labels",
                    "time_range",
                    "timezone",
                    "zones",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_summary",
                params=(
                    "has_clip",
                    "has_snapshot",
                    "timezone",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review",
                params=(
                    "after",
                    "before",
                    "cameras",
                    "labels",
                    "limit",
                    "reviewed",
                    "severity",
                    "zones",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review_activity_motion",
                params=(
                    "after",
                    "before",
                    "cameras",
                    "scale",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review_event_event_id",
                params=("event_id",),
                result=(
                    "camera",
                    "data",
                    "end_time",
                    "has_been_reviewed",
                    "id",
                    "severity",
                    "start_time",
                    "thumb_path",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review_event_id_preview",
                params=(
                    "event_id",
                    "format",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review_ids",
                params=("ids",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review_review_id",
                params=("review_id",),
                result=(
                    "camera",
                    "data",
                    "end_time",
                    "has_been_reviewed",
                    "id",
                    "severity",
                    "start_time",
                    "thumb_path",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review_summary",
                params=(
                    "cameras",
                    "labels",
                    "timezone",
                    "zones",
                ),
                result=(
                    "last24Hours",
                    "root",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_patch_cases_case_id",
                params=(
                    "case_id",
                    "confirm",
                    "description",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_cases",
                params=(
                    "confirm",
                    "description",
                    "name",
                ),
                result=(
                    "created_at",
                    "description",
                    "id",
                    "name",
                    "updated_at",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_events_camera_name_label_create",
                params=(
                    "camera_name",
                    "confirm",
                    "draw",
                    "duration",
                    "include_recording",
                    "label",
                    "pre_capture",
                    "score",
                    "sub_label",
                ),
                result=(
                    "event_id",
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_events_event_id_attributes",
                params=(
                    "attributes",
                    "confirm",
                    "event_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_events_event_id_description",
                params=(
                    "confirm",
                    "description",
                    "event_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_events_event_id_plus",
                params=(
                    "confirm",
                    "event_id",
                    "include_annotation",
                ),
                result=(
                    "plus_id",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_events_event_id_recognized_license_plate",
                params=(
                    "confirm",
                    "event_id",
                    "recognizedLicensePlate",
                    "recognizedLicensePlateScore",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_events_event_id_retain",
                params=(
                    "confirm",
                    "event_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_events_event_id_sub_label",
                params=(
                    "camera",
                    "confirm",
                    "event_id",
                    "subLabel",
                    "subLabelScore",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_review_summarize_start_start_ts_end_end_ts",
                params=(
                    "confirm",
                    "end_ts",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_reviews_delete",
                params=(
                    "confirm",
                    "ids",
                    "reviewed",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_reviews_viewed",
                params=(
                    "confirm",
                    "ids",
                    "reviewed",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_events_event_id_description_regenerate",
                params=(
                    "confirm",
                    "event_id",
                    "force",
                    "source",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_events_event_id_end",
                params=(
                    "confirm",
                    "end_time",
                    "event_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_events_event_id_false_positive",
                params=(
                    "confirm",
                    "event_id",
                ),
                result=(
                    "plus_id",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="retrieve-recorded-media",
        steps=(
            ToolStep(
                tool="frigate_get_camera_name_label_best_jpg",
                params=(
                    "camera_name",
                    "label",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_label_clip_mp4",
                params=(
                    "camera_name",
                    "label",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_label_snapshot_jpg",
                params=(
                    "camera_name",
                    "label",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_label_thumbnail_jpg",
                params=(
                    "camera_name",
                    "label",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_recordings_frame_time_snapshot_format",
                params=(
                    "camera_name",
                    "format",
                    "frame_time",
                    "height",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_start_start_ts_end_end_ts_clip_mp4",
                params=(
                    "camera_name",
                    "confirm",
                    "end_ts",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_start_start_ts_end_end_ts_preview_gif",
                params=(
                    "camera_name",
                    "confirm",
                    "end_ts",
                    "max_cache_age",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_start_start_ts_end_end_ts_preview_mp4",
                params=(
                    "camera_name",
                    "confirm",
                    "end_ts",
                    "max_cache_age",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_event_id_clip_mp4",
                params=(
                    "event_id",
                    "padding",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_event_id_preview_gif",
                params=("event_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_event_id_snapshot_clean_webp",
                params=(
                    "download",
                    "event_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_event_id_snapshot_jpg",
                params=(
                    "bbox",
                    "crop",
                    "download",
                    "event_id",
                    "height",
                    "quality",
                    "timestamp",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_events_event_id_thumbnail_extension",
                params=(
                    "event_id",
                    "extension",
                    "format",
                    "max_cache_age",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_preview_camera_name_start_start_ts_end_end_ts",
                params=(
                    "camera_name",
                    "confirm",
                    "end_ts",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_preview_camera_name_start_start_ts_end_end_ts_frames",
                params=(
                    "camera_name",
                    "confirm",
                    "end_ts",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_preview_file_name_thumbnail_jpg",
                params=("file_name",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_preview_file_name_thumbnail_webp",
                params=("file_name",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_preview_year_month_day_hour_camera_name_tz_name",
                params=(
                    "camera_name",
                    "day",
                    "hour",
                    "tz_name",
                    "year_month",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_review_review_id_clip_mp4",
                params=(
                    "padding",
                    "review_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_vod_camera_name_start_start_ts_end_end_ts",
                params=(
                    "camera_name",
                    "confirm",
                    "end_ts",
                    "force_discontinuity",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_vod_clip_camera_name_start_start_ts_end_end_ts",
                params=(
                    "camera_name",
                    "confirm",
                    "end_ts",
                    "start_ts",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_vod_event_event_id",
                params=(
                    "event_id",
                    "padding",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_vod_year_month_day_hour_camera_name",
                params=(
                    "camera_name",
                    "day",
                    "hour",
                    "year_month",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_vod_year_month_day_hour_camera_name_tz_name",
                params=(
                    "camera_name",
                    "day",
                    "hour",
                    "tz_name",
                    "year_month",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="monitor-cameras",
        steps=(
            ToolStep(
                tool="frigate_delete_camera_name_region_grid",
                params=(
                    "camera_name",
                    "confirm",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_delete_cameras_camera_name",
                params=(
                    "camera_name",
                    "confirm",
                    "delete_exports",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_delete_go2rtc_streams_stream_name",
                params=(
                    "confirm",
                    "stream_name",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name",
                params=(
                    "bbox",
                    "camera_name",
                    "fps",
                    "height",
                    "mask",
                    "motion",
                    "regions",
                    "timestamp",
                    "zones",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_grid_jpg",
                params=(
                    "camera_name",
                    "color",
                    "font_scale",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_latest_extension",
                params=(
                    "bbox",
                    "camera_name",
                    "extension",
                    "height",
                    "mask",
                    "motion",
                    "paths",
                    "quality",
                    "regions",
                    "store",
                    "timestamp",
                    "zones",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_ptz_info",
                params=("camera_name",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_search_motion_job_id",
                params=(
                    "camera_name",
                    "job_id",
                ),
                result=(
                    "error_message",
                    "message",
                    "metrics",
                    "progress",
                    "results",
                    "scanning_timestamp",
                    "status",
                    "success",
                    "total_frames_processed",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_go2rtc_streams",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_go2rtc_streams_stream_name",
                params=("stream_name",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_triggers_status_camera_name",
                params=("camera_name",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_camera_name_search_motion",
                params=(
                    "camera_name",
                    "confirm",
                    "end_time",
                    "max_results",
                    "min_area",
                    "parallel",
                    "polygon_points",
                    "start_time",
                    "threshold",
                ),
                result=(
                    "job_id",
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_camera_name_search_motion_job_id_cancel",
                params=(
                    "camera_name",
                    "confirm",
                    "job_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_camera_camera_name_set_feature",
                params=(
                    "camera_name",
                    "confirm",
                    "feature",
                    "sub_command",
                    "value",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_camera_camera_name_set_feature_sub_command",
                params=(
                    "camera_name",
                    "confirm",
                    "feature",
                    "sub_command",
                    "value",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_go2rtc_streams_stream_name",
                params=(
                    "confirm",
                    "src",
                    "stream_name",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="inspect-detections",
        steps=(
            ToolStep(
                tool="frigate_get_audio_labels",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_classification_attributes",
                params=(
                    "group_by_model",
                    "object_type",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_classification_name_dataset",
                params=("name",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_faces",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_keyframe_analysis",
                params=("camera",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_labels",
                params=("camera",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_recognized_license_plates",
                params=("split_joined",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_sub_labels",
                params=("split_joined",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_timeline",
                params=(
                    "camera",
                    "limit",
                    "source_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_timeline_hourly",
                params=(
                    "after",
                    "before",
                    "cameras",
                    "labels",
                    "limit",
                    "timezone",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_camera_name_plus_frame_time",
                params=(
                    "camera_name",
                    "confirm",
                    "frame_time",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="manage-recordings",
        steps=(
            ToolStep(
                tool="frigate_delete_recordings_start_start_end_end",
                params=(
                    "cameras",
                    "confirm",
                    "end",
                    "keep",
                    "start",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_recordings",
                params=(
                    "after",
                    "before",
                    "camera_name",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_camera_name_recordings_summary",
                params=(
                    "camera_name",
                    "timezone",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_exports",
                params=(
                    "cameras",
                    "end_date",
                    "export_case_id",
                    "start_date",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_exports_export_id",
                params=("export_id",),
                result=(
                    "camera",
                    "date",
                    "export_case_id",
                    "id",
                    "in_progress",
                    "name",
                    "thumb_path",
                    "video_path",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_jobs_export",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_jobs_export_export_id",
                params=("export_id",),
                result=(
                    "camera",
                    "current_step",
                    "end_time",
                    "error_message",
                    "export_case_id",
                    "id",
                    "job_type",
                    "name",
                    "progress_percent",
                    "request_end_time",
                    "request_start_time",
                    "results",
                    "start_time",
                    "status",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_recordings_storage",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_recordings_summary",
                params=(
                    "cameras",
                    "timezone",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_recordings_unavailable",
                params=(
                    "after",
                    "before",
                    "cameras",
                    "scale",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_patch_export_event_id_rename",
                params=(
                    "confirm",
                    "event_id",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_export_camera_name_start_start_time_end_end_time",
                params=(
                    "camera_name",
                    "chapters",
                    "confirm",
                    "end_time",
                    "export_case_id",
                    "image_path",
                    "name",
                    "source",
                    "start_time",
                ),
                result=(
                    "export_id",
                    "message",
                    "status",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_export_custom_camera_name_start_start_time_e_9a3c0a",
                params=(
                    "camera_name",
                    "confirm",
                    "cpu_fallback",
                    "end_time",
                    "export_case_id",
                    "ffmpeg_input_args",
                    "ffmpeg_output_args",
                    "image_path",
                    "name",
                    "source",
                    "start_time",
                ),
                result=(
                    "export_id",
                    "message",
                    "status",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_exports_batch",
                params=(
                    "confirm",
                    "export_case_id",
                    "items",
                    "new_case_description",
                    "new_case_name",
                ),
                result=(
                    "export_case_id",
                    "export_ids",
                    "results",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_exports_delete",
                params=(
                    "confirm",
                    "ids",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_exports_reassign",
                params=(
                    "confirm",
                    "export_case_id",
                    "ids",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="govern-config",
        steps=(
            ToolStep(
                tool="frigate_delete_vlm_monitor",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_config",
                result=(
                    "cameras",
                    "retention",
                    "version",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_config_raw",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_config_raw_paths",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_config_schema_json",
                result=(
                    "required",
                    "sections",
                    "title",
                    "type",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_debug_replay_status",
                result=(
                    "active",
                    "end_time",
                    "live_ready",
                    "replay_camera",
                    "source_camera",
                    "start_time",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_ffmpeg_presets",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_genai_models",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_plus_models",
                params=("filterByCurrentModelDetector",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_vlm_monitor",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_config_save",
                params=(
                    "body",
                    "confirm",
                    "save_option",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_debug_replay_start",
                params=(
                    "camera",
                    "confirm",
                    "end_time",
                    "start_time",
                ),
                result=(
                    "job_id",
                    "replay_camera",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_debug_replay_start_from_export",
                params=(
                    "confirm",
                    "export_id",
                ),
                result=(
                    "job_id",
                    "replay_camera",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_debug_replay_stop",
                params=("confirm",),
                result=("success",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_genai_probe",
                params=(
                    "api_key",
                    "base_url",
                    "confirm",
                    "name",
                    "provider",
                    "provider_options",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_restart",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_vlm_monitor",
                params=(
                    "camera",
                    "condition",
                    "confirm",
                    "labels",
                    "max_duration_minutes",
                    "zones",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_config_set",
                params=(
                    "config_data",
                    "confirm",
                    "requires_restart",
                    "skip_save",
                    "update_topic",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_reindex",
                params=("confirm",),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="administer-account",
        steps=(
            ToolStep(
                tool="frigate_delete_users_username",
                params=(
                    "confirm",
                    "username",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_auth",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_auth_first_time_login",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_logout",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_notifications_pubkey",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_profile",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_profile_active",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_profiles",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_users",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_login",
                params=(
                    "confirm",
                    "password",
                    "user",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_notifications_register",
                params=(
                    "body",
                    "confirm",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_users",
                params=(
                    "confirm",
                    "password",
                    "role",
                    "username",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_users_username_password",
                params=(
                    "confirm",
                    "old_password",
                    "password",
                    "username",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_users_username_role",
                params=(
                    "confirm",
                    "role",
                    "username",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="train-models",
        steps=(
            ToolStep(
                tool="frigate_delete_classification_name",
                params=(
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_delete_trigger_embedding_camera_name_name",
                params=(
                    "camera_name",
                    "confirm",
                    "name",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_classification_name_train",
                params=("name",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_generate_examples_object",
                params=(
                    "confirm",
                    "label",
                    "model_name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_generate_examples_state",
                params=(
                    "cameras",
                    "confirm",
                    "model_name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_name_dataset_categorize",
                params=(
                    "body",
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_name_dataset_category_create",
                params=(
                    "category",
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_name_dataset_category_delete",
                params=(
                    "body",
                    "category",
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_name_dataset_category_reclassify",
                params=(
                    "body",
                    "category",
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_name_train",
                params=(
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_classification_name_train_delete",
                params=(
                    "body",
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_description_generate",
                params=(
                    "confirm",
                    "description",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_faces_name_create",
                params=(
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_faces_name_delete",
                params=(
                    "confirm",
                    "ids",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_faces_name_reclassify",
                params=(
                    "body",
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_faces_name_register",
                params=(
                    "confirm",
                    "file",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_faces_recognize",
                params=(
                    "confirm",
                    "file",
                ),
                result=(
                    "face_name",
                    "score",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_faces_reprocess",
                params=(
                    "body",
                    "confirm",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_faces_train_name_classify",
                params=(
                    "body",
                    "confirm",
                    "name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_trigger_embedding",
                params=(
                    "camera_name",
                    "confirm",
                    "data",
                    "name",
                    "threshold",
                    "type",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_audio_transcribe",
                params=(
                    "confirm",
                    "event_id",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_classification_name_dataset_old_category_rename",
                params=(
                    "body",
                    "confirm",
                    "name",
                    "old_category",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_faces_old_name_rename",
                params=(
                    "confirm",
                    "new_name",
                    "old_name",
                ),
                result=(
                    "message",
                    "success",
                ),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_lpr_reprocess",
                params=(
                    "confirm",
                    "event_id",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_put_trigger_embedding_camera_name_name",
                params=(
                    "camera_name",
                    "confirm",
                    "data",
                    "name",
                    "threshold",
                    "type",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="system-operations",
        steps=(
            ToolStep(
                tool="frigate_get_ffprobe",
                params=(
                    "detailed",
                    "paths",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_ffprobe_snapshot",
                params=(
                    "timeout",
                    "url",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_logs_service",
                params=(
                    "download",
                    "end",
                    "service",
                    "start",
                    "stream",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_media_sync_current",
                params=("confirm",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_media_sync_status_job_id",
                params=("job_id",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_metrics",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_nvinfo",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_onvif_probe",
                params=(
                    "auth_type",
                    "host",
                    "password",
                    "port",
                    "test",
                    "username",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_reolink_detect",
                params=(
                    "host",
                    "password",
                    "username",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_stats",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_stats_history",
                params=("keys",),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_vainfo",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_version",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_media_sync",
                params=(
                    "confirm",
                    "dry_run",
                    "force",
                    "media_types",
                    "verbose",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="other-operations",
        steps=(
            ToolStep(
                tool="frigate_get_chat_tools",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_get_root",
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_chat_completion",
                params=(
                    "confirm",
                    "enable_thinking",
                    "max_tool_iterations",
                    "messages",
                    "stream",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
            ToolStep(
                tool="frigate_post_chat_execute",
                params=(
                    "arguments",
                    "confirm",
                    "tool_name",
                ),
                result=("result",),
                refusals=(
                    Refusal(
                        code="FRIGATE_NOT_CONFIGURED",
                        when="the connector has no configured Frigate instance",
                    ),
                    Refusal(
                        code="FRIGATE_CONFIG_INVALID",
                        when="the configured credential reference cannot be resolved",
                    ),
                    Refusal(
                        code="WRITES_DISABLED",
                        when="writes are disabled on this connector",
                    ),
                    Refusal(
                        code="CONFIRMATION_REQUIRED",
                        when="the call was not confirmed with confirm=true or an elicitation",
                    ),
                ),
            ),
        ),
    ),
)

LINKS = (
    SurfaceLink(
        task="operate-frigate-mcp",
        tools=(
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
            "frigate_get_audio_labels",
            "frigate_get_auth",
            "frigate_get_auth_first_time_login",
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
            "frigate_get_camera_name_start_start_ts_end_end_ts_clip_mp4",
            "frigate_get_camera_name_start_start_ts_end_end_ts_preview_gif",
            "frigate_get_camera_name_start_start_ts_end_end_ts_preview_mp4",
            "frigate_get_cases",
            "frigate_get_cases_case_id",
            "frigate_get_cases_case_id_download",
            "frigate_get_chat_tools",
            "frigate_get_classification_attributes",
            "frigate_get_classification_name_dataset",
            "frigate_get_classification_name_train",
            "frigate_get_config",
            "frigate_get_config_raw",
            "frigate_get_config_raw_paths",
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
            "frigate_get_logout",
            "frigate_get_logs_service",
            "frigate_get_media_sync_current",
            "frigate_get_media_sync_status_job_id",
            "frigate_get_metrics",
            "frigate_get_notifications_pubkey",
            "frigate_get_nvinfo",
            "frigate_get_onvif_probe",
            "frigate_get_plus_models",
            "frigate_get_preview_camera_name_start_start_ts_end_end_ts",
            "frigate_get_preview_camera_name_start_start_ts_end_end_ts_frames",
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
            "frigate_get_vod_camera_name_start_start_ts_end_end_ts",
            "frigate_get_vod_clip_camera_name_start_start_ts_end_end_ts",
            "frigate_get_vod_event_event_id",
            "frigate_get_vod_year_month_day_hour_camera_name",
            "frigate_get_vod_year_month_day_hour_camera_name_tz_name",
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
        ),
        prompts=("frigate-mcp-operator",),
    ),
    SurfaceLink(
        task="secure-the-sites",
        tools=(
            "frigate_delete_camera_name_region_grid",
            "frigate_delete_cameras_camera_name",
            "frigate_delete_cases_case_id",
            "frigate_delete_events",
            "frigate_delete_events_event_id",
            "frigate_delete_events_event_id_retain",
            "frigate_delete_go2rtc_streams_stream_name",
            "frigate_delete_review_review_id_viewed",
            "frigate_get_audio_labels",
            "frigate_get_camera_name",
            "frigate_get_camera_name_grid_jpg",
            "frigate_get_camera_name_label_best_jpg",
            "frigate_get_camera_name_label_clip_mp4",
            "frigate_get_camera_name_label_snapshot_jpg",
            "frigate_get_camera_name_label_thumbnail_jpg",
            "frigate_get_camera_name_latest_extension",
            "frigate_get_camera_name_ptz_info",
            "frigate_get_camera_name_recordings_frame_time_snapshot_format",
            "frigate_get_camera_name_search_motion_job_id",
            "frigate_get_camera_name_start_start_ts_end_end_ts_clip_mp4",
            "frigate_get_camera_name_start_start_ts_end_end_ts_preview_gif",
            "frigate_get_camera_name_start_start_ts_end_end_ts_preview_mp4",
            "frigate_get_cases",
            "frigate_get_cases_case_id",
            "frigate_get_cases_case_id_download",
            "frigate_get_classification_attributes",
            "frigate_get_classification_name_dataset",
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
            "frigate_get_faces",
            "frigate_get_go2rtc_streams",
            "frigate_get_go2rtc_streams_stream_name",
            "frigate_get_keyframe_analysis",
            "frigate_get_labels",
            "frigate_get_preview_camera_name_start_start_ts_end_end_ts",
            "frigate_get_preview_camera_name_start_start_ts_end_end_ts_frames",
            "frigate_get_preview_file_name_thumbnail_jpg",
            "frigate_get_preview_file_name_thumbnail_webp",
            "frigate_get_preview_year_month_day_hour_camera_name_tz_name",
            "frigate_get_recognized_license_plates",
            "frigate_get_review",
            "frigate_get_review_activity_motion",
            "frigate_get_review_event_event_id",
            "frigate_get_review_event_id_preview",
            "frigate_get_review_ids",
            "frigate_get_review_review_id",
            "frigate_get_review_review_id_clip_mp4",
            "frigate_get_review_summary",
            "frigate_get_sub_labels",
            "frigate_get_timeline",
            "frigate_get_timeline_hourly",
            "frigate_get_triggers_status_camera_name",
            "frigate_get_vod_camera_name_start_start_ts_end_end_ts",
            "frigate_get_vod_clip_camera_name_start_start_ts_end_end_ts",
            "frigate_get_vod_event_event_id",
            "frigate_get_vod_year_month_day_hour_camera_name",
            "frigate_get_vod_year_month_day_hour_camera_name_tz_name",
            "frigate_patch_cases_case_id",
            "frigate_post_camera_name_plus_frame_time",
            "frigate_post_camera_name_search_motion",
            "frigate_post_camera_name_search_motion_job_id_cancel",
            "frigate_post_cases",
            "frigate_post_events_camera_name_label_create",
            "frigate_post_events_event_id_attributes",
            "frigate_post_events_event_id_description",
            "frigate_post_events_event_id_plus",
            "frigate_post_events_event_id_recognized_license_plate",
            "frigate_post_events_event_id_retain",
            "frigate_post_events_event_id_sub_label",
            "frigate_post_review_summarize_start_start_ts_end_end_ts",
            "frigate_post_reviews_delete",
            "frigate_post_reviews_viewed",
            "frigate_put_camera_camera_name_set_feature",
            "frigate_put_camera_camera_name_set_feature_sub_command",
            "frigate_put_events_event_id_description_regenerate",
            "frigate_put_events_event_id_end",
            "frigate_put_events_event_id_false_positive",
            "frigate_put_go2rtc_streams_stream_name",
        ),
        prompts=("frigate-mcp-security-operator",),
        skills=("frigate-operations",),
    ),
    SurfaceLink(
        task="administer-the-nvr",
        tools=(
            "frigate_delete_camera_name_region_grid",
            "frigate_delete_cameras_camera_name",
            "frigate_delete_classification_name",
            "frigate_delete_go2rtc_streams_stream_name",
            "frigate_delete_recordings_start_start_end_end",
            "frigate_delete_trigger_embedding_camera_name_name",
            "frigate_delete_users_username",
            "frigate_delete_vlm_monitor",
            "frigate_get_auth",
            "frigate_get_auth_first_time_login",
            "frigate_get_camera_name",
            "frigate_get_camera_name_grid_jpg",
            "frigate_get_camera_name_latest_extension",
            "frigate_get_camera_name_ptz_info",
            "frigate_get_camera_name_recordings",
            "frigate_get_camera_name_recordings_summary",
            "frigate_get_camera_name_search_motion_job_id",
            "frigate_get_chat_tools",
            "frigate_get_classification_name_train",
            "frigate_get_config",
            "frigate_get_config_raw",
            "frigate_get_config_raw_paths",
            "frigate_get_config_schema_json",
            "frigate_get_debug_replay_status",
            "frigate_get_exports",
            "frigate_get_exports_export_id",
            "frigate_get_ffmpeg_presets",
            "frigate_get_ffprobe",
            "frigate_get_ffprobe_snapshot",
            "frigate_get_genai_models",
            "frigate_get_go2rtc_streams",
            "frigate_get_go2rtc_streams_stream_name",
            "frigate_get_jobs_export",
            "frigate_get_jobs_export_export_id",
            "frigate_get_logout",
            "frigate_get_logs_service",
            "frigate_get_media_sync_current",
            "frigate_get_media_sync_status_job_id",
            "frigate_get_metrics",
            "frigate_get_notifications_pubkey",
            "frigate_get_nvinfo",
            "frigate_get_onvif_probe",
            "frigate_get_plus_models",
            "frigate_get_profile",
            "frigate_get_profile_active",
            "frigate_get_profiles",
            "frigate_get_recordings_storage",
            "frigate_get_recordings_summary",
            "frigate_get_recordings_unavailable",
            "frigate_get_reolink_detect",
            "frigate_get_root",
            "frigate_get_stats",
            "frigate_get_stats_history",
            "frigate_get_triggers_status_camera_name",
            "frigate_get_users",
            "frigate_get_vainfo",
            "frigate_get_version",
            "frigate_get_vlm_monitor",
            "frigate_patch_export_event_id_rename",
            "frigate_post_camera_name_search_motion",
            "frigate_post_camera_name_search_motion_job_id_cancel",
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
            "frigate_post_trigger_embedding",
            "frigate_post_users",
            "frigate_post_vlm_monitor",
            "frigate_put_audio_transcribe",
            "frigate_put_camera_camera_name_set_feature",
            "frigate_put_camera_camera_name_set_feature_sub_command",
            "frigate_put_classification_name_dataset_old_category_rename",
            "frigate_put_config_set",
            "frigate_put_faces_old_name_rename",
            "frigate_put_go2rtc_streams_stream_name",
            "frigate_put_lpr_reprocess",
            "frigate_put_reindex",
            "frigate_put_trigger_embedding_camera_name_name",
            "frigate_put_users_username_password",
            "frigate_put_users_username_role",
        ),
        prompts=("frigate-mcp-nvr-administrator",),
    ),
)

LOCATIONS = (
    DataLocation(
        name="frigate-events",
        holds=(
            "FrigateEvent",
            "FrigateDetection",
        ),
        instance="FRIGATE_MCP_BASE_URL",
        read_tool="frigate_get_events",
        federation_key="event_id",
    ),
    DataLocation(
        name="frigate-cameras",
        holds=("FrigateCamera",),
        instance="FRIGATE_MCP_BASE_URL",
        read_tool="frigate_get_config",
        federation_key="camera_name",
    ),
    DataLocation(
        name="frigate-recordings",
        holds=("FrigateRecording",),
        instance="FRIGATE_MCP_BASE_URL",
        read_tool="frigate_get_recordings_summary",
        federation_key="camera_name",
    ),
)

ROLES = (
    BusinessRole(
        name="video-security-operator",
        tasks=(
            "review-events",
            "retrieve-recorded-media",
            "monitor-cameras",
            "inspect-detections",
        ),
        description="Watches the cameras, triages detection events and pulls the media that proves or clears an alert.",
    ),
    BusinessRole(
        name="nvr-administrator",
        tasks=(
            "govern-config",
            "administer-account",
            "manage-recordings",
            "train-models",
            "system-operations",
            "monitor-cameras",
            "other-operations",
        ),
        description="Governs the NVR: configuration, retention, exports, accounts, integrations and model training.",
    ),
)
