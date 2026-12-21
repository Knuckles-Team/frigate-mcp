# frigate-mcp

![PyPI - Version](https://img.shields.io/pypi/v/frigate-mcp)
![PyPI - License](https://img.shields.io/pypi/l/frigate-mcp)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/frigate-mcp)

> MCP connector for the Frigate NVR HTTP API.

## Overview

`frigate-mcp` serves the Frigate NVR HTTP API through the
[scion-sdk](https://github.com/Knuckles-Team/scion-sdk) connector contracts. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

The tool surface is generated one-to-one from Frigate's published OpenAPI catalog. The catalog (Frigate v0.18.4) is pinned byte-for-byte under `frigate_mcp/api_spec/` with its provenance record, and the build refuses a digest mismatch, so the served tools and the vendor contract cannot drift silently.

- **Server-side authentication.** The NVR session token resolves from a credential reference (`env://` or `openbao://`) and travels only as the `frigate_token` cookie. A credential is never a tool argument.
- **Guarded writes.** Every non-GET tool belongs to a write class. It is refused unless the operator write switch is on and the caller confirms explicitly (`confirm=true` or elicitation). Every write decision is audited.
- **Declared effects.** Writes, and the GET tools that expose credentials, end a session or cut time-window media, are served destructive; the configuration reads serve a fixed credential-free summary.
- **Bounded transport.** Each call has a finite timeout, one attempt, refused redirects, origin containment and a 16 MiB response bound (128 MiB for the raw event summary, which is condensed before it is served).
- **Typed media.** Snapshot, clip and playback reads answer with a JSON envelope (media type, size, sha256, base64 content).
- **Always starts.** Without configuration the server still lists its whole surface, and every backend call answers with a typed `FRIGATE_NOT_CONFIGURED` refusal.

## Tools

The server serves 179 tools in the `frigate` namespace, one per published operation, named `frigate_<method>_<path>`. There are 100 reads and 79 writes. Every write is gated as described above.

The full list, with the input schema of each tool, comes from the server's `tools/list` and is described on the [usage page](https://knuckles-team.github.io/frigate-mcp/usage/) of the documentation site. By the Frigate API tag, the tools fall into these groups:

| Group | Tools | Covers |
|---|---|---|
| App | 33 | Version, stats, metrics, configuration, labels, timeline, restart and debug replay |
| Media | 28 | Camera frames, snapshots, clips, thumbnails and playback |
| Classification | 25 | Faces, license plate reprocessing, reindex, transcription and custom classification datasets |
| Events | 24 | Event queries, search, summaries, edits, retention, descriptions and trigger embeddings |
| Export | 16 | Exports, export jobs and cases |
| Camera | 12 | go2rtc streams, stream probes, camera feature controls and camera removal |
| Auth | 10 | Login, logout, profile and users |
| Review | 10 | Review items and review summaries |
| Chat | 6 | Chat tools, completion, execution and the VLM monitor |
| Recordings | 6 | Recording storage and summaries |
| Preview | 3 | Preview clips and frames |
| Motion Search | 3 | Motion search jobs |
| Notifications | 2 | Push notification registration |
| Logs | 1 | Service logs |

Beside the tools, the package ships three operator prompts, the `frigate-operations` skill and an ontology rollup (cameras, events, detections, recordings).

## Data sources

The connector declares one ingest source, `events`, read through `frigate_get_events` with offset paging (`limit`/`offset`) and mapped onto the `FrigateEvent` class. It declares three data locations, all behind `FRIGATE_MCP_BASE_URL`: events and detections, cameras (configuration), and recordings (summary). See `frigate_mcp/connector_sources.py` and `frigate_mcp/connector_contracts.py`.

## Installation

```bash
pip install "frigate-mcp[mcp]"
frigate-mcp --transport stdio
```

For HTTP, `frigate-mcp --transport streamable-http --host 127.0.0.1 --port 8000`. For an on-demand run, `uvx --from "frigate-mcp[mcp]" frigate-mcp`. The connector is also published as a container image by the shared release pipeline. The [deployment guide](docs/deployment.md) holds the transport and container examples.

## Configuration

| Variable | Kind |
|---|---|
| `FRIGATE_MCP_BASE_URL` | Endpoint (include the `/api` path prefix) |
| `FRIGATE_MCP_API_KEY` | Credential reference, never a value (server-side only) |
| `FRIGATE_MCP_ALLOW_WRITES` | Operator write switch (default `false`) |
| `FRIGATE_MCP_ALLOW_PLAINTEXT` | Allow credential-bearing `http://` origins (default `false`) |

`FRIGATE_MCP_API_KEY` is `env://NAME` or `openbao://mount/path#field`. See `.env.example`.

Transport, auth, TLS profile and credential references are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/frigate-mcp/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written.

## Development

```bash
uv sync --all-extras
uv run pytest
pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps.

## License

MIT. See [LICENSE](LICENSE).
