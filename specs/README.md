# Connector specifications

Follow the [shared spec standard](https://github.com/Knuckles-Team/pipelines/blob/main/reference/spec-standard.md).

## Owner map

| Prefix | Owner |
|---|---|
| `CONN-FRIGATE-MCP` | This connector's Frigate NVR behavior |
| `FRIGATE` | This repository's concept registry |

- [`CONN-FRIGATE-MCP`](frigate-mcp/spec.md) — Serve the Frigate NVR HTTP API through the shared connector contracts.

The lifecycle generator owns delivery receipts in `status.json`.
Run `pipelines-hook spec-status --write` after reviewed source changes enter Git history.
Run `pipelines-hook spec-standard` and `pipelines-hook spec-decomposition` before publishing source changes.
See the [delivery dashboard](https://knuckles-team.github.io/frigate-mcp/spec-delivery/).
