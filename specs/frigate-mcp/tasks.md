# CONN-FRIGATE-MCP — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is delivery order: the surface first, the client next, the served behaviours, the assembly last. A line is checked once its code and its bound test are on the branch in the same reviewed history.

- [x] T001 [US1] CONN-FRIGATE-MCP-R001 Pin the published OpenAPI document with its provenance record, generate the served surface from it and prove inventory, schema and dispatch parity. Bound: `tests/test_catalog_parity.py`.
- [x] T002 [US1] CONN-FRIGATE-MCP-R002 Resolve the Frigate token through SDK credential references into the session cookie; refuse plaintext credential traffic without the operator switch; keep credentials out of tool schemas. Bound: `tests/test_auth.py`.
- [x] T003 [US1] CONN-FRIGATE-MCP-R003 Build the governed client: operator origin and TLS profile, finite timeout, one attempt, refused redirects, bounded responses. Bound: `tests/test_bounds.py`.
- [x] T004 [US1] CONN-FRIGATE-MCP-R004 Serve the events query, event get and event search contract with typed detection metadata. Bound: `tests/test_events.py`.
- [x] T005 [US1] CONN-FRIGATE-MCP-R005 Serve clip, snapshot, thumbnail, preview, latest-frame and VOD reads with bounded binary handling. Bound: `tests/test_media.py`.
- [x] T006 [US1] CONN-FRIGATE-MCP-R006 Serve the limit/offset/time-window pagination contract and the recordings/timeline reads. Bound: `tests/test_pagination.py`.
- [x] T007 [US1] CONN-FRIGATE-MCP-R007 Classify every write, refuse without the operator switch or explicit confirmation, and audit every decision. Bound: `tests/test_governance.py`.
- [x] T008 [US1] CONN-FRIGATE-MCP-R008 Build the declared server with registered content, serve the config reads and keep the package import-clean without stale surfaces. Bound: `tests/test_server.py`, `tests/test_stale_imports.py`.
- [x] T009 [US1] CONN-FRIGATE-MCP-R009 Serve the scion-sdk 0.17 line: move the pin, relock, and bind the test.
- [ ] T010 [US1] CONN-FRIGATE-MCP-R008.1 Roll every declared ontology class up to catalog-declared parents reaching the core namespace: `FrigateCamera` on `core#ConfigurationItem` and `infrastructure#Device`, no parent on the undeclared `core#Device`. Bound: `tests/test_ontology.py`.
- [ ] T011 [US1] CONN-FRIGATE-MCP-R010 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T012 [US1] CONN-FRIGATE-MCP-R011 Read the served `connector://resources` declaration back end to end and bind the round-trip test. Bound: `tests/test_served_declaration.py`.
- [ ] T013 [US1] CONN-FRIGATE-MCP-R012 Frigate NVR Administrator agent: keep the Frigate instance configured, retained, exported and accounted for.
- [ ] T014 [US1] CONN-FRIGATE-MCP-R013 Frigate MCP Operator agent.
- [ ] T015 [US1] CONN-FRIGATE-MCP-R014 Frigate Security Operator agent: triage Frigate detection events and retrieve the evidence behind them.
