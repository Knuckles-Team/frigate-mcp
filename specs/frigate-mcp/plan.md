# CONN-FRIGATE-MCP — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

The connector serves the Frigate NVR HTTP API as one governed MCP boundary. The chosen approach pins the backend's published OpenAPI document (Frigate v0.18.4) byte-for-byte, generates exactly one typed tool per published operation from the served document, registers those tools on the declared connector server under governance middleware, and resolves the session token server-side through an SDK credential reference. The live caller is an authorized MCP client reaching the fleet door; the existing owners are the SDK server factory, credential resolver, governed HTTP client and TLS profile; the reuse candidates found by searching first were the SDK's OpenAPI tooling, its confirmation helpers and the fleet's connector declaration pattern.

## Technical Context

- **Language/Version:** Python 3.12
- **Primary Dependencies:** scion-sdk (connector runtime, credential references, governed HTTP client, TLS profiles); the httpx transport underneath it; the pinned OpenAPI document of Frigate v0.18.4 under `frigate_mcp/api_spec/`
- **Storage:** N/A — the server keeps no state between requests; binary media arrives in-band as bounded JSON envelopes
- **Testing:** pytest with a mocked transport; the rows name mocked-transport proof, and live endpoint checks are recorded separately
- **Target Platform:** any platform the SDK server factory supports; stdio and HTTP transports
- **Project Type:** connector
- **Performance Goals:** N/A — a single-operator NVR integration; the bounds row caps response size and attempts instead
- **Constraints:** one attempt per call, no followed redirects, bounded responses; writes off by default; the token is never a tool argument
- **Scale/Scope:** 179 catalog operations; one configured instance per deployment

## Constitution Check

- Spec-driven delivery: every row precedes its code, and status is computed, never written — pass.
- Article XXIX (checks tell the truth): mocked coverage never certifies a live endpoint, and the delivery report states the probe honestly — pass.
- Article XXV (small units): each row is one behavior bound by one test module — pass.
- Article XVIII (landed means reachable): the served surface lands on the connector server itself, readable the way the fleet standard reads it — pass.
- Article XXXII (written text is self-evident): the spec, this plan and the commit text carry no hostnames, local paths or internal names — pass.

## Project Structure

```text
frigate_mcp/
  __init__.py                    existing — the connector declaration
  __main__.py                    existing — the console entry point
  mcp_server.py                  existing — build_server, the served entry point
  mcp/__init__.py                existing — catalog registration on the server
  api_spec/                      new — the pinned document + provenance record
  backend.py                     new — catalog tools + governance middleware
  backend_catalog.py             new — served names + operation classes
  backend_spec.py                 new — pin check + in-memory repair
  bounds.py                       new — transport bounds and attempts
  auth.py                         existing — credential resolution + cookie
  connector_contracts.py          new — tool-use contracts over the catalog
  connector_sources.py            new — the events data-source declaration
  error_authority.py              existing — typed refusals
  media.py                        new — binary media envelopes
  ontology/frigate.ttl            existing — the rollup classes
  prompts/                        existing — three served prompt documents
  skills/frigate-operations/       new — the packaged skill
specs/frigate-mcp/                 existing — this spec family
tests/                             existing — the bound suite (new modules)
```

## Phase 0: Research

No unknowns. Every Technical Context value was resolved before the first edit: the installed SDK version, the pinned document's provenance and sha256, and the registration surface the fleet standard reads were all verified against the packages and the standard itself.

## Phase 1: Design

- **Owner:** the `frigate-mcp` repository owns the Frigate calls, mappings and MCP tools (spec prefix `CONN-FRIGATE-MCP-`); the SDK owns serving, transport policy, credential references and server construction.
- **Cohesion:** one package, one responsibility per module — catalog generation (`backend_spec.py`, `backend_catalog.py`), registration and governance (`backend.py`, `mcp/__init__.py`), transport (`auth.py`, `bounds.py`, `media.py`), content (`connector_sources.py`, `connector_contracts.py`, prompts, skill, ontology).
- **Dependency direction:** the connector depends on the public scion-sdk surface only; nothing in the fleet depends on this package at runtime.
- **Interface depth:** None beyond the SDK's tool surface — the connector adds no new abstraction; it registers catalog tools through the SDK's existing registration path and governs them with one middleware.
- **Special cases:** binary media endpoints are wrapped into bounded JSON envelopes; the events array is served as a result wrapper; the config save carries a plain-text body; long served names come from the catalog, never from the provider's truncation.
- **State:** stateless — no server-side state between requests; the only configuration is the operator's environment, read once when the server builds; the credential reference resolves at that build, not per request (`frigate_mcp/auth.py:115`).
- **Environment:** Python 3.12; stdio and HTTP transports per the SDK factory; the configured origin, TLS profile and write switch come from the environment.

```mermaid
flowchart LR
    Caller[Authorized caller] --> Server[Declared connector server]
    Server --> Governance[Write governance middleware]
    Governance --> Catalog[Catalog tools: one per operation]
    Catalog --> Client[Governed HTTP client]
    Client --> Frigate[Configured Frigate instance]
    Resolver[Credential references and TLS policy] --> Client
    Pinned[Pinned published OpenAPI document] --> Catalog
    Content[Packaged prompts skill ontology sources] --> Server
```

Registration happens on the server itself: `register_backend` in `frigate_mcp/backend.py` renames each provider-built tool to its catalog served name and adds it to the server, then adds the governance middleware. A mounted sub-server would be invisible to the connector-surface read, so the tools land where the standard counts them. The served proof commands live in [quickstart.md](quickstart.md).

## Phase 2: Task approach

`tasks.md` holds one task line per row, in delivery order: the pin and parity first (the surface everything else hangs from), then credentials and bounds (the client), then the served behaviour rows (events, media, pagination, governance), and the server assembly last. Every task landed with its bound test in the same reviewed history; a task is checked once its code and test are on the branch.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit gates apply — `uvx pre-commit run --all-files` for the commit stage and `uvx pre-commit run --all-files --hook-stage pre-push` for the push stage: ruff check and format, the file hygiene hooks, `connector-standard`, `secrets`, `spec` and `tests-fast`. The suite runs with `uv run pytest tests -q`. The pinned document's sha256 is verified at every load, and the served surface must equal the catalog with no placeholder or selected-operations substitution. No scanner gaming and no duplicate SDK implementation.

## Production caller chain

The entry point is `build_server` (`frigate_mcp/mcp_server.py:13`), declared through the `scion_sdk.connector` entry point in `frigate_mcp/__init__.py`. The SDK factory calls `register_backend_tools` (`frigate_mcp/mcp/__init__.py:42`), which calls `register_backend` (`frigate_mcp/backend.py:249`): the catalog tools register on the server and `BackendGovernance` gates every call. A governed call resolves `FRIGATE_MCP_API_KEY` through the SDK credential reference and places the resolved token as the `frigate_token` cookie in `frigate_mcp/auth.py`; the effect boundary is the operator's configured Frigate instance. Obsolete scaffold paths this change deletes: `frigate_mcp/api/`, `frigate_mcp/error_rendering.py`, `frigate_mcp/frigate_input_models.py`, `frigate_mcp/frigate_response_models.py`, `frigate_mcp/kg_ingest.py`, `frigate_mcp/main_agent.json`, `frigate_mcp/mcp/mcp_system.py`, the two scaffold prompts and the seven scaffold test modules they bound.

## Cross-repo seams

None. The connector consumes the public scion-sdk package surface and owns no row in another repository.
