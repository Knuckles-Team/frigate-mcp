# CONN-FRIGATE-MCP — Requirements

Governing specification: [spec.md](spec.md).

Each row identifies one connector behavior and its verification target.

| ID | Requirement | Acceptance |
|---|---|---|
| `CONN-FRIGATE-MCP-R001` | **Credential references.** The connector must resolve authorized credential references in `frigate_mcp/auth.py` when a client is requested. | `tests/test_auth.py::test_client_resolves_reference_and_cleans_up` must observe reference resolution and resource cleanup. |
| `CONN-FRIGATE-MCP-R002` | **Bounded API requests.** The connector must enforce origin, TLS, timeout, and response-size limits in `frigate_mcp/api/api_client_base.py`. | `tests/test_api_wrapper.py` must exercise rejected origins, redirects, deadlines, and oversized responses through the real client. |
| `CONN-FRIGATE-MCP-R003` | **MCP registration.** The connector must register its operation router through `frigate_mcp/mcp_server.py` and `frigate_mcp/mcp/mcp_system.py`. | `tests/test_frigate_mcp_validation.py::test_mcp_instance_registration` must construct the production server without executing external operations. |
| `CONN-FRIGATE-MCP-R004` | **Native content contracts.** The connector must publish packaged prompts, skills, ontology, and its manifest through `frigate_mcp/mcp_server.py`. | `scripts/generate_tool_schemas.py --check` must validate live tool contracts. Native content listing verification remains required before delivery. |
| `CONN-FRIGATE-MCP-R005` | **Typed source observations.** The connector must submit authorized source observations through the shared ingest service in `frigate_mcp/kg_ingest.py`. | `tests/test_kg_ingest.py::test_ingest_maps_record_and_uses_submit` must observe typed changes at the submission boundary. |
