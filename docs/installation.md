# Installation

`frigate-mcp` is a standard Python package and a prebuilt container image.

## Requirements

- **Python 3.12–3.14**.
- SDK configuration containing the service origin, a credential reference and TLS profile selectors.

## From PyPI (recommended)

```bash
pip install frigate-mcp
```

### Optional extras

| Extra | Install | Pulls in |
|---|---|---|
| `mcp` | `pip install "frigate-mcp[mcp]"` | MCP runtime + SDK graph client |
| `all` | `pip install "frigate-mcp[all]"` | Everything above |

## From source

```bash
git clone https://github.com/Knuckles-Team/frigate-mcp.git
cd frigate-mcp
pip install -e ".[mcp]"
```

## Docker

```bash
IMAGE_REF='<registry>/frigate-mcp@sha256:<digest>'
docker pull "$IMAGE_REF"
```
