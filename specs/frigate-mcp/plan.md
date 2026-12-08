# CONN-FRIGATE-MCP — Design and implementation plan

Governing specification: [spec.md](spec.md).

## Existing system and reuse

The connector reuses the SDK server factory, credential resolver, governed HTTP
client, TLS profile resolution, and destructive-confirmation helper. The
backend's operation surface is generated from its published OpenAPI document
with the SDK-governed MCP tooling; the connector owns the Frigate-specific
credential transport (the session cookie), the configuration boundary, the
write classification, and the package content.

Component: Connector integration
References: [Connector SDK](https://github.com/Knuckles-Team/scion-sdk)
Code: ../../frigate_mcp/auth.py ../../frigate_mcp/backend.py ../../frigate_mcp/backend_spec.py ../../frigate_mcp/backend_catalog.py ../../frigate_mcp/mcp_server.py ../../frigate_mcp/mcp/__init__.py

## Architecture

```mermaid
flowchart LR
    Caller[Authorized caller] --> Server[Declared connector server]
    Server --> Governance[Write governance middleware]
    Governance --> Provider[Spec-generated tool provider]
    Provider --> Client[Governed HTTP client]
    Client --> Frigate[Configured Frigate instance]
    Resolver[Credential references and TLS policy] --> Client
    Pinned[Pinned published OpenAPI document] --> Provider
    Content[Packaged skills prompts ontology manifest] --> Server
```

## Interfaces and live integration path

`frigate_mcp/mcp_server.py` exposes `build_server` and the console entry point
through the declared connector.
`frigate_mcp/__init__.py` declares the connector (instructions and the tool
module); the SDK owns serving, transport flags, health, and content.
`frigate_mcp/backend_spec.py` checks the pinned document sha256 and repairs it
in memory: server list removed, operations classified `read` or a write class,
incomplete parameter schemas typed.
`frigate_mcp/backend_catalog.py` derives the deterministic tool names and the
operation class map from the served document.
`frigate_mcp/backend.py` builds one typed tool per operation and the governance
middleware: typed refusals while unconfigured or unconfirmed, the operator
write switch, and the audit log.
`frigate_mcp/auth.py` resolves `FRIGATE_MCP_API_KEY` through the SDK credential
references only when a client is requested, places the resolved token as the
`frigate_token` cookie, and enforces the origin, TLS, timeout, attempt,
redirect, and response-size bounds.
`frigate_mcp/mcp/__init__.py` registers the catalog tools on the connector
server itself, so the served names are `frigate_<operation>` on the server's
own surface (the connector-surface standard counts tools there; a mounted
sub-server is invisible to that read).

## Content and contracts

The server serves the packaged prompts, skills and ontology through the SDK
content registration. `frigate_mcp/connector_sources.py` declares the
ingestible data sources by served tool name (the events source over
`frigate_get_events`); `frigate_mcp/connector_contracts.py` declares the
tool-use contracts, links, data locations and business roles over the whole
catalog.

## Verification

Mocked-transport tests cover every tool's schema, dispatch, and error paths
without a live service. Live endpoint checks are separate, recorded evidence;
mocked coverage never certifies a live endpoint.

## Amendments

- 2026-12-08: Registration architecture corrected during delivery. The plan
  first mounted a backend sub-server under the `frigate` namespace; the
  connector-surface standard counts the tools a built server registers on
  itself, and a mount is invisible to that read. `backend.py` now registers
  the catalog tools on the connector server under their served names, bound
  by `tests/test_catalog_parity.py::test_the_production_server_registers_the_catalog_on_its_own_surface`.
- 2026-12-08: The `connector_manifest.yml` reference above described scaffold
  intent, not the delivery. The packaged content is prompts, skills and the
  ontology; data sources are declared in `frigate_mcp/connector_sources.py`.
