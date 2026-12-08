import importlib

import pytest


@pytest.mark.concept("FRIGATE-001")
def test_package_imports():
    """Top-level package exposes its public API. CONCEPT:FRIGATE-001"""
    module = importlib.import_module("frigate_mcp")
    assert hasattr(module, "__all__")
