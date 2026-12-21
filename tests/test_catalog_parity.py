"""Catalog parity: the served surface is the published catalog (R001).

The served tool set, names, classes and dispatch must equal the pinned
published document exactly: every operation becomes one tool, no tool
becomes an operation that is not in the document, and each tool sends one
request to the operation's method and path.
"""

from __future__ import annotations

import base64
import hashlib
import re
from collections import Counter

import httpx
import pytest
import yaml
from fastmcp import Client

from frigate_mcp.backend import CLASS_KEY, NAMESPACE, REFUSAL_SCHEMA
from frigate_mcp.backend_catalog import (
    backend_document,
    operation_classes,
    operation_count,
    tool_names,
)
from frigate_mcp.backend_spec import (
    METHODS,
    pinned_source,
    served_document,
    write_class,
)
from frigate_mcp.effects import DESTRUCTIVE_READS, PROJECTIONS

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R001")

PINNED_OPERATIONS = 179
FIXTURE_BYTES = b"fixture-media-bytes"


def _raw_document() -> dict:
    data, _provenance = pinned_source()
    return yaml.safe_load(data)


def _operations_table(document: dict | None = None):
    """``(operationId, method, path, operation)`` in document order."""
    document = document if document is not None else backend_document()
    table = []
    for path, item in document["paths"].items():
        for method in METHODS:
            operation = item.get(method)
            if isinstance(operation, dict) and "operationId" in operation:
                table.append((operation["operationId"], method, path, operation))
    return table


def test_pinned_document_matches_its_provenance():
    data, provenance = pinned_source()
    assert hashlib.sha256(data).hexdigest() == provenance["sha256"]
    # A drifted pin must refuse to serve.
    served_document()


def test_raw_catalog_has_the_pinned_operation_count():
    raw = _raw_document()
    assert len(_operations_table(raw)) == PINNED_OPERATIONS
    assert operation_count() == PINNED_OPERATIONS


def test_served_document_keeps_every_operation_untouched_but_classified():
    raw = _raw_document()
    served = served_document()
    assert "servers" not in served
    assert set(served["paths"]) == set(raw["paths"])
    for path, item in raw["paths"].items():
        for method in METHODS:
            operation = item.get(method)
            if operation is None:
                continue
            repaired = served["paths"][path][method]
            assert repaired["operationId"] == operation["operationId"]
            # Parameters, bodies and responses pass through byte-for-byte;
            # the only addition is the governance class.
            assert repaired.get("parameters", []) == operation.get("parameters", [])
            assert repaired.get("requestBody") == operation.get("requestBody")
            assert repaired["responses"] == operation["responses"]
            assert repaired[CLASS_KEY] == write_class(method, path)


def test_write_classes_partition_the_catalog():
    classes = Counter(operation_classes().values())
    assert classes == Counter(
        {
            "read": 100,
            "write": 40,
            "training": 24,
            "export": 6,
            "account": 5,
            "camera-control": 2,
            "config": 2,
        }
    )
    assert sum(classes.values()) == PINNED_OPERATIONS


def test_multipart_file_parts_are_typed_base64():
    served = served_document()
    schemas = served["components"]["schemas"]
    typed = [
        name
        for name, schema in schemas.items()
        if name.startswith("Body_")
        and any(
            prop.get("contentEncoding") == "base64"
            for prop in schema.get("properties", {}).values()
        )
    ]
    assert sorted(typed) == [
        "Body_recognize_face_faces_recognize_post",
        "Body_register_face_faces__name__register_post",
    ]


def test_response_schemas_keep_every_declared_field():
    raw = _raw_document()
    served = served_document()
    raw_schemas = raw["components"]["schemas"]
    served_schemas = served["components"]["schemas"]
    assert set(served_schemas) == set(raw_schemas)
    for name, schema in raw_schemas.items():
        if name.startswith("Body_"):
            continue
        # Only response schemas may differ, and only by promising less (R014):
        # every declared field except the ``root`` map keeps its declaration.
        served_schema = served_schemas[name]
        if served_schema == schema:
            continue
        assert "required" not in served_schema, name
        fields = set(schema["properties"]) - {"root"}
        assert set(served_schema["properties"]) == fields, name
        for field in fields:
            declared = schema["properties"][field]
            served_field = served_schema["properties"][field]
            assert declared in (served_field, *served_field.get("anyOf", ())), field


