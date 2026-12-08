"""The typed refusal codes of the backend tier (CONN-FRIGATE-MCP-R008).

The server always starts. A missing or unusable backend configuration never
raises at build time; it turns into a typed refusal at the tool layer, so
every other tool of the connector keeps serving.
"""

from __future__ import annotations

__all__ = ["FRIGATE_CONFIG_INVALID", "FRIGATE_NOT_CONFIGURED"]

#: The refusal a backend call answers with while the backend is not
#: configured: the tier is off, not broken.
FRIGATE_NOT_CONFIGURED = "FRIGATE_NOT_CONFIGURED"

#: The refusal every backend call answers with while the backend settings are
#: set but unusable (a malformed origin, plaintext without the opt-in, an
#: unresolvable credential reference, a failing TLS profile). The server
#: still starts.
FRIGATE_CONFIG_INVALID = "FRIGATE_CONFIG_INVALID"
