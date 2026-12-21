# CONN-FRIGATE-MCP — Frigate NVR connector

## Outcome

The connector must expose the Frigate NVR HTTP API — cameras, events, clips,
snapshots, recordings, timelines, detection metadata, and configuration — as
one governed integration boundary: every operation of the backend's published
OpenAPI catalog served as exactly one typed MCP tool, with credentials resolved
server-side, writes guarded by an operator switch and explicit confirmation,
and bounded, auditable transport.

## Scope and owner

The `frigate-mcp` repository owns the Frigate calls, mappings, and MCP tools
(spec prefix `CONN-FRIGATE-MCP-`); it depends on the connector SDK only.
The shared connector SDK owns governed HTTP, TLS, credential references,
confirmation, and server construction. The shared pipelines repository owns
quality gates and delivery rendering.

Component: Connector integration
References: [Connector SDK](https://github.com/Knuckles-Team/scion-sdk)
Code: ../../frigate_mcp/auth.py ../../frigate_mcp/backend.py ../../frigate_mcp/backend_spec.py ../../frigate_mcp/backend_catalog.py ../../frigate_mcp/mcp_server.py ../../frigate_mcp/mcp/__init__.py ../../frigate_mcp/api_spec/frigate.openapi.yaml

## Non-goals

This specification grants no service access, credential creation, deployment,
or publication approval. The connector must not implement a graph engine, an
independent policy authority, or duplicate SDK runtime. It must not proxy a
live Frigate instance beyond the operator's configured origin, and it must not
silently perform writes.

## Source authority

The served surface is generated from the backend's own published OpenAPI
document, pinned byte-for-byte under `frigate_mcp/api_spec/` with its
provenance record (upstream, tag, commit, path, sha256). The document is
repaired in memory only where it is incomplete, and every repair is
deterministic and never adds or removes an operation. Changing the pinned
source is a reviewed act with a recorded provenance update, not a silent edit.

## Overlap check

No fleet connector reaches a network video recorder, so none can take this
surface:

- `home-assistant-agent` fetches a camera still through its automation hub. It
  has no recorder events, clips, recordings, detections or recorder
  configuration, and it holds the hub's credential, not the recorder's.
- `hdhomerun-mcp` and `owncast-agent` serve a television tuner and a broadcast
  server; neither records cameras.
- `jellyfin-mcp` and `immich-api` serve media and photo libraries, not live
  cameras or detections.

## User Scenarios & Testing

### User Story 1 - The catalog served as one governed surface (Priority: P1)

An operator serves every published Frigate operation as exactly one typed MCP tool on the connector's own surface, so autonomous callers reach cameras, events, clips, recordings and configuration through one governed boundary instead of hand-rolled HTTP.

**Acceptance Scenarios**:

1. **Given** the pinned OpenAPI document, **When** the server builds from the declared connector, **Then** exactly one tool per operation registers on the server's own surface under its catalog name.
2. **Given** no configured instance, **When** any tool is called, **Then** the call refuses with the typed not-configured code in the cancelled payload and sends no request.

### User Story 2 - Credentials and confirmed writes (Priority: P1)

An operator configures the instance origin and the session token through server-side credential references and keeps writes off until the operator switches them on, so a compromised caller cannot change the NVR configuration or move cameras.

**Acceptance Scenarios**:

1. **Given** the write switch off, **When** a non-GET tool runs, **Then** it refuses and records the refusal.
2. **Given** the switch on and the caller's explicit confirmation, **When** a write runs, **Then** the resolved token travels only as the session cookie and the send is audited.

### User Story 3 - Bounded event, media and timeline reads (Priority: P1)

An operator reads events, clips, snapshots, thumbnails, timelines and recordings through bounded, paginated reads, so a caller can page a large event history and retrieve media without unbounded responses.

**Acceptance Scenarios**:

1. **Given** a paged events query, **When** the tool runs with limit and offset, **Then** the request carries them unchanged and the array reply arrives as the result wrapper.
2. **Given** a snapshot or clip read, **When** the tool runs, **Then** the binary body arrives as a bounded envelope naming its media type, size, sha256 and base64 content.

### Edge Cases

- A stale pinned-document sha256 refuses the build before any tool registers.
- A malformed JSON reply surfaces as a client-side runtime error, never a silent empty result.
- A redirect is never followed: the client returns the redirect response to the caller and sends no second request, so no credential travels to another origin.
- An oversized media response is cut at the response bound.
- A write without explicit confirmation is refused even with the operator switch on.

## Requirements

See [requirements.md](requirements.md), [plan.md](plan.md), and
[test-spec.md](test-spec.md).
Existing test references identify verification targets. They do not establish
delivery.

## Success Criteria

- **SC-001**: The served surface equals the pinned catalog — 179 tools, one per operation, on the server's own surface, with input schemas derived from the operations. Rows: `CONN-FRIGATE-MCP-R001`.
- **SC-002**: The token resolves only from a server-side credential reference into the session cookie; it appears in no tool schema, tool argument or committed file. Rows: `CONN-FRIGATE-MCP-R002`.
- **SC-003**: Every non-GET operation refuses without the operator switch and the caller's explicit confirmation, and every write decision past the configuration gate (refused, unconfirmed, sent) lands in the audit log. Rows: `CONN-FRIGATE-MCP-R007`.
- **SC-004**: Every call carries a finite timeout, one attempt, no followed redirects and a bounded response. Rows: `CONN-FRIGATE-MCP-R003`.
- **SC-005**: Reads paginate per the backend contract, and binary media arrives as bounded envelopes. Rows: `CONN-FRIGATE-MCP-R005`, `CONN-FRIGATE-MCP-R006`.

## Assumptions

- The operator provisions the Frigate instance and its session token; the connector never creates credentials or grants access.
- The SDK provides the server factory, credential references, TLS profile resolution, the governed client and the content registration.
- The backend's published OpenAPI document is the catalog authority for the served version; a version change is a reviewed re-pin with a recorded provenance update.

## Cross-connector use cases

The connector's served record classes join with the classes other fleet connectors serve through the rollups and the shared link key below. Each competency question joins a class this connector serves with a declared core class or a fleet-wide key the fleet's queries read.

### CQ-1 Which served camera records do the fleet's device and configuration-item queries cover?

- Join keys: this connector serves FrigateCamera; the fleet's device and machine catalogs take the camera through the two parents it rolls up onto.
- OWL: :FrigateCamera rdfs:subClassOf core:ConfigurationItem, infrastructure:Device.
- SHACL: every served camera resolves to its declared catalog parents; no declared parent is a class no catalog version declares.
- UQL: SELECT ?x WHERE { ?x a frigate:FrigateCamera }

### CQ-2 Which served events are the fleet's temporal happenings on its cameras?

- Join keys: this connector serves FrigateEvent; each event names the served FrigateCamera it was detected on; the event rolls up onto core:Event.
- OWL: :FrigateEvent rdfs:subClassOf core:Event; :eventCamera rdfs:domain :FrigateEvent, rdfs:range :FrigateCamera.
- SHACL: every served event resolves to its declared core:Event parent and names exactly one served camera.
- UQL: SELECT ?e ?c WHERE { ?e a frigate:FrigateEvent ; frigate:eventCamera ?c }

### CQ-3 Which served recordings and detections do the fleet's recorded-media and observation queries cover?

- Join keys: this connector serves FrigateRecording and FrigateDetection; a recording names its camera and rolls up onto core:Recording, a detection rolls up onto core:Observation and names its event.
- OWL: :FrigateRecording rdfs:subClassOf core:Recording; :FrigateDetection rdfs:subClassOf core:Observation; :detectionOf rdfs:domain :FrigateDetection, rdfs:range :FrigateEvent.
- SHACL: every served recording resolves to core:Recording and every served detection to core:Observation.
- UQL: SELECT ?r ?d WHERE { ?r a frigate:FrigateRecording . ?d a frigate:FrigateDetection }

### CQ-4 Which camera records join the fleet's host and device identities?

- Join keys: this connector serves FrigateCamera and FrigateEvent as peers of the `workload-inventory-link` contract; the key is the camera device's host name (`host:{fqdn}`) or hardware address (`device:{mac}`), the key kinds the fleet's derived same-host property reads; fleet inventory, container and orchestration connectors emit the same key for their hosts and devices.
- OWL: the contract's peer edge hasLinkKey from the camera record to the shared key node `linkkey:workload-inventory-link:<key>`; the engine derives the core same-host property as a chain over hasLinkKey.
- SHACL: every emitted edge targets a node whose id matches `linkkey:workload-inventory-link:` plus the contract-normalized host or device key; a value that is no key for the contract emits no edge.
- UQL: SELECT ?a ?b WHERE { ?a frigate:hasLinkKey ?k . ?b frigate:hasLinkKey ?k . FILTER(?a != ?b) }

Status of CQ-4 (2026-12-14): the connector emits no link edge yet. The upstream published API documents no camera listing read for any version ([research.md](research.md)), so no list-shaped camera source can be declared over the served surface (decision D-2); the contract's key normalizer and the fleet's other peer sources are in place, and the connector side lands when an upstream camera listing read exists or the SDK's declared sources gain a mapping-to-records reshape.
