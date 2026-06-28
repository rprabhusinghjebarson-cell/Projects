"""Conversation memory for simple agents."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Message:
    """Conversation message."""

    role: str
    content: str


class ConversationMemory:
    """In-memory conversation history."""

    def __init__(self) -> None:
        self.messages: list[Message] = []

    def add(self, role: str, content: str) -> None:
        """Append a message."""
        self.messages.append(Message(role=role, content=content))

    def as_text(self) -> str:
        """Render messages as text."""
        return "\n".join(f"{message.role}: {message.content}" for message in self.messages)

    def clear(self) -> None:
        """Clear memory."""
        self.messages.clear()
