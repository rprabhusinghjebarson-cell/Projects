"""A small starter agent."""

from __future__ import annotations

from collections.abc import Callable

from src.agents.memory import ConversationMemory


class BasicAgent:
    """Simple callable agent with memory."""

    def __init__(self, llm: Callable[[str], str] | None = None) -> None:
        self.llm = llm
        self.memory = ConversationMemory()

    def run(self, user_message: str) -> str:
        """Process a user message."""
        self.memory.add("user", user_message)

        if self.llm is None:
            response = f"Demo agent received: {user_message}"
        else:
            response = self.llm(user_message)

        self.memory.add("assistant", response)
        return response
