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
`frigate_mcp/mcp/__init__.py` mounts the operation server under the `frigate`
namespace so served names are `frigate_<operation>`.

## Content and contracts

The server serves package prompts, skills, ontology, and
`connector_manifest.yml` through the SDK content registration. The manifest
declares the packaged resources; review its starter mappings before relying on
them for source certification.

## Verification

Mocked-transport tests cover every tool's schema, dispatch, and error paths
without a live service. Live endpoint checks are separate, recorded evidence;
mocked coverage never certifies a live endpoint.
