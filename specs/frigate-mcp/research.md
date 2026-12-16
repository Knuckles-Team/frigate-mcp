# CONN-FRIGATE-MCP — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `frigate_mcp/mcp_server.py:13` (`build_server`) builds the declared connector.
- Caller: `frigate_mcp/mcp/__init__.py:42` (`register_backend_tools`) builds the gate and registers the catalog.
- Gate: `frigate_mcp/mcp/__init__.py:24` turns unusable settings (a configuration, value, OS, runtime or lookup error) into a refusing gate instead of raising.
- Provider: `frigate_mcp/backend.py:220` (`build_provider`) builds one tool per catalog operation.
- Registration: `frigate_mcp/backend.py:249` (`register_backend`) attaches the provider and the governance middleware.
- Governance: `frigate_mcp/backend.py:166` (`BackendGovernance`) decides every call at `frigate_mcp/backend.py:174` and every write at `frigate_mcp/backend.py:196`.
- Upload guard: `frigate_mcp/backend.py:141` (`_decode_files`) refuses a file part that is not base64.
- Data store: none. The connector holds no store (`CONN-FRIGATE-MCP-R003` reads the NVR through the governed client).
- Catalog source: `frigate_mcp/backend_spec.py:178` (`pinned_source`) and `frigate_mcp/backend_spec.py:186` (`served_document`) check the pinned digest at load.
- Write classes: `frigate_mcp/backend_spec.py:79` (`write_class`) and `frigate_mcp/backend_catalog.py:60` (`operation_classes`).
- Tool names: `frigate_mcp/backend_catalog.py:106` (`tool_names`) maps each operation to its served name.
- Settings: `frigate_mcp/auth.py:69` (`FrigateSettings`) reads the origin, the token reference and both switches.
- Origin check: `frigate_mcp/auth.py:88` (`_check_origin`) refuses a bad or plaintext credentialed origin.
- Client: `frigate_mcp/auth.py:115` (`build_client`) builds the governed client with the cookie auth at `frigate_mcp/auth.py:54`.
- Bounds: `frigate_mcp/bounds.py:9` sets the response bound and `frigate_mcp/auth.py:43` the timeout.
- Media: `frigate_mcp/media.py:63` (`media_envelope`) and `frigate_mcp/media.py:74` (`wrap_media_responses`).
- Refusal codes: `frigate_mcp/error_authority.py:14` and `frigate_mcp/error_authority.py:20`; `frigate_mcp/backend.py:71` and `frigate_mcp/backend.py:72`.
- Contract: `frigate_mcp/connector_contracts.py:21` (`CONTRACTS`), `:4606` (`LOCATIONS`) and `:4633` (`ROLES`).
- Source declaration: `frigate_mcp/connector_sources.py:16` holds the events source.
- Ontology: `frigate_mcp/ontology/frigate.ttl:17` declares `FrigateEvent`.
- SDK confirmation: `scion_sdk/mcp/confirmation.py:141` (`confirmation_refusal`) builds the unconfirmed payload.
- Tests: `tests/test_catalog_parity.py:162`, `tests/test_auth.py:76`, `tests/test_bounds.py:35`, `tests/test_events.py:58`, `tests/test_media.py:145`, `tests/test_pagination.py:24`, `tests/test_governance.py:73` and `tests/test_server.py:50` bind rows R001 to R008; `tests/test_scion_0_17.py` binds R009 and `tests/test_served_declaration.py` binds R011.
- Existing rows: `CONN-FRIGATE-MCP-R001` to `CONN-FRIGATE-MCP-R011` (with `R008.1`) in [requirements.md](requirements.md).

## Upstream camera-listing research (wave 3, 2026-12-14)

The fleet asked for a camera listing read (list-shaped) carrying the camera
host or hardware address, so the camera records can join the ecosystem's
device/host link. The upstream published API was searched for such a read:

- The pinned catalog IS the upstream v0.18.4 OpenAPI, byte-for-byte:
  <https://raw.githubusercontent.com/blakeblackshear/frigate/v0.18.4/docs/static/frigate-api.yaml>
  (sha256 `7c2761a9b94766d25192aea7a668e7d182943773ec23b31fa64d39cf757f535f`,
  the recorded provenance digest). It holds 179 operations and no
  camera-listing GET: `/cameras/{camera_name}` is DELETE-only.
- The current upstream dev branch holds 183 paths and still no
  camera-listing GET: <https://raw.githubusercontent.com/blakeblackshear/frigate/dev/docs/static/frigate-api.yaml>
