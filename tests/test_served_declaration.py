"""The served declaration reads back end to end (CONN-FRIGATE-MCP-R011).

The connector serves its declared data sources as the ``connector://resources``
resource. This test builds the production server, reads the resource back,
parses the body as the SDK source declaration and asserts every declared
source survives the round trip with its declared fields, so a declaration that
changes shape on the wire is noticed here instead of shipped.
"""

from __future__ import annotations

import pytest
from fastmcp import Client
from scion_sdk.connector import build_server
from scion_sdk.manifest.sources import IngestSourceDeclaration

from .conftest import FIXTURE_TOKEN, ORIGIN, TOKEN_ENV

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R011")


async def test_the_served_declaration_reads_back_end_to_end(monkeypatch):
    monkeypatch.setenv(TOKEN_ENV, FIXTURE_TOKEN)
    monkeypatch.setenv("FRIGATE_MCP_BASE_URL", ORIGIN)
    _args, mcp = build_server("frigate_mcp", command_args=[])
    async with Client(mcp) as mc:
        body = (await mc.read_resource("connector://resources"))[0].text

    declaration = IngestSourceDeclaration.model_validate_json(body)
    assert declaration.connector == "frigate-mcp"

    (source,) = declaration.sources
    assert source.source_id == "events"
    assert source.tools == ("frigate_get_events",)
    assert source.record_type == "Event"
    assert source.id_field == "id"
    assert source.records_path == "result"
    assert source.pagination == "offset"
    assert source.offset_param == "offset"
    assert source.page_size_param == "limit"
    assert source.page_size == 100
    assert source.cursor_field == "start_time"
    assert source.title_field == "label"
    assert source.edges == ()

    mapping = declaration.mapping_for(source)
    assert mapping is not None
    assert mapping.ontology_class == "FrigateEvent"
    assert mapping.fields == {
        "camera": "xsd:string",
        "end_time": "xsd:double",
        "false_positive": "xsd:boolean",
        "has_clip": "xsd:boolean",
        "has_snapshot": "xsd:boolean",
        "id": "xsd:string",
        "label": "xsd:string",
        "retain_indefinitely": "xsd:boolean",
        "start_time": "xsd:double",
        "sub_label": "xsd:string",
    }

    assert [(resource.name, resource.label) for resource in declaration.resources] == [
        ("FrigateEvent", "Frigate detection event")
    ]
