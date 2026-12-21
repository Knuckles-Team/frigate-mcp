"""Declared effects and closed configuration models (CONN-FRIGATE-MCP-R012).

The one mechanism :func:`frigate_mcp.backend.register_backend` applies to
every catalog tool. The effect of a tool follows its HTTP verb and the
explicit declarations below, never its name: every non-GET operation and every
GET in :data:`DESTRUCTIVE_READS` is destructive, every other GET is a read.

The provider's tools carry no function of their own, so each one is served
through a function that runs the call; a destructive tool's function carries
the SDK ``destructive_operation`` declaration, and its hints follow it.

The configuration reads in :data:`PROJECTIONS` stay read-only: their replies
are rebuilt field by field onto closed models, so nothing the backend adds or
mints at run time reaches the caller.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

from fastmcp.exceptions import ToolError
from fastmcp.tools import Tool, ToolResult
from mcp.types import ToolAnnotations
from pydantic import BaseModel, ConfigDict
from pydantic.json_schema import SkipJsonSchema
from scion_sdk.mcp.destructive import destructive_operation, is_declared_destructive

__all__ = [
    "DESTRUCTIVE_READS",
    "PROJECTIONS",
    "UNEXPECTED_REPLY",
    "ConfigSchemaSummary",
    "ConfigSummary",
    "DeclaredTool",
    "Projection",
    "declare_effect",
]

UNEXPECTED_REPLY = "FRIGATE_UNEXPECTED_REPLY"

#: The GET operations that are destructive all the same.
DESTRUCTIVE_READS = frozenset(
    {
        # The raw configuration, which holds the camera and service credentials.
        "frigate_get_config_raw",
        "frigate_get_config_raw_paths",
        # The session and login flow.
        "frigate_get_auth_first_time_login",
        "frigate_get_logout",
        # Time-window media, and the media maintenance job read.
        "frigate_get_camera_name_start_start_ts_end_end_ts_clip_mp4",
        "frigate_get_camera_name_start_start_ts_end_end_ts_preview_gif",
        "frigate_get_camera_name_start_start_ts_end_end_ts_preview_mp4",
        "frigate_get_media_sync_current",
        "frigate_get_preview_camera_name_start_start_ts_end_end_ts",
        "frigate_get_preview_camera_name_start_start_ts_end_end_ts_frames",
        "frigate_get_vod_camera_name_start_start_ts_end_end_ts",
        "frigate_get_vod_clip_camera_name_start_start_ts_end_end_ts",
    }
)

_REVIEW_MODES = ("all", "motion", "active_objects")


class _Closed(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ObjectRetention(_Closed):
    """Snapshot retention days of one object label."""

    object: str
    days: float


class RetentionSettings(_Closed):
    """How long recordings and snapshots are kept, in days."""

    continuous_days: float | None
    motion_days: float | None
    alerts_days: float | None
    alerts_mode: str | None
    detections_days: float | None
    detections_mode: str | None
    snapshot_days: float | None
    snapshot_object_days: list[ObjectRetention]


class CameraSummary(_Closed):
    """One configured camera."""

    name: str
    enabled: bool | None
    detect_enabled: bool | None
    record_enabled: bool | None
    snapshots_enabled: bool | None
    audio_enabled: bool | None
    zones: list[str]
    tracked_objects: list[str]
    retention: RetentionSettings


class ConfigSummary(_Closed):
    """The configuration facts served by ``frigate_get_config``."""

    version: str | None
    cameras: list[CameraSummary]
    retention: RetentionSettings


class ConfigSection(_Closed):
    """One top-level section of the configuration schema."""

    name: str
    title: str | None
    description: str | None
    type: str | None


class ConfigSchemaSummary(_Closed):
    """The outline served by ``frigate_get_config_schema_json``."""

    title: str | None
    type: str | None
    required: list[str]
    sections: list[ConfigSection]


def _map(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _flag(value: Any) -> bool | None:
    return value if isinstance(value, bool) else None


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, int | float):
        return None
    return float(value)


def _text(value: Any) -> str | None:
    return value if isinstance(value, str) else None


def _texts(value: Any) -> list[str]:
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, str)]


def _mode(value: Any) -> str | None:
    return value if value in _REVIEW_MODES else None


def _retention(source: dict[str, Any]) -> RetentionSettings:
    """The retention of the whole configuration or of one camera."""
    record = _map(source.get("record"))
    alerts = _map(_map(record.get("alerts")).get("retain"))
    detections = _map(_map(record.get("detections")).get("retain"))
    snapshots = _map(_map(source.get("snapshots")).get("retain"))
    per_object = [
        ObjectRetention(object=str(label), days=days)
        for label, value in _map(snapshots.get("objects")).items()
        if (days := _number(value)) is not None
    ]
    return RetentionSettings(
        continuous_days=_number(_map(record.get("continuous")).get("days")),
        motion_days=_number(_map(record.get("motion")).get("days")),
        alerts_days=_number(alerts.get("days")),
        alerts_mode=_mode(alerts.get("mode")),
        detections_days=_number(detections.get("days")),
        detections_mode=_mode(detections.get("mode")),
        snapshot_days=_number(snapshots.get("default")),
        snapshot_object_days=per_object,
    )


def _camera(name: str, value: Any) -> CameraSummary:
    camera = _map(value)
    enabled = {
        section: _flag(_map(camera.get(section)).get("enabled"))
        for section in ("detect", "record", "snapshots", "audio")
    }
    return CameraSummary(
        name=name,
        enabled=_flag(camera.get("enabled")),
        detect_enabled=enabled["detect"],
        record_enabled=enabled["record"],
        snapshots_enabled=enabled["snapshots"],
        audio_enabled=enabled["audio"],
        zones=[str(zone) for zone in _map(camera.get("zones"))],
        tracked_objects=_texts(_map(camera.get("objects")).get("track")),
        retention=_retention(camera),
    )


def project_config(reply: dict[str, Any]) -> ConfigSummary:
    """Pick the allowlisted facts out of the ``/config`` reply."""
    return ConfigSummary(
        version=_text(reply.get("version")),
        cameras=[
            _camera(str(name), value)
            for name, value in _map(reply.get("cameras")).items()
        ],
        retention=_retention(reply),
    )


def project_config_schema(reply: dict[str, Any]) -> ConfigSchemaSummary:
    """Pick the section outline out of the configuration schema reply."""
    sections = []
    for name, value in _map(reply.get("properties")).items():
        section = _map(value)
        sections.append(
            ConfigSection(
                name=str(name),
                title=_text(section.get("title")),
                description=_text(section.get("description")),
                type=_text(section.get("type")),
            )
        )
    return ConfigSchemaSummary(
        title=_text(reply.get("title")),
        type=_text(reply.get("type")),
        required=_texts(reply.get("required")),
        sections=sections,
    )


@dataclass(frozen=True)
class Projection:
    """A closed model and the function that fills it from the backend reply."""

    model: type[BaseModel]
    project: Callable[[dict[str, Any]], BaseModel]

    def output_schema(self, refusal: dict[str, Any]) -> dict[str, Any]:
        """The served schema: the closed model beside the closed refusal.

        The top level names every field of both, so it stays closed once the
        server inlines the references.
        """
        schema = self.model.model_json_schema()
        definitions = schema.pop("$defs", {})
        definitions[self.model.__name__] = schema
        return {
            "type": "object",
            "properties": {**schema["properties"], **refusal["properties"]},
            "additionalProperties": False,
            "anyOf": [
                {"$ref": f"#/$defs/{self.model.__name__}"},
                {**refusal, "additionalProperties": False},
            ],
            "$defs": definitions,
        }

    def apply(self, result: ToolResult) -> ToolResult:
        """Replace the whole result with the projection; never pass it through."""
        reply = result.structured_content
        wrapped = bool((result.meta or {}).get("fastmcp", {}).get("wrap_result"))
        if not isinstance(reply, dict) or wrapped:
            # The reply itself stays out of the error: it may hold credentials.
            raise ToolError(f"{UNEXPECTED_REPLY}: the reply is not a JSON object")
        return ToolResult(structured_content=self.project(reply).model_dump())


#: The configuration reads that stay read-only, each with its closed model.
PROJECTIONS = {
    "frigate_get_config": Projection(ConfigSummary, project_config),
    "frigate_get_config_schema_json": Projection(
        ConfigSchemaSummary, project_config_schema
    ),
}


class DeclaredTool(Tool):
    """A catalog tool served through its own function, which carries the effect."""

    fn: SkipJsonSchema[Callable[[dict[str, Any]], Awaitable[ToolResult]]]

    async def run(self, arguments: dict[str, Any]) -> ToolResult:
        return await self.fn(arguments)


def declare_effect(
    tool: Tool,
    *,
    method: str,
    refusal: dict[str, Any],
    confirm: tuple[str, dict[str, Any]],
) -> DeclaredTool:
    """The tool as it is served: declared, annotated and, for a model, closed.

    Args:
        tool: The provider's tool, already under its served name.
        method: The HTTP verb of its operation.
        refusal: The schema of the typed governance refusal.
        confirm: The name and schema of the confirmation argument.
    """
    projection = PROJECTIONS.get(tool.name)

    async def serve(arguments: dict[str, Any]) -> ToolResult:
        result = await tool.run(arguments)
        return result if projection is None else projection.apply(result)

    verb = method.upper()
    if verb != "GET" or tool.name in DESTRUCTIVE_READS:
        serve = destructive_operation(serve)
    destructive = is_declared_destructive(serve)

    parameters = tool.parameters
    if destructive:
        name, schema = confirm
        properties = {**parameters.get("properties", {}), name: schema}
        parameters = {**parameters, "properties": properties}

    return DeclaredTool(
        fn=serve,
        name=tool.name,
        title=tool.title,
        description=tool.description,
        parameters=parameters,
        output_schema=projection.output_schema(refusal)
        if projection
        else tool.output_schema,
        tags=tool.tags,
        meta=tool.meta,
        task_config=tool.task_config,
        annotations=ToolAnnotations(
            readOnlyHint=not destructive,
            destructiveHint=destructive,
            idempotentHint=verb in ("GET", "PUT", "DELETE"),
            openWorldHint=True,
        ),
    )
