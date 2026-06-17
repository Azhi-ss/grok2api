"""Tests for ModelRouter routing resolution."""

import pytest

from app.control.model.router import ModelRouter


def test_resolve_unknown_model_returns_empty():
    """When model is not in routing table, return empty list."""
    router = ModelRouter({"grok": ["grok-4"]})
    result = router.resolve("unknown")
    assert result == []


def test_resolve_returns_route_targets():
    """When model is in routing table, return targets."""
    routes = {
        "grok": ["grok-4.20-fast", "grok-4.3-low"],
    }
    router = ModelRouter(routes)
    result = router.resolve("grok")
    assert result == ["grok-4.20-fast", "grok-4.3-low"]


def test_resolve_preserves_order():
    """Route targets are returned in configured order."""
    routes = {
        "grok": ["grok-4.3-console", "grok-4.20-fast", "grok-4.3-low"],
    }
    router = ModelRouter(routes)
    result = router.resolve("grok")
    assert result[0] == "grok-4.3-console"
    assert result[-1] == "grok-4.3-low"


def test_from_config_creates_router():
    """ModelRouter can be created from config dict."""
    config = {
        "routing": {
            "grok": ["grok-4.20-fast", "grok-4.3-low"],
        }
    }
    router = ModelRouter.from_config(config)
    assert router.resolve("grok") == ["grok-4.20-fast", "grok-4.3-low"]
    assert router.resolve("unknown") == []
