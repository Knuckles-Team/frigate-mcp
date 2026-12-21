"""Response shapes as the backend really sends them (CONN-FRIGATE-MCP-R014).

Frigate's handlers answer with ready-made JSON, so its web framework never
checks a reply against the response model the published document declares. The
document therefore promises more than the backend keeps: event lists omit
fields marked required, review times arrive as numbers where a date-time string
is declared, sums over an empty window are null, and the day map of the review
summary is sent at the top level instead of under ``root``.

Two deterministic repairs, neither tied to one tool:

* :func:`loosen_responses` keeps every declared response field and its type,
  but stops promising presence, admits null, admits a numeric time for a
  date-time, and reads a ``root`` map as the object's own extra keys;
* :func:`condense_event_summary` drops the ``data`` blob from the event summary
  rows and adds up the counts it had split. The backend groups by that blob
  (every tracked point of every object), so the raw reply grows with the
  footage and no parameter reduces it.
"""

from __future__ import annotations

import copy
import json
from typing import Any

__all__ = [
    "EVENT_SUMMARY_NOTE",
    "EVENT_SUMMARY_PATH",
    "condense_event_summary",
    "loosen_responses",
]

METHODS = ("get", "put", "post", "delete", "patch")

EVENT_SUMMARY_PATH = "/events/summary"
EVENT_SUMMARY_NOTE = (
    "Returns one row per camera, label, sub-label, day and zone set with its "
    "event count; the per-event data blob is left out."
)

#: The fields that identify one row of the condensed event summary.
SUMMARY_KEY = ("camera", "label", "sub_label", "day", "zones")


def _names(value: Any) -> set[str]:
    """The component schemas ``value`` refers to directly."""
    if isinstance(value, dict):
        found = {
            ref.rsplit("/", 1)[1] for ref in [value.get("$ref")] if isinstance(ref, str)
        }
        return found.union(*(_names(item) for item in value.values()))
    if isinstance(value, list):
        return set().union(*(_names(item) for item in value))
    return set()


def _reachable(value: Any, schemas: dict[str, Any]) -> set[str]:
    """Every component schema ``value`` reaches, through any depth."""
    found: set[str] = set()
    pending = _names(value)
    while pending:
        name = pending.pop()
        found.add(name)
        pending |= _names(schemas.get(name, {})) - found
    return found


def _loose_property(prop: Any) -> Any:
    """The declared type, or null, or a number where a date-time is declared."""
    if not isinstance(prop, dict) or not prop.keys() & {"type", "$ref", "anyOf"}:
        return prop
    options = [prop]
    if prop.get("format") == "date-time":
        options.append({"type": "number"})
    options.append({"type": "null"})
    return {"anyOf": options}


def _loose_schema(schema: dict[str, Any]) -> dict[str, Any]:
    if "properties" not in schema:
        return schema
    loose = {k: v for k, v in schema.items() if k != "required"}
    properties = dict(schema["properties"])
    root = properties.get("root")
    if isinstance(root, dict) and "additionalProperties" in root:
        del properties["root"]
        loose["additionalProperties"] = copy.deepcopy(root["additionalProperties"])
    loose["properties"] = {k: _loose_property(v) for k, v in properties.items()}
    return loose


def loosen_responses(document: dict[str, Any]) -> None:
    """Loosen, in place, the schemas only successful responses use."""
    schemas = document["components"]["schemas"]
    sent: list[Any] = []
    received: list[Any] = []
    for item in document["paths"].values():
        for method in METHODS:
            operation = item.get(method, {})
            sent += [operation.get("parameters"), operation.get("requestBody")]
            received += [
                response
                for code, response in operation.get("responses", {}).items()
                if str(code).startswith("2")
            ]
    for name in _reachable(received, schemas) - _reachable(sent, schemas):
        schemas[name] = _loose_schema(schemas[name])


def condense_event_summary(rows: Any) -> Any:
    """One row per :data:`SUMMARY_KEY` with the counts added up.

    Anything but a list of objects passes through, so an unexpected reply
    stays visible instead of being reshaped.
    """
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        return rows
    grouped: dict[str, dict[str, Any]] = {}
    for row in rows:
        kept = {name: row.get(name) for name in SUMMARY_KEY}
        entry = grouped.setdefault(
            json.dumps(kept, sort_keys=True), {**kept, "count": 0}
        )
        entry["count"] += row.get("count") or 0
    return list(grouped.values())