def test_tool_names_are_unique_path_derivatives_within_the_limit():
    """The names re-derive independently from the raw pin, hash-shortened."""
    raw = _raw_document()
    expected: dict[str, str] = {}
    for path, item in raw["paths"].items():
        for method in METHODS:
            operation = item.get(method)
            if not isinstance(operation, dict) or "operationId" not in operation:
                continue
            slug = (
                re.sub(r"_+", "_", re.sub(r"[^0-9A-Za-z]+", "_", path.strip("/")))
                .strip("_")
                .lower()
            )
            name = f"{method}_{slug or 'root'}"
            if len(name) > 56:
                digest = hashlib.sha256(name.encode()).hexdigest()[:6]
                name = f"{name[:49].rstrip('_')}_{digest}"
            expected[operation["operationId"]] = name
    names = tool_names()
    assert names == expected
    assert len(set(names.values())) == PINNED_OPERATIONS
    assert max(len(name) for name in names.values()) <= 56


async def test_served_tools_match_the_catalog(backend):
    server, _recorder = backend(lambda request: httpx.Response(200, json={}))
    async with Client(server) as mc:
        tools = await mc.list_tools()
    served = {tool.name: tool for tool in tools}
    assert len(tools) == PINNED_OPERATIONS
    assert set(served) == {f"{NAMESPACE}_{name}" for name in tool_names().values()}

    classes = operation_classes()
    names = tool_names()
    for op_id, method, _path, operation in _operations_table():
        tool = served[f"{NAMESPACE}_{names[op_id]}"]
        klass = classes[op_id]
        # Governance tags and annotations (the served tool is the MCP
        # protocol shape: tags ride in meta, annotations are snake_case).
        assert {"backend", klass} <= set(tool.meta["fastmcp"]["tags"])
        destructive = klass != "read" or tool.name in DESTRUCTIVE_READS
        assert tool.annotations.read_only_hint is not destructive
        assert tool.annotations.destructive_hint is destructive
        assert tool.annotations.idempotent_hint is (method in ("get", "put", "delete"))
        assert tool.annotations.open_world_hint is True
        # The confirm parameter exists on destructive tools only.
        properties = tool.input_schema.get("properties", {})
        assert ("confirm" in properties) is destructive
        if destructive:
            assert properties["confirm"]["type"] == "boolean"
            assert properties["confirm"]["default"] is False
        # The output schema: typed responses are widened to admit the typed
        # refusal; responses the pin leaves schema-less keep the provider's
        # permissive None (a refusal then passes unvalidated).
        response_schema = _response_schema(operation)
        if tool.name in PROJECTIONS:
            # The configuration reads serve their closed model (R012).
            assert tool.output_schema["additionalProperties"] is False, op_id
        elif response_schema:
            assert tool.output_schema is not None, op_id
            assert tool.output_schema["type"] == "object"
            assert REFUSAL_SCHEMA in tool.output_schema["anyOf"], op_id
        else:
            assert tool.output_schema is None, op_id


def test_the_production_server_registers_the_catalog_on_its_own_surface(monkeypatch):
    """The served surface is the server's own.

    The connector-surface standard counts the tools a built server registers
    on itself; this reads the production build path (the declared connector,
    no fixtures) the same way and requires every catalog tool to be there,
    with its name and its input properties.
    """
    from scion_sdk.connector import build_server
    from scion_sdk.mcp.tool_surface import registered_tools

    from frigate_mcp import auth

    from .conftest import FIXTURE_TOKEN, ORIGIN, TOKEN_ENV

    monkeypatch.setattr(auth, "load_config", lambda: None)
    monkeypatch.setenv(TOKEN_ENV, FIXTURE_TOKEN)
    monkeypatch.setenv("FRIGATE_MCP_BASE_URL", ORIGIN)
    monkeypatch.setenv("FRIGATE_MCP_API_KEY", f"env://{TOKEN_ENV}")

    _identity, server = build_server(
        "frigate_mcp", command_args=["--transport", "stdio"]
    )
    try:
        registered = registered_tools(server)
        assert len(registered) == PINNED_OPERATIONS
        assert set(registered) == {
            f"{NAMESPACE}_{name}" for name in tool_names().values()
        }
        events = registered[f"{NAMESPACE}_get_events"]
        properties = (getattr(events, "parameters", None) or {}).get("properties", {})
        assert "camera" in properties and "limit" in properties
    finally:
        auth.close_client()


def _resolve(schema):
    """Follow ``$ref``s and collapse FastAPI's ``anyOf: [T, null]`` into ``T``."""
    schemas = backend_document()["components"]["schemas"]
    seen: set[str] = set()
    while isinstance(schema, dict):
        ref = schema.get("$ref")
        if isinstance(ref, str):
            name = ref.rsplit("/", 1)[1]
            if name in seen:
                return {}
            seen.add(name)
            schema = schemas.get(name, {})
            continue
        if "type" in schema or "anyOf" not in schema:
            break
        branches = [b for b in schema["anyOf"] if b.get("type") != "null"]
        if not branches:
            return {}
        schema = branches[0]
    return schema if isinstance(schema, dict) else {}


