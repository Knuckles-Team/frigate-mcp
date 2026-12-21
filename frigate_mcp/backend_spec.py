"""The served backend API description, built from the pinned published document.

CONN-FRIGATE-MCP-R001. The input is Frigate's own published OpenAPI document,
shipped byte for byte in ``api_spec/frigate.openapi.yaml`` and pinned by
sha256 in ``api_spec/frigate.source.json``. The server repairs it in memory
when it first builds the backend tools; nothing generated is committed.
Every change is a deterministic repair, never a new operation:

* a ``$ref`` to a schema the document omits becomes a typed open object
  (defensive: the pinned document references none it omits);
* a parameter without a schema becomes a string (defensive: the pinned
  document declares one for every parameter);
* a multipart upload whose file part is declared ``format: binary`` -- which
  JSON Schema cannot express -- gets a base64 text part the tool layer
  decodes back to bytes before the request is built;
* each operation is classified ``read`` or one write class for governance;
* the schemas successful responses use are loosened to what the backend really
  sends (:mod:`frigate_mcp.response_shapes`).

The published document's binary-media gap (media endpoints declared
``application/json``) is repaired at the client boundary
(:mod:`frigate_mcp.media`), not here. The document's response schemas carry no
``enum`` (verified over the pin), so no response-side widening is needed;
request-side enums are kept.
"""

from __future__ import annotations

import copy
import hashlib
import json
from importlib import resources
from typing import Any

import yaml

from .response_shapes import (
    EVENT_SUMMARY_NOTE,
    EVENT_SUMMARY_PATH,
    loosen_responses,
)

__all__ = [
    "CLASS_KEY",
    "normalize",
    "pinned_source",
    "served_document",
    "write_class",
]

#: The vendor extension that carries an operation's governance class.
CLASS_KEY = "x-frigate-class"

METHODS = ("get", "put", "post", "delete", "patch")

#: The base64 text part replacing a ``format: binary`` multipart file part.
FILE_PART = {
    "type": "string",
    "contentEncoding": "base64",
    "description": "The file content, base64-encoded; sent as a binary part.",
}

#: First path segments whose writes train or regenerate Frigate's models.
TRAINING_SEGMENTS = frozenset(
    {
        "audio",  # PUT /audio/transcribe
        "classification",
        "description",  # POST /description/generate
        "faces",
        "genai",
        "lpr",  # PUT /lpr/reprocess
        "reindex",
    }
)

#: First path segments whose writes produce export jobs or manage exports.
EXPORT_SEGMENTS = frozenset({"export", "exports"})

#: First path segments whose writes manage identities and the session.
ACCOUNT_SEGMENTS = frozenset({"users", "login"})

#: First path segments whose writes change the NVR's configuration.
CONFIG_SEGMENTS = frozenset({"config"})


def write_class(method: str, path: str) -> str:
    """``read`` for GET; else the governance class of the write."""
    if method == "get":
        return "read"
    parts = path.strip("/").split("/")
    segment = parts[0] if parts else ""
    if segment == "camera":
        # PUT /camera/{camera_name}/set/{feature}[/{sub_command}]
        return "camera-control"
    if segment in CONFIG_SEGMENTS:
        return "config"
    if segment in TRAINING_SEGMENTS:
        return "training"
    if segment in EXPORT_SEGMENTS:
        return "export"
    if segment in ACCOUNT_SEGMENTS:
        return "account"
    if segment == "review" and len(parts) > 1 and parts[1] == "summarize":
        return "training"
    return "write"


def references(value, found: set[str]) -> None:
    if isinstance(value, dict):
        ref = value.get("$ref")
        if isinstance(ref, str):
            found.add(ref.rsplit("/", 1)[1])
        for item in value.values():
            references(item, found)
    elif isinstance(value, list):
        for item in value:
            references(item, found)


def _typed_file_parts(schema: dict) -> dict:
    """Replace ``format: binary`` form parts with base64 text parts."""
    schema = copy.deepcopy(schema)
    for name, prop in schema.get("properties", {}).items():
        if isinstance(prop, dict) and prop.get("format") == "binary":
            schema["properties"][name] = dict(
                FILE_PART, description=prop.get("description", FILE_PART["description"])
            )
    return schema


def _repair_parameters(operation: dict) -> None:
    for parameter in operation.get("parameters", []):
        schema = parameter.get("schema")
        if not schema or set(schema) <= {"default", "description"}:
            parameter["schema"] = {"type": "string"}


def _repair_multipart(document: dict) -> None:
    """Type the binary file parts of every multipart upload as base64 text."""
    schemas = document["components"]["schemas"]
    for item in document["paths"].values():
        for method in METHODS:
            operation = item.get(method)
            if operation is None:
                continue
            content = operation.get("requestBody", {}).get("content", {})
            part = content.get("multipart/form-data")
            if part is None:
                continue
            schema = part.get("schema", {})
            ref = schema.get("$ref") if isinstance(schema, dict) else None
            if ref:
                name = ref.rsplit("/", 1)[1]
                target = schemas.get(name)
                if isinstance(target, dict):
                    schemas[name] = _typed_file_parts(target)
            elif isinstance(schema, dict):
                part["schema"] = _typed_file_parts(schema)


def normalize(document: dict) -> dict:
    """The deterministic repairs; every operation survives, none is added."""
    document = copy.deepcopy(document)
    document.pop("servers", None)
    components = document.setdefault("components", {})
    schemas = components.setdefault("schemas", {})
    found: set[str] = set()
    references(document, found)
    for name in sorted(found - set(schemas)):
        schemas[name] = {
            "type": "object",
            "additionalProperties": True,
            "description": f"{name}: not described by the published document.",
        }
    for path, item in document["paths"].items():
        for method in METHODS:
            operation = item.get(method)
            if operation is not None:
                _repair_parameters(operation)
                operation[CLASS_KEY] = write_class(method, path)
    _repair_multipart(document)
    loosen_responses(document)
    summary = document["paths"].get(EVENT_SUMMARY_PATH, {}).get("get")
    if summary is not None:
        text = summary.get("description", "")
        summary["description"] = f"{EVENT_SUMMARY_NOTE} {text}".strip()
    return document


def pinned_source() -> tuple[bytes, dict[str, Any]]:
    """The published document's bytes and its provenance record."""
    root = resources.files(__package__).joinpath("api_spec")
    data = root.joinpath("frigate.openapi.yaml").read_bytes()
    provenance = json.loads(root.joinpath("frigate.source.json").read_text())
    return data, provenance


def served_document() -> dict[str, Any]:
    """The repaired description the backend tools are built from.

    Raises:
        ValueError: the shipped document does not match its pinned sha256.
    """
    data, provenance = pinned_source()
    actual = hashlib.sha256(data).hexdigest()
    if actual != provenance["sha256"]:
        raise ValueError(
            f"pinned backend document sha256 {actual} != {provenance['sha256']}"
        )
    return normalize(yaml.safe_load(data))
