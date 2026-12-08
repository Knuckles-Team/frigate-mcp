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

The owner must retain failure evidence and use canonical lifecycle tooling to
regenerate `status.json`.
