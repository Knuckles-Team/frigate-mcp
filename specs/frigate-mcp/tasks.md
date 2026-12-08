# CONN-FRIGATE-MCP — Implementation tasks

Governing specification: [spec.md](spec.md).

Task lines are checked by the shared spec tooling; a line lands only with its
code and its bound test in the same reviewed history.

- [ ] `CONN-FRIGATE-MCP-R001` — Pin the published OpenAPI document with its provenance record; generate the served surface from it; prove inventory, schema, and dispatch parity. Bound: `tests/test_catalog_parity.py`.
- [ ] `CONN-FRIGATE-MCP-R002` — Resolve the Frigate token through SDK credential references into the session cookie; refuse plaintext credential traffic without the operator switch; keep credentials out of tool schemas. Bound: `tests/test_auth.py`.
- [ ] `CONN-FRIGATE-MCP-R003` — Build the governed client: operator origin and TLS profile, finite timeout, one attempt, refused redirects, bounded responses. Bound: `tests/test_bounds.py`.
- [ ] `CONN-FRIGATE-MCP-R004` — Serve the events query, event get, and event search contract with typed detection metadata. Bound: `tests/test_events.py`.
- [ ] `CONN-FRIGATE-MCP-R005` — Serve clip, snapshot, thumbnail, preview, latest-frame, and VOD reads with bounded binary handling. Bound: `tests/test_media.py`.
- [ ] `CONN-FRIGATE-MCP-R006` — Serve the limit/offset/time-window pagination contract and the recordings/timeline reads. Bound: `tests/test_pagination.py`.
- [ ] `CONN-FRIGATE-MCP-R007` — Classify every write, refuse without the operator switch or explicit confirmation, audit every decision. Bound: `tests/test_governance.py`.
- [ ] `CONN-FRIGATE-MCP-R008` — Build the declared server with registered content, serve the config reads, and keep the package import-clean without stale surfaces. Bound: `tests/test_server.py`, `tests/test_stale_imports.py`.
