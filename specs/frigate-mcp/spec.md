# CONN-FRIGATE-MCP — Frigate Mcp connector

## Outcome

The connector must expose reviewed external-system operations through one governed integration boundary.
The connector must preserve backend configuration, execution, source, and content contracts.

## Scope and owner

The `frigate-mcp` repository owns external-system operations and source mappings.
The shared connector SDK owns reusable transport, authentication, MCP, and ingest contracts.
The shared pipelines repository owns quality gates and delivery rendering.

Component: Connector integration
References: [Connector SDK](https://github.com/Knuckles-Team/agent-connector-sdk/blob/5babc4cc48ad73928468b243842f219f51e2cca1/README.md)
Code: ../../frigate_mcp/auth.py ../../frigate_mcp/api/api_client_base.py ../../tests/test_auth.py ../../tests/test_api_wrapper.py ../../frigate_mcp/mcp_server.py ../../frigate_mcp/mcp/mcp_system.py ../../frigate_mcp/kg_ingest.py ../../tests/test_frigate_mcp_validation.py ../../tests/test_kg_ingest.py ../../scripts/generate_tool_schemas.py

## Non-goals

This specification grants no service access, credential creation, deployment, or approval exception.
The connector must not implement a graph engine, independent policy authority, or duplicate SDK runtime.

## Why a new spec

The scaffold emits the repository's first capability specification.
No existing specification occurs in this newly generated source tree.
An existing repository must reconcile this capability with its current owner before adopting the generated files.

## Requirements

See [requirements.md](requirements.md), [plan.md](plan.md), and [test-spec.md](test-spec.md).
Existing test references identify verification targets. They do not establish delivery.
