"""Frigate NVR connector: the published API catalog as one typed tool per operation."""

from __future__ import annotations

import importlib
import inspect

from scion_sdk.connector import Connector

from .error_authority import FRIGATE_CONFIG_INVALID, FRIGATE_NOT_CONFIGURED

connector = Connector(
    instructions=(
        "Frigate NVR connector: every operation of Frigate's published API as one "
        "typed tool (frigate_<method>_<path>). Reads cover cameras, events, "
        "detection metadata, recordings, media and configuration; writes are "
        "guarded by the operator's write switch plus a confirmation, and the "
        "session credential is a server-side reference, never a tool argument."
    ),
    tools="frigate_mcp.mcp",
)

__all__: list[str] = [
    "FRIGATE_CONFIG_INVALID",
    "FRIGATE_NOT_CONFIGURED",
    "connector",
]

OPTIONAL_MODULES = {
    "frigate_mcp.mcp_server": "mcp",
}


def _import_module_safely(module_name: str):
    """Try to import a module and return it, or None if not available."""
    try:
        return importlib.import_module(module_name)
    except ImportError:
        return None


def _expose_members(module):
    """Expose public classes and functions from a module into globals and __all__."""
    for name, obj in inspect.getmembers(module):
        if (inspect.isclass(obj) or inspect.isfunction(obj)) and not name.startswith(
            "_"
        ):
            globals()[name] = obj
            if name not in __all__:
                __all__.append(name)


for _module_name, _extra_name in OPTIONAL_MODULES.items():
    _module = _import_module_safely(_module_name)
    if _module is not None:
        _expose_members(_module)
        globals()[f"{_extra_name.upper()}_AVAILABLE"] = True
    else:
        globals()[f"{_extra_name.upper()}_AVAILABLE"] = False

__all__.append("_MCP_AVAILABLE")
