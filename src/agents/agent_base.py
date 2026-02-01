"""
Base class for all agents in the multi‑agent trading system.

An agent encapsulates a specialized role (e.g. sentiment analysis, technical
analysis) and exposes an `act` method that takes structured input and returns
structured output.  Subclasses should override the `act` method.
"""

from __future__ import annotations

from typing import Any, Dict


class Agent:
    """Abstract base class for agents."""

    def __init__(self, name: str) -> None:
        self.name = name

    def act(self, **kwargs: Any) -> Dict[str, Any]:
        """Perform the agent's task.

        Args:
            **kwargs: Arbitrary keyword arguments containing the necessary inputs.

        Returns:
            A dictionary with the agent's output.
        """
        raise NotImplementedError("Subclasses must implement the act method")
