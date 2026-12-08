# Connector architecture

The `frigate-mcp` package owns the Frigate NVR integration: the pinned API
catalog, the generated tool surface and its governance. The
[scion-sdk](https://github.com/Knuckles-Team/scion-sdk) owns the reusable
runtime contracts: HTTP transport policy, credential references, TLS profiles,
server policy, registration, content publication and ingestion transport.

```mermaid
flowchart LR
    Caller[Authorized caller] --> Server[MCP server]
    Server --> Gate[Governance middleware: write classes, confirmations, refusals, audit]
    Gate --> Backend[Catalog tools: one tool per operation, registered on the server]
    Backend --> Client[Governed HTTP client]
    Client --> Vendor[Configured Frigate NVR]
    Resolver[Credential references and TLS policy] --> Client
    Content[Packaged skills, prompts and ontology] --> Server
```

## Source and verification map

| Boundary | Source | Verification target |
|---|---|---|
| Served surface and catalog parity | `frigate_mcp/backend_spec.py`, `frigate_mcp/backend_catalog.py`, `frigate_mcp/api_spec/frigate.openapi.yaml` | `tests/test_catalog_parity.py` |
| Credentials, origins and client build | `frigate_mcp/auth.py` | `tests/test_auth.py` |
| Transport bounds and attempts | `frigate_mcp/bounds.py` | `tests/test_bounds.py` |
| Events, queries and detection metadata | `frigate_mcp/backend.py` over the catalog | `tests/test_events.py` |
| Binary media envelope | `frigate_mcp/media.py` | `tests/test_media.py` |
| Pagination and recording reads | catalog query contract | `tests/test_pagination.py` |
| Write governance and audit | `frigate_mcp/backend.py` | `tests/test_governance.py` |
| Server build, config reads, import safety | `frigate_mcp/mcp_server.py`, `frigate_mcp/mcp/` | `tests/test_server.py`, `tests/test_stale_imports.py` |

Every test runs against `httpx.MockTransport`; the suite never needs a live
Frigate instance.

The [capability specification](https://github.com/Knuckles-Team/frigate-mcp/blob/main/specs/frigate-mcp/spec.md)
defines the planned behavior and acceptance targets.
The [delivery dashboard](https://knuckles-team.github.io/frigate-mcp/spec-delivery/)
shows source-backed records, code mappings, and declared relationships.
Its architecture download preserves the declared spec graph without inferring dependencies from shared code.

The generated source does not prove live service behavior, published artifacts, or deployed operation.
