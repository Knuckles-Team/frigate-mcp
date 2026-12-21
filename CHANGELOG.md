# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- Every tool declares its effect (`CONN-FRIGATE-MCP-R012`). All writes, the raw
  configuration reads, logout, first-time login, the media sync job read and
  the time-window clip, preview and VOD reads are served destructive and take
  `confirm`; a gateway asks a person to approve them.
- `frigate_get_config` and `frigate_get_config_schema_json` serve closed
  summaries without credentials instead of the whole reply. Read the raw
  configuration before editing it.

### Fixed
- Event, review and review-summary reads serve the replies the backend really
  sends; the published document promised fields the backend leaves out. The
  event summary returns counted rows without the per-event data blob, so it no
  longer exceeds the transport limit.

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
