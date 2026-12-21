# Usage — API / CLI / MCP

`frigate-mcp` exposes the same capability three ways: as **MCP tools** an agent
calls, as a **Python API** you import, and as a **CLI**.

## As an MCP server

Once [deployed](deployment.md), the server serves the connector's whole
surface: 179 typed tools (namespace `frigate`, one per published Frigate API
operation), operator prompts and packaged content. Reads are available to any
configured caller; every non-GET tool belongs to a write class and answers
with a typed refusal unless the operator write switch is enabled *and* the
call carries explicit confirmation (`confirm=true`, or elicitation where the
client supports it).

Some GET tools are destructive too and need the same confirmation, though not
the write switch: the raw configuration reads (they hold credentials), logout,
first-time login, the media sync job read and the time-window clip, preview and
VOD reads. `frigate_get_config` and `frigate_get_config_schema_json` stay
read-only and serve a fixed summary: cameras with their enabled features,
zones, tracked objects and retention, or the section outline of the schema.

The served server also asks for a person's approval, carried by the gateway on
the request, before any destructive tool; without it the call fails with
`approval_required`.

Tools resolve their backend from operator configuration:

- `FRIGATE_MCP_BASE_URL` — the NVR origin, including the `/api` path prefix.
- `FRIGATE_MCP_API_KEY` — a credential reference (`env://NAME` or
  `openbao://mount/path#field`); the resolved token travels only as the
  `frigate_token` cookie and is never a tool argument.
- `FRIGATE_MCP_ALLOW_WRITES` — the operator write switch (default `false`).
- `FRIGATE_MCP_ALLOW_PLAINTEXT` — permits credential-bearing plaintext HTTP
  origins (default `false`).

## As a Python API

```python
from frigate_mcp.mcp_server import build_server

server = build_server()  # the served FastMCP instance, built from the
# declared connector and its packaged content
```

The server builds without contacting the NVR; backend calls are made only when
a tool is invoked.

## As a CLI

Configure `FRIGATE_MCP_BASE_URL`, `FRIGATE_MCP_API_KEY` and the operator
switches through operator-provided settings, then run:

```bash
frigate-mcp --transport stdio
```

### Explicit HTTP endpoint

HTTPS remains the default. For an existing HTTP-only endpoint you are
authorized to use, set `FRIGATE_MCP_BASE_URL=http://frigate.example.invalid/api`
and explicitly set `FRIGATE_MCP_ALLOW_PLAINTEXT=true`. The connector refuses
credential-bearing plaintext origins otherwise. Requests remain bound to the
configured origin; redirects stay disabled and every call makes exactly one
attempt. HTTP carries requests without TLS encryption; the switch never retries
HTTPS over HTTP and never changes certificate verification. Leave the flag
false for HTTPS.
