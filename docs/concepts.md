# Concept Registry — frigate-mcp

> **Prefix**: `CONCEPT:FRIGATE-*`
> **Version**: 0.1.0

---

## Project-Specific Concepts

| Concept ID | Name | Description |
|------------|------|-------------|
| `CONCEPT:FRIGATE-001` | Typed catalog tools | One MCP tool per published Frigate API operation, generated from the byte-pinned OpenAPI catalog; the served surface is test-pinned to the catalog. |
| `CONCEPT:FRIGATE-002` | Server-side credential reference | The NVR token resolves from an `env://`/`openbao://` reference at call time and travels only as the `frigate_token` cookie; no tool schema accepts a credential. |
| `CONCEPT:FRIGATE-003` | Write classes and confirmation | Every non-GET operation is classified (write, training, export, account, camera-control, config); calls are refused unless the operator switch is on and the caller confirms explicitly; every decision is audited. |
| `CONCEPT:FRIGATE-004` | Bounded governed transport | TLS-profile client with origin containment, refused redirects, one attempt per call, finite timeout and a 16 MiB response bound. |
| `CONCEPT:FRIGATE-005` | Deterministic media envelope | Binary media answers (snapshots, clips, playback) are served as a JSON envelope with media type, size, sha256 and base64 content; non-binary bodies pass through untouched. |
| `CONCEPT:FRIGATE-006` | Typed refusals | Unconfigured, invalid-settings and writes-disabled states answer with structured refusal results (never exceptions), so agents can branch on the reason. |
| `CONCEPT:FRIGATE-007` | Ontology rollup | Frigate cameras, events, detections and recordings roll up onto the ecosystem core ontology classes (Device, Event, Observation, Recording). |
