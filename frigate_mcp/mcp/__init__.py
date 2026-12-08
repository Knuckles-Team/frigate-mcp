"""The connector's tool registrars.

The backend API is one tool per operation (CONN-FRIGATE-MCP-R001); a backend
setting that cannot be used never stops the server: every backend tool
answers the typed refusal ``FRIGATE_CONFIG_INVALID`` instead
(CONN-FRIGATE-MCP-R008).
"""

from __future__ import annotations

import logging

from scion_sdk.config import ConfigurationError

from ..auth import PLACEHOLDER_ORIGIN, build_client, frigate_settings
from ..backend import Gate, register_backend
from ..error_authority import FRIGATE_CONFIG_INVALID

__all__ = ["register_backend_tools"]

_logger = logging.getLogger(__name__)


def _backend_gate():
    """The client and gate; unusable settings give a refusing gate, never a raise."""
    import httpx

    try:
        settings = frigate_settings()
        client = build_client(settings)
    except (ConfigurationError, ValueError, OSError, RuntimeError, LookupError) as exc:
        # The cause names the bad setting's rule, never a credential value.
        _logger.warning("%s: backend tools refuse: %s", FRIGATE_CONFIG_INVALID, exc)
        return httpx.AsyncClient(base_url=PLACEHOLDER_ORIGIN), Gate(
            configured=False, allow_writes=False, refusal=FRIGATE_CONFIG_INVALID
        )
    return client, Gate(
        configured=settings.configured, allow_writes=settings.allow_writes
    )


def register_backend_tools(mcp):
    """Register every backend operation as ``frigate_<method>_<path slug>``."""
    client, gate = _backend_gate()
    register_backend(mcp, client, gate)
