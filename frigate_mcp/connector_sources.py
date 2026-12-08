"""Data sources of this connector, declared by tool name.

Served live as ``connector://resources``. The declaration names the served
read tools of the pinned catalog and how their records read; edit the
declarations, not the tools.
"""

from __future__ import annotations

from typing import Any

from scion_sdk.ingest.live_declaration import source_meta

CONNECTOR: str = "frigate-mcp"

SOURCES: tuple[Any, ...] = (
    source_meta(
        tool="frigate_get_events",
        source_id="events",
        record_type="Event",
        id_field="id",
        records_path="result",
        pagination="offset",
        offset_param="offset",
        page_size_param="limit",
        page_size=100,
        cursor_field="start_time",
        title_field="label",
        ontology_class="FrigateEvent",
        fields={
            "id": "xsd:string",
            "camera": "xsd:string",
            "label": "xsd:string",
            "sub_label": "xsd:string",
            "start_time": "xsd:double",
            "end_time": "xsd:double",
            "has_clip": "xsd:boolean",
            "has_snapshot": "xsd:boolean",
            "false_positive": "xsd:boolean",
            "retain_indefinitely": "xsd:boolean",
        },
        description=(
            "Frigate detection events with their clips, thumbnails and "
            "snapshot flags, paged by offset and limit."
        ),
    ),
)

SCHEMA_MAPPINGS: dict[str, Any] = {}

RESOURCES: tuple[dict[str, str], ...] = (
    {"name": "FrigateEvent", "label": "Frigate detection event"},
)
