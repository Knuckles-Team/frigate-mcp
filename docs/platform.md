# Backing Platform — Frigate NVR

`frigate-mcp` is a **client** of a Frigate NVR instance. Frigate is an open-source
network video recorder with AI detection; this page provides a Docker recipe for
deploying one locally as an operator-selected provider endpoint.

!!! note "Backing-system recipe"
    Each connector in the ecosystem follows the same convention — a
    `docs/platform.md` recipe for the system it integrates with, accompanied by a
    sample Compose stack. Systems offered only as a managed service have no local
    recipe.

## Single-node deployment (Compose)

```yaml
# docker/platform.compose.yml — reviewed starting point; adapt detection and
# storage to your hardware before use. See the upstream Frigate documentation
# for camera, detector and retention configuration.
services:
  frigate:
    image: ghcr.io/frigate/frigate:0.18.4
    restart: unless-stopped
    stop_grace_period: 30s
    ports:
      - "5000:5000"
    volumes:
      - ./frigate/config.yml:/config/config.yml:ro
      - ./frigate/storage:/media/frigate
      - type: tmpfs
        target: /tmp/cache
        tmpfs:
          size: 1000000000
```

The connector needs only the NVR's HTTP API and a session token:

1. Start the NVR and create an API token (or enable login-based token issuance)
   as described in the upstream Frigate documentation.
2. Provide the token to `frigate-mcp` as a credential reference — for example
   `FRIGATE_MCP_API_KEY=env://FRIGATE_TOKEN` with the token in the server
   environment or secret store. Never place the token in tool arguments,
   client configuration examples or committed files.
3. Point `FRIGATE_MCP_BASE_URL` at the NVR origin including its `/api` prefix.

Version note: the tool surface is generated from the Frigate v0.18.4 published
OpenAPI catalog pinned in `frigate_mcp/api_spec/`. A different NVR version may
serve additional or changed operations; the connector serves the pinned
catalog, and a catalog refresh is a reviewed change with regenerated parity
tests.
