# frigate-mcp — Concept Overview

> **Category**: Integration | **Ecosystem Role**: MCP Server
> Built on [`scion-sdk`](https://github.com/Knuckles-Team/scion-sdk).

## Description

`frigate-mcp` is a client of a Frigate NVR instance: it serves the NVR's
published HTTP API as governed MCP tools for agents and operators.

## Architecture

This project follows the catalog-generated connector pattern:

- **Pinned catalog** — the Frigate OpenAPI document is committed
  byte-for-byte (`frigate_mcp/api_spec/`); the served tool surface is generated
  from it, one tool per published operation, and a test suite pins served
  surface to catalog.
- **Governed backend** — every backend call passes governance middleware:
  write classes, the operator write switch, explicit confirmation, typed
  refusals and an audit log.
- **Governed client** — the SDK-owned HTTP client carries credential
  references, TLS profile, origin containment, redirect refusal, a single
  attempt per call and a response bound.
- **Typed media** — binary media endpoints answer with a deterministic JSON
  envelope (media type, size, sha256, base64 content).

## Concept Registry

This project's concepts are registered in
[`docs/concepts.md`](concepts.md) under the `CONCEPT:FRIGATE-*` prefix.
