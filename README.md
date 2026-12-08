# frigate-mcp

![GitHub Repo stars](https://img.shields.io/github/stars/Knuckles-Team/frigate-mcp)
![GitHub forks](https://img.shields.io/github/forks/Knuckles-Team/frigate-mcp)
![GitHub contributors](https://img.shields.io/github/contributors/Knuckles-Team/frigate-mcp)
![GitHub license](https://img.shields.io/github/license/Knuckles-Team/frigate-mcp)
![GitHub last commit (by committer)](https://img.shields.io/github/last-commit/Knuckles-Team/frigate-mcp)
![GitHub pull requests](https://img.shields.io/github/issues-pr/Knuckles-Team/frigate-mcp)
![GitHub closed pull requests](https://img.shields.io/github/issues-pr-closed/Knuckles-Team/frigate-mcp)
![GitHub issues](https://img.shields.io/github/issues/Knuckles-Team/frigate-mcp)
![GitHub top language](https://img.shields.io/github/languages/top/Knuckles-Team/frigate-mcp)
![GitHub language count](https://img.shields.io/github/languages/count/Knuckles-Team/frigate-mcp)
![GitHub repo size](https://img.shields.io/github/repo-size/Knuckles-Team/frigate-mcp)
![GitHub repo file count (file type)](https://img.shields.io/github/directory-file-count/Knuckles-Team/frigate-mcp)
![PyPI - Version](https://img.shields.io/pypi/v/frigate-mcp)
![PyPI - Downloads](https://img.shields.io/pypi/dd/frigate-mcp)
![PyPI - License](https://img.shields.io/pypi/l/frigate-mcp)
![PyPI - Wheel](https://img.shields.io/pypi/wheel/frigate-mcp)
![PyPI - Implementation](https://img.shields.io/pypi/implementation/frigate-mcp)
![MCP Server](https://badge.mcpx.dev?type=server 'MCP Server')

Frigate NVR connector + MCP server

The [documentation site](https://knuckles-team.github.io/frigate-mcp/) contains the
full API, deployment, security, and operational reference. This README is the concise
entry point for installation and the supported runtime surfaces.

## Overview

`frigate-mcp` wraps the Frigate NVR HTTP API with the
[scion-sdk](https://github.com/Knuckles-Team/scion-sdk) connector contracts. Its
tool surface is generated one-to-one from Frigate's published OpenAPI catalog,
pinned byte-for-byte in this repository, so the served tools and the vendor
contract can never drift silently. Configuration uses runtime credential
references; resolved credentials and private endpoints are never committed.

## Key capabilities

- **Catalog parity** — one typed tool per published API operation (179 tools at
  the pinned Frigate v0.18.4 catalog), generated from the pinned OpenAPI
  document; a test suite pins the served surface to the catalog.
- **Server-side authentication** — the NVR session token resolves from a
  credential reference (`env://` or `openbao://`) and travels only as the
  `frigate_token` cookie. A credential is never a tool argument.
- **Guarded writes** — every non-GET operation belongs to a write class and is
  refused unless the operator write switch is enabled *and* the caller confirms
  explicitly (`confirm=true` or elicitation). Every write decision is audited.
- **Bounded transport** — TLS-profile-governed client with a finite timeout,
  exactly one attempt per call, refused redirects, origin containment and a
  16 MiB response bound.
- **Typed media** — snapshot, clip and playback endpoints answer with a
  deterministic JSON envelope (media type, size, sha256, base64 content)
  instead of crashing on binary bodies the published catalog declares as JSON.
- **Ecosystem content** — operator prompts, an operations skill and an ontology
  rollup (cameras, events, detections, recordings) ship as packaged data.

## Quick start

Configure the connector with operator-provided references (see `.env.example`):

```bash
export FRIGATE_MCP_BASE_URL="https://frigate.example.invalid/api"
export FRIGATE_MCP_API_KEY=env://FRIGATE_TOKEN   # a reference, never a value
```

Install the package and run its server:

```bash
python -m pip install "frigate-mcp[mcp]"
frigate-mcp
```

For an on-demand run, use `uvx`:

```bash
uvx --from "frigate-mcp[mcp]" frigate-mcp
```

The networked server binds to loopback by default:

```bash
frigate-mcp --transport streamable-http --host 127.0.0.1 --port 8000
```

Without configuration the server still starts and lists its whole surface;
every backend call then answers with a typed `FRIGATE_NOT_CONFIGURED` refusal
instead of reaching for a network.

## Architecture

The pinned catalog is the single source of the tool surface:

```text
client → MCP server → governance middleware → catalog tools on the server
                          │        │                  (OpenAPI catalog:
              typed refusals  audit log               one tool per operation)
                                     governed HTTP client ← credential references
                                              │           + TLS profile + bounds
                                          Frigate NVR
```

## MCP configuration

The server supports local `stdio` and authenticated `streamable-http`
deployments. Keep endpoint and credential references in client configuration;
do not put resolved values there.

```json
{
  "mcpServers": {
    "frigate-mcp": {
      "command": "frigate-mcp",
      "args": [],
      "env": {
        "FRIGATE_MCP_BASE_URL": "https://frigate.example.invalid/api",
        "FRIGATE_MCP_API_KEY": "<credential reference, e.g. env://FRIGATE_TOKEN>",
        "FRIGATE_MCP_ALLOW_WRITES": "false",
        "FRIGATE_MCP_ALLOW_PLAINTEXT": "false"
      }
    }
  }
}
```

The `FRIGATE_MCP_API_KEY` value is a credential *reference* — `env://NAME` or
`openbao://mount/path#field` — never a resolved token. Supply it through the
operator environment or a secret projection.

For a networked deployment, use an authenticated TLS ingress and keep the
allowlist in `MCP_ALLOWED_HOSTS`. A configured remote example is
`https://service.example.invalid/mcp`; it is documentation-only and is never
contacted by the build.

Container builds install this checkout, so the connector need not be published
first. Run from the repository root:

```bash
docker build --file docker/Dockerfile --target mcp -t frigate-mcp:mcp-local .
```

Deploy reviewed images by digest (`frigate-mcp@sha256:<digest>`) and include
`--cap-drop=ALL` in the runtime policy. The [deployment guide](https://knuckles-team.github.io/frigate-mcp/deployment/)
contains the complete transport and container examples.

## Documentation

Use the [Pages documentation](https://knuckles-team.github.io/frigate-mcp/) for
installation details, API capabilities, deployment profiles, platform integration,
and the concept registry. The concise local references remain available at:

- [Installation](docs/installation.md)
- [Usage](docs/usage.md)
- [Deployment](docs/deployment.md)
- [Platform](docs/platform.md)
- [Concept registry](docs/concepts.md)

## Development

Create an isolated branch, install the test extra, and run the complete local gate:

```bash
uv sync --extra test
pytest tests -q
pre-commit run --all-files
```

Keep MCP examples and environment documentation aligned with the implemented
settings. Add focused positive and adversarial tests for every behavior change;
every requirement row in `specs/` is bound by a running test. See `AGENTS.md`
for the current module ownership and release checks.

## License

This project is distributed under the MIT license. See [LICENSE](LICENSE) for the
complete terms.
