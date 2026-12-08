# frigate-mcp

Frigate NVR **connector + MCP server** built on the scion-sdk connector
contracts — the published Frigate API served as one typed tool per operation.

!!! info "Official documentation"
    This site is the canonical reference for `frigate-mcp`, maintained alongside
    every release.

[![PyPI](https://img.shields.io/pypi/v/frigate-mcp)](https://pypi.org/project/frigate-mcp/)
![MCP Server](https://badge.mcpx.dev?type=server 'MCP Server')
[![License](https://img.shields.io/pypi/l/frigate-mcp)](https://github.com/Knuckles-Team/frigate-mcp/blob/main/LICENSE)
[![GitHub](https://img.shields.io/badge/source-GitHub-181717?logo=github)](https://github.com/Knuckles-Team/frigate-mcp)

## Overview

`frigate-mcp` serves Frigate's published OpenAPI catalog as typed MCP tools,
generated one-to-one from the catalog document pinned in this repository.
Cameras, events, detections, recordings, timeline reads and playback media are
available as typed tools; writes are governed by an operator switch plus
explicit caller confirmation.

Tools resolve `FRIGATE_MCP_BASE_URL`, the `FRIGATE_MCP_API_KEY` credential
reference, and the SDK TLS profile when invoked. Discovery requires no vendor
credentials or live service.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-launch: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run local transports or connect through an authenticated TLS ingress.
- :material-console: **[Usage](usage.md)** — the MCP tools, the Python client, and the CLI.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy the target service with Docker.
- :material-sitemap: **[Overview](overview.md)** — the tool surface and architecture.
- :material-graph: **[Concepts](concepts.md)** — the CONCEPT ID registry.

</div>
