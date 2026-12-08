"""No stale import surfaces (R008).

The package must contain no stale agent-utilities or connector-SDK-rename
imports, and every module must import cleanly without a live service.
"""

from __future__ import annotations

import importlib
import re
import tomllib
from pathlib import Path

import pytest

import frigate_mcp

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R008")

ROOT = Path(__file__).resolve().parent.parent

#: The retired platform packages and the scaffold modules this build deleted.
STALE_PACKAGES = re.compile(
    r"\b(?:agent_utilities|agent_connector_sdk|native_ingest|kg_ingest)\b"
)
REMOVED_MODULES = (
    "frigate_input_models",
    "frigate_response_models",
    "error_rendering",
    "api_client_base",
    "api_client_system",
    "mcp_system",
)


def test_no_stale_import_surfaces_across_the_package():
    package_root = Path(frigate_mcp.__file__).parent
    offenders = []
    for path in sorted(package_root.rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        for match in STALE_PACKAGES.finditer(text):
            offenders.append(f"{path.name}: {match.group()}")
        for name in REMOVED_MODULES:
            if re.search(rf"\b{name}\b", text):
                offenders.append(f"{path.name}: {name}")
    assert not offenders, offenders


def test_every_module_imports_cleanly():
    package_root = Path(frigate_mcp.__file__).parent
    for path in sorted(package_root.rglob("*.py")):
        if path.name == "__init__.py":
            continue
        relative = path.relative_to(package_root.parent).with_suffix("")
        module = str(relative).replace("/", ".").replace("\\", ".")
        importlib.import_module(module)


def test_declared_dependencies_are_the_sdk():
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    dependencies = pyproject["project"]["dependencies"]
    assert any(dep.startswith("scion-sdk") for dep in dependencies), dependencies
    for dep in dependencies:
        assert "agent-utilities" not in dep, dep
        assert "agent-connector-sdk" not in dep, dep
