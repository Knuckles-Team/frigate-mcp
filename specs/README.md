# Connector specifications

Follow the [shared spec standard](https://github.com/Knuckles-Team/pipelines/blob/7b3d18d72b5622d455ece3bbe45a9482bc6e8b5e/reference/spec-standard.md).

## Owner map

| Prefix | Owner |
|---|---|
| `CONN` | This connector's external-system behavior |
| `FRIGATE` | This repository's concept registry |

- [`CONN-FRIGATE-MCP`](frigate-mcp/spec.md) — Integrate Frigate Mcp through the shared connector contracts.

The lifecycle generator owns delivery receipts in `status.json`.
Run `pipelines-hook spec-status --write` after reviewed source changes enter Git history.
Run `pipelines-hook spec-standard` and `pipelines-hook spec-decomposition` before publishing source changes.
See the [delivery dashboard](https://knuckles-team.github.io/frigate-mcp/spec-delivery/).
