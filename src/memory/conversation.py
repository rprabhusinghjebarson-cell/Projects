"""Reusable conversation storage."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ConversationTurn:
    """One conversation turn."""

    user: str
    assistant: str


class ConversationStore:
    """Simple list-backed conversation store."""

    def __init__(self) -> None:
        self.turns: list[ConversationTurn] = []

    def add_turn(self, user: str, assistant: str) -> None:
        """Add a turn."""
        self.turns.append(ConversationTurn(user=user, assistant=assistant))

    def latest(self) -> ConversationTurn | None:
        """Return the most recent turn."""
        return self.turns[-1] if self.turns else None
