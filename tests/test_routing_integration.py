"""Integration tests for model routing in the OpenAI chat completions endpoint."""

import pytest

from app.control.model.router import ModelRouter


class TestRouterImports:
    """Verify ModelRouter can be imported from router module."""

    def test_router_importable(self):
        from app.control.model.router import ModelRouter

        assert ModelRouter is not None


class TestResolveWithRoutes:
    """Test that routed models return the correct targets."""

    def test_resolve_returns_targets(self):
        routes = {"grok": ["grok-4.20-fast", "grok-4.3-low"]}
        router = ModelRouter(routes)

        targets = router.resolve("grok")
        assert targets == ["grok-4.20-fast", "grok-4.3-low"]

    def test_non_routed_model_returns_empty(self):
        """Non-routed model returns an empty list (not itself)."""
        routes = {"grok": ["grok-4.20-fast", "grok-4.3-low"]}
        router = ModelRouter(routes)

        targets = router.resolve("grok-4.20-fast")
        assert targets == []

    def test_from_config(self):
        config = {
            "routing": {
                "grok": ["grok-4.20-fast", "grok-4.3-low"],
            }
        }
        router = ModelRouter.from_config(config)
        assert router.resolve("grok") == ["grok-4.20-fast", "grok-4.3-low"]
        assert router.resolve("unknown") == []

    def test_empty_routes(self):
        router = ModelRouter({})
        assert router.resolve("any-model") == []
