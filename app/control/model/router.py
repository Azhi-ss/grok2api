"""Model routing resolution."""


class ModelRouter:
    """Resolves model aliases to target model lists.

    Args:
        routes: A mapping of model alias to an ordered list of target models.
    """

    def __init__(self, routes: dict[str, list[str]]) -> None:
        self._routes = routes

    def resolve(self, model: str) -> list[str]:
        """Return the ordered list of route targets for *model*.

        Returns an empty list if *model* is not in the routing table.
        """
        return list(self._routes.get(model, []))

    @classmethod
    def from_config(cls, config: dict) -> "ModelRouter":
        """Create router from application config."""
        routes = config.get("routing", {})
        return cls(routes)
