# CONN-FRIGATE-MCP quickstart

Run the served proof from a fresh checkout after `uv sync`:

- `PYTHONNOUSERSITE=1 uv run pytest tests/test_catalog_parity.py -q`
- `PYTHONNOUSERSITE=1 uv run pytest tests/test_server.py -q`
- `PYTHONNOUSERSITE=1 uv run pytest tests -q`