def _response_schema(operation: dict) -> dict:
    """The first 2xx response's declared schema ({} when the pin has none)."""
    for code in sorted(operation.get("responses", {})):
        if not code.startswith("2"):
            continue
        content = operation["responses"][code].get("content", {})
        for media in content.values():
            schema = media.get("schema")
            if isinstance(schema, dict) and schema:
                return schema
    return {}


def _fill_value(name: str, schema) -> object:
    schema = _resolve(schema or {})
    if "enum" in schema:
        return schema["enum"][0]
    kind = schema.get("type")
    if kind == "string":
        return name
    if kind == "integer":
        return 1
    if kind == "number":
        return 1.5
    if kind == "boolean":
        return True
    if kind == "array":
        return []
    if kind == "object":
        return _fill_object(schema)
    return "v"


def _fill_object(schema) -> dict:
    schema = _resolve(schema)
    properties = schema.get("properties", {})
    if not properties:
        return {}
    return {name: _fill_value(name, prop) for name, prop in properties.items()}


def _body_arguments(operation: dict) -> dict:
    content = operation.get("requestBody", {}).get("content", {})
    if "multipart/form-data" in content:
        schema = _resolve(content["multipart/form-data"]["schema"])
        arguments = {}
        for name, prop in schema.get("properties", {}).items():
            if prop.get("contentEncoding") == "base64":
                arguments[name] = base64.b64encode(FIXTURE_BYTES).decode("ascii")
            else:
                arguments[name] = _fill_value(name, prop)
        return arguments
    if "application/json" in content:
        schema = _resolve(content["application/json"]["schema"])
        properties = schema.get("properties", {})
        if properties:
            return {name: _fill_value(name, prop) for name, prop in properties.items()}
        # A property-less body arrives as one whole-value argument.
        return {"body": _fill_value("body", schema)}
    if "text/plain" in content:
        return {"body": "fixture text"}
    return {}


def _arguments_for(operation: dict) -> dict:
    arguments = {
        parameter["name"]: _fill_value(parameter["name"], parameter.get("schema"))
        for parameter in operation.get("parameters", [])
    }
    arguments.update(_body_arguments(operation))
    return arguments


def _filled_path(operation: dict, path: str) -> str:
    for parameter in operation.get("parameters", []):
        if parameter.get("in") != "path":
            continue
        value = _fill_value(parameter["name"], parameter.get("schema"))
        path = path.replace("{" + parameter["name"] + "}", str(value))
    return path


@pytest.mark.timeout(300)
async def test_every_operation_dispatches_exactly_one_request(backend):
    """Dispatch parity: 179 tools, 179 operations, one request each."""
    server, recorder = backend(
        lambda request: httpx.Response(200, json={}),
        allow_writes=True,
        validate_output=False,
    )
    names = tool_names()
    async with Client(server) as mc:
        tools = await mc.list_tools()
        assert len(tools) == PINNED_OPERATIONS
        for op_id, method, path, operation in _operations_table():
            recorder.clear()
            arguments = _arguments_for(operation)
            name = f"{NAMESPACE}_{names[op_id]}"
            if operation[CLASS_KEY] != "read" or name in DESTRUCTIVE_READS:
                arguments["confirm"] = True
            result = await mc.call_tool(f"{NAMESPACE}_{names[op_id]}", arguments)
            assert result.structured_content is not None, op_id
            assert recorder.request_count == 1, (op_id, recorder.request_count)
            request = recorder.requests[0]
            assert request.method == method.upper(), op_id
            expected = "/api" + _filled_path(operation, path)
            assert request.url.path == expected, (op_id, request.url.path, expected)
            # The confirm parameter never travels to the backend.
            assert b"confirm" not in request.content


async def test_input_schemas_carry_the_operations_parameters(backend):
    server, _recorder = backend(lambda request: httpx.Response(200, json={}))
    async with Client(server) as mc:
        tools = {tool.name: tool for tool in await mc.list_tools()}
    names = tool_names()
    for op_id, _method, _path, operation in _operations_table():
        tool = tools[f"{NAMESPACE}_{names[op_id]}"]
        expected = {parameter["name"] for parameter in operation.get("parameters", [])}
        content = operation.get("requestBody", {}).get("content", {})
        if "multipart/form-data" in content:
            expected |= set(
                _resolve(content["multipart/form-data"]["schema"]).get("properties", {})
            )
        elif "application/json" in content:
            properties = _resolve(content["application/json"]["schema"]).get(
                "properties", {}
            )
            expected |= set(properties) if properties else {"body"}
        elif "text/plain" in content:
            expected |= {"body"}
        if operation[CLASS_KEY] != "read" or tool.name in DESTRUCTIVE_READS:
            expected.add("confirm")
        properties = set(tool.input_schema.get("properties", {}))
        assert properties == expected, op_id
