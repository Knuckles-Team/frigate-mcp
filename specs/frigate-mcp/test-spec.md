# CONN-FRIGATE-MCP — Verification plan

Governing specification: [spec.md](spec.md).

These acceptance targets require connector-specific execution and review.
Test names describe source mappings, not successful runs or delivery receipts.
Mocked-transport coverage proves schema, dispatch, and error behavior without a
live service; live endpoint checks are recorded separately and never inferred
from mocked runs.

| Requirement | Verification target |
|---|---|
| `CONN-FRIGATE-MCP-R001` | `tests/test_catalog_parity.py` must prove the served document equals the pinned source catalog and every operation dispatches exactly one expected request. |
| `CONN-FRIGATE-MCP-R002` | `tests/test_auth.py` must observe reference resolution, cookie placement, plaintext refusal, and credential-free tool schemas. |
| `CONN-FRIGATE-MCP-R003` | `tests/test_bounds.py` must exercise rejected origins, refused redirects, oversized responses, and malformed output through the real client. |
| `CONN-FRIGATE-MCP-R004` | `tests/test_events.py` must dispatch the event query, get, and search operations against recorded fixtures with typed fields. |
| `CONN-FRIGATE-MCP-R005` | `tests/test_media.py` must dispatch the media operations against recorded fixtures with bounded binary handling. |
| `CONN-FRIGATE-MCP-R006` | `tests/test_pagination.py` must dispatch pagination and recording/timeline operations and assert pass-through and bounds. |
| `CONN-FRIGATE-MCP-R007` | `tests/test_governance.py` must observe typed refusals, the audited send after confirmation, and the confirmation parameter on write schemas. |
| `CONN-FRIGATE-MCP-R008` | `tests/test_server.py` must construct the server, list tools and content without network, and dispatch config reads; `tests/test_stale_imports.py` must reject stale import surfaces. |
| `CONN-FRIGATE-MCP-R008.1` | `tests/test_ontology.py` must parse the packaged TTL and prove every declared class rolls up to a catalog-declared IRI reaching the core namespace, with `FrigateCamera` on `core#ConfigurationItem` and `infrastructure#Device` and no parent on the undeclared `core#Device`. |

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-FRIGATE-MCP-R001` | CONN-FRIGATE-MCP-R001 (a stale pinned digest refuses the build) | n/a: the pinned document ships inside the package | n/a: the catalog is static read-only data | n/a: the build registers every tool or fails | n/a: building is deterministic | n/a: the build makes no network call | CONN-FRIGATE-MCP-R007 (every operation carries its write class) | CONN-FRIGATE-MCP-R001 (a catalog change is a reviewed re-pin that the provenance test checks) |
| `CONN-FRIGATE-MCP-R002` | CONN-FRIGATE-MCP-R002 (a literal reference is refused by the grammar) | CONN-FRIGATE-MCP-R002 (a missing reference is unavailable) | n/a: the connector keeps no token state between calls | n/a: a reference resolves whole or refuses | n/a: resolving a reference is a pure read | CONN-FRIGATE-MCP-R003 (the client timeout is finite) | CONN-FRIGATE-MCP-R002 (no tool schema accepts the credential) | n/a: the connector stores no credential |
| `CONN-FRIGATE-MCP-R003` | CONN-FRIGATE-MCP-R003 (rejected origins refuse) | CONN-FRIGATE-MCP-R003 (an unconfigured client never leaves the placeholder origin) | n/a: each call makes one attempt and shares no state | CONN-FRIGATE-MCP-R003 (malformed upstream output surfaces as an error) | CONN-FRIGATE-MCP-R003 (exactly one attempt per call) | CONN-FRIGATE-MCP-R003 (the timeout is finite and oversize responses are refused) | CONN-FRIGATE-MCP-R003 (requests stay inside the configured origin) | n/a: the bounds are constants in code |
| `CONN-FRIGATE-MCP-R004` | CONN-FRIGATE-MCP-R001 (input schemas derive from the operations) | CONN-FRIGATE-MCP-R007 (an unconfigured call refuses with a typed code) | n/a: events reads are idempotent reads holding no state | CONN-FRIGATE-MCP-R004 (the output schema declares the response fields) | CONN-FRIGATE-MCP-R003 (one attempt; the read is repeatable) | CONN-FRIGATE-MCP-R003 (the response bound applies) | CONN-FRIGATE-MCP-R002 (the token travels only as the cookie) | CONN-FRIGATE-MCP-R001 (a catalog change is a reviewed re-pin) |
| `CONN-FRIGATE-MCP-R005` | CONN-FRIGATE-MCP-R001 (input schemas derive from the operations) | CONN-FRIGATE-MCP-R003 (an unconfigured client sends nothing) | n/a: media reads are idempotent reads holding no state | CONN-FRIGATE-MCP-R005 (a non-binary body and an error status pass through) | CONN-FRIGATE-MCP-R003 (one attempt; the read is repeatable) | CONN-FRIGATE-MCP-R005 (media is still bounded) | CONN-FRIGATE-MCP-R002 (the token travels only as the cookie) | CONN-FRIGATE-MCP-R001 (a catalog change is a reviewed re-pin) |
| `CONN-FRIGATE-MCP-R006` | CONN-FRIGATE-MCP-R001 (input schemas derive from the operations) | CONN-FRIGATE-MCP-R003 (an unconfigured client sends nothing) | n/a: the connector keeps no paging state; the caller owns the offset | n/a: each page is an independent read | CONN-FRIGATE-MCP-R003 (one attempt; each page read is repeatable) | CONN-FRIGATE-MCP-R006 (the response bound caps unbounded fetches) | CONN-FRIGATE-MCP-R002 (the token travels only as the cookie) | CONN-FRIGATE-MCP-R001 (a catalog change is a reviewed re-pin) |
| `CONN-FRIGATE-MCP-R007` | CONN-FRIGATE-MCP-R007 (an unconfirmed write refuses; an upload that is not base64 refuses) | CONN-FRIGATE-MCP-R007 (an unconfigured server refuses reads and writes) | n/a: each call is decided alone from the switch and its confirmation | CONN-FRIGATE-MCP-R007 (the audit log records every write decision past the configuration gate) | CONN-FRIGATE-MCP-R003 (one attempt, no retry) | CONN-FRIGATE-MCP-R003 (the timeout is finite) | CONN-FRIGATE-MCP-R007 (the switch and the confirmation gate every write) | n/a: the write switch defaults off |
| `CONN-FRIGATE-MCP-R008` | CONN-FRIGATE-MCP-R008 (stale import surfaces are rejected) | CONN-FRIGATE-MCP-R008 (the server starts without configuration) | n/a: the build runs once at start | CONN-FRIGATE-MCP-R007 (unusable settings give a refusing gate with a typed code) | n/a: building is deterministic | n/a: the build makes no network call | CONN-FRIGATE-MCP-R007 (writes stay gated on the built server) | CONN-FRIGATE-MCP-R008 (no stale imports remain across the package) |

The owner must retain failure evidence and use canonical lifecycle tooling to
regenerate `status.json`.
| `CONN-FRIGATE-MCP-R009` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-FRIGATE-MCP-R009` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-FRIGATE-MCP-R010` | `CONN-FRIGATE-MCP-R010` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-FRIGATE-MCP-R010` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |

## Row test entries

- `CONN-FRIGATE-MCP-R009`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-FRIGATE-MCP-R010`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.

