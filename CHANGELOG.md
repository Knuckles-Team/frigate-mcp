# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.1] - 2026-12-17

### Fixed
- `FrigateCamera` rolls up to `core:ConfigurationItem` and `infra:Device`, classes the 3.3.5 engine catalog declares, so the pack onboards.
- Move to scion-sdk 0.17.1.

### Added
- Connector implementation against the scion-sdk 0.15.x connector contracts:
  the Frigate v0.18.4 OpenAPI catalog is pinned byte-for-byte
  (`frigate_mcp/api_spec/`) and every published operation is served as one
  typed tool (179 tools, namespace `frigate`).
- Server-side credential boundary: the NVR token resolves from an `env://` or
  `openbao://` reference and travels only as the `frigate_token` cookie;
  plaintext origins require an explicit operator switch.
- Write governance: per-operation write classes, an operator write switch,
  explicit caller confirmation (`confirm=true` or elicitation) and an audit
  log for every write decision; refusals are typed structured results.
- Governed transport: TLS-profile clients, origin containment, refused
  redirects, one attempt per call, finite timeout and a 16 MiB response bound.
- Deterministic binary-media envelope for snapshot, clip and playback
  endpoints whose published schema declares JSON.
- Packaged content: operations skill, operator/security/administrator prompts
  and an ontology rollup onto the ecosystem core classes.
- Test suite with a mocked transport: catalog parity, credentials, bounds,
  events and detection metadata, media, pagination, governance, served
  surface and stale-import rejection (spec rows `CONN-FRIGATE-MCP-R001`
  through `CONN-FRIGATE-MCP-R008`).

### Changed
- Replaced the scaffold's action-routed placeholder surface and generated
  manifest tooling with the catalog-generated backend; the retired
  `agent-connector-sdk`/`agent-utilities` import surfaces are rejected by a
  contract gate and by tests.
