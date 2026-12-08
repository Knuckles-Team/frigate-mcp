# Frigate MCP engineering contract

<!-- agent-contract:start -->
## Agent contract

Tool-neutral rules for any AI agent or human working in this repository. This block is maintained by the fleet standard; edit outside the markers.

- **Owner boundary:** this repository owns one external system's calls, mappings and MCP tools (spec prefix `CONN-FRIGATE-MCP-`); it depends on the connector SDK only. Feature routing across repositories: [ecosystem boundaries](https://github.com/Knuckles-Team/pipelines/blob/main/reference/ecosystem-boundaries.md).
- **Setup:** `uv sync --extra test` installs the locked environment and its declared test dependencies; `uv run pre-commit install` installs the git hooks.
- **Gates:** `uvx pre-commit run --all-files` must pass before you push. Do not bypass hooks to get green.
- **Commits:** one logical change per commit with a `Spec: <ID>` trailer (or `Spec: none (<reason>)`), plus a `Co-Authored-By:` trailer naming the assisting agent. Stage explicit paths only; never `git add -A` or `git add .`. Use your own configured Git identity, never a tool or bot name.
- **Org rules:** [organization AGENTS.md](https://github.com/Knuckles-Team/.github/blob/main/AGENTS.md).
<!-- agent-contract:end -->

## Architecture

The pinned OpenAPI catalog (`frigate_mcp/api_spec/`, byte-for-byte from the
upstream Frigate release) is the single source of the tool surface:
`backend_spec.py` and `backend_catalog.py` generate the typed catalog tools --
one tool per published operation, named `frigate_<method>_<path slug>` -- and
`backend.py` registers them on the connector server under governance
middleware (write classes, confirmations, typed refusals, audit).
`auth.py`, `bounds.py` and `media.py` own the governed HTTP client:
server-side credential references, origin rules, TLS profile, response bounds
and the deterministic binary-media envelope. `mcp_server.py` builds the served
connector through the SDK. Skills, prompts and the ontology ship as packaged
content data.

## Setup and commands

Use the repository's locked environment. Install its declared test dependencies
and pre-commit before running `pre-commit run --all-files` and `pytest -q`.
The shared pipelines hooks own scanner versions and gate policy; provision
those tools through the approved development environment, never a hook-time
installer. The served tool surface must equal the pinned catalog; the parity,
credential, bounds, media, pagination and governance suites enforce that with
a mocked transport -- no live service is needed to run them. Run
`mkdocs build --strict` for documentation.

## Development rules

Keep configuration as operator-provided references. Do not generate credentials,
commit resolved secrets, bypass failing gates, or infer publication/deployment
permission from a scaffolding request. Test real contract behavior with fakes
at outbound boundaries. A schema fingerprint is not release certification.

## Documentation and delivery

[README.md](README.md) contains install/start instructions; [docs/](docs/index.md)
contains usage and constraints. Keep both synchronized with code and examples.
Follow the current shared pipelines spec standard for requirement bundles and
its generators for status and the delivery dashboard; do not hand-maintain status.

## Branching and isolation

Use a distinct topic branch and real Git worktree. Stage reviewed paths only;
never stash another session's work or disable verification. Commit, push, open
a PR, merge, publish and deploy each require the applicable user authorization
and checks. Do not automatically merge or remove worktrees after scaffolding.