- The upstream docs site lists 256 API pages
  (<https://docs.frigate.video/sitemap.xml>); every camera-related page is a
  per-camera operation (ptz, set, delete, streams, snapshots, recordings,
  preview, vod) or a config read. No camera listing page exists.
- Where the camera host lives upstream: inside `GET /config` at
  `cameras.<name>.ffmpeg.inputs[].path` (RTSP URLs, credentials masked) and in
  the admin-only `GET /config/raw_paths`; the handlers are in
  <https://github.com/blakeblackshear/frigate/blob/v0.18.4/frigate/api/app.py>.
  The config carries no camera hardware (MAC) address. All three reads are
  object-shaped and already served as catalog tools.
- The SDK's declared sources read list-shaped records only
  (`scion_sdk/ingest/_sync_records.py` refuses a mapping as "not a record
  list"); `records_path` navigates but never reshapes, and the 0.17.1
  list-entry selector picks within a record, not into one.

Finding: the upstream API documents no camera listing read at any version, so
the connector cannot add one without breaking the served-surface-equals-pin
rule (`CONN-FRIGATE-MCP-R001`), and a camera source cannot be declared over
the existing object-shaped reads. The camera device/host link stays unemitted
(decided D-2); the gap sits with the upstream API and the SDK's declared-source
record shape, not with this repository.

## Assumptions

- A-1: The operator provisions the session token. Status: resolved-by-fact `frigate_mcp/auth.py:75`. Decision: read only a reference, never a value.
- A-2: The pinned catalog is the one authority for the served surface. Status: resolved-by-fact `frigate_mcp/backend_spec.py:186`. Decision: refuse the build on a digest mismatch.
- A-3: The method and path decide the write class. Status: resolved-by-fact `frigate_mcp/backend_spec.py:79`. Decision: classify every non-GET operation as a write.
- A-4: An unconfirmed write refuses with the cancelled payload. Status: decided D-1. Decision: the contract names `CONFIRMATION_REQUIRED` as the documented code; the wire carries `cancelled` and the reason text.
- A-5: The SDK governs the HTTP transport. Status: resolved-by-fact `frigate_mcp/auth.py:132` (the client comes from the SDK `build_http_client`). Decision: reuse the SDK client and add no transport code.

## Gap sweep

- crud: `CONN-FRIGATE-MCP-R007`
- consumers: `CONN-FRIGATE-MCP-R004`
- config: `CONN-FRIGATE-MCP-R002`
- docs: n/a: README and the docs site describe the surface; no row owns prose
- observability: `CONN-FRIGATE-MCP-R007`
- security-privacy: `CONN-FRIGATE-MCP-R002`
- performance: `CONN-FRIGATE-MCP-R003`
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: `CONN-FRIGATE-MCP-R007`

## Contradictions

- same-repo: none found against the eight rows of this repository beyond C-1
- cross-repo-index: none found with `pipelines-hook spec-id-index`; no row of another repository is cited
- constitution: none found
- ecosystem-boundaries: none found; the connector owns the Frigate calls and mappings, and the SDK owns transport and confirmation
- C-1: The contract names `CONFIRMATION_REQUIRED` for a write, but the unconfirmed payload (`frigate_mcp/backend.py:212`) carries `cancelled`, the operation, the write class and, only when the client cannot elicit, a reason text with no code. The other refusals carry their code in `reason` (`frigate_mcp/backend.py:131`). Resolution: decided D-1.

## Decisions

- D-1: The contract code documents the refusal. The wire carries the cancelled payload that the SDK builds. Mapping the code onto that payload belongs to scion-sdk, so this spec adds no custom payload.
- D-2: The camera listing read stays out of the served surface. The upstream published document has no camera listing operation (verified against v0.18.4, the current dev branch and the docs site on 2026-12-14; see the research above), and the served surface must equal the pinned catalog (`CONN-FRIGATE-MCP-R001`). The connector adds no operation the published document does not have; the camera device/host link stays unemitted until the upstream API adds such a read or the SDK's declared sources gain a mapping-to-records reshape.

## Alternatives

- Hand-write tools for a chosen set of operations. Rejected: the pinned catalog already yields every operation with exact schemas.
- Serve only reads and omit writes. Rejected: operators need camera and config control behind the gate.
- Gate writes by operator switch alone. Rejected: a compromised caller could then write; explicit confirmation is also required.
- Fetch the catalog from the live instance at start. Rejected: the served surface would drift and the build would need a network.
- Retry failed reads in the connector. Rejected: the SDK client owns the attempt policy and one attempt keeps calls auditable.

## Review

Author: connector author agent
Reviewer: independent reviewer agent
- R-1: The unconfirmed-write refusal carries no `CONFIRMATION_REQUIRED` code on the wire. Closed by: decided D-1
- R-2: User Story 1 claimed the not-configured refusal is audited. Only the write decisions after the configuration gate log to the audit logger (`frigate_mcp/backend.py:200`, `:211` and `:216`), and the refusals at `frigate_mcp/backend.py:186` and `:188` do not. Closed by: `CONN-FRIGATE-MCP-R007`
- R-3: The redirect edge case said a redirect is refused before a credential travels; the client does not follow it and returns the 3xx response (`tests/test_bounds.py:66`). Closed by: `CONN-FRIGATE-MCP-R003`
- R-4: The plan said credentials resolve per request; the client and the token resolve once at build (`frigate_mcp/mcp/__init__.py:42`). Closed by: `CONN-FRIGATE-MCP-R002`
- R-5: The Grounding line said the gate never raises, but it catches five exception classes only; A-5 cited the provider where the SDK client is built. Closed by: `CONN-FRIGATE-MCP-R008`
- The hosting rule and the digest reference implementation are owned in pipelines (PIPE-PAGES-R071): CONN-FRIGATE-MCP-R012 and CONN-FRIGATE-MCP-R013 consume them by reference; this connector commits the scene sources, the digest record and the README embed.
