# CONN-FRIGATE-MCP — Frigate NVR connector

## Outcome

The connector must expose the Frigate NVR HTTP API — cameras, events, clips,
snapshots, recordings, timelines, detection metadata, and configuration — as
one governed integration boundary: every operation of the backend's published
OpenAPI catalog served as exactly one typed MCP tool, with credentials resolved
server-side, writes guarded by an operator switch and explicit confirmation,
and bounded, auditable transport.

## Scope and owner

The `frigate-mcp` repository owns the Frigate calls, mappings, and MCP tools
(spec prefix `CONN-FRIGATE-MCP-`); it depends on the connector SDK only.
The shared connector SDK owns governed HTTP, TLS, credential references,
confirmation, and server construction. The shared pipelines repository owns
quality gates and delivery rendering.

Component: Connector integration
References: [Connector SDK](https://github.com/Knuckles-Team/scion-sdk)
Code: ../../frigate_mcp/auth.py ../../frigate_mcp/backend.py ../../frigate_mcp/backend_spec.py ../../frigate_mcp/backend_catalog.py ../../frigate_mcp/mcp_server.py ../../frigate_mcp/mcp/__init__.py ../../frigate_mcp/api_spec/frigate.openapi.yaml

## Non-goals

This specification grants no service access, credential creation, deployment,
or publication approval. The connector must not implement a graph engine, an
independent policy authority, or duplicate SDK runtime. It must not proxy a
live Frigate instance beyond the operator's configured origin, and it must not
silently perform writes.

## Source authority

The served surface is generated from the backend's own published OpenAPI
document, pinned byte-for-byte under `frigate_mcp/api_spec/` with its
provenance record (upstream, tag, commit, path, sha256). The document is
repaired in memory only where it is incomplete, and every repair is
deterministic and never adds or removes an operation. Changing the pinned
source is a reviewed act with a recorded provenance update, not a silent edit.

## Requirements

See [requirements.md](requirements.md), [plan.md](plan.md), and
[test-spec.md](test-spec.md).
Existing test references identify verification targets. They do not establish
delivery.
