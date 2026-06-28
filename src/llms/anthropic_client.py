"""Anthropic Claude client wrapper."""

from __future__ import annotations

import os


class AnthropicClient:
    """Small wrapper around Anthropic messages."""

    def __init__(self, model: str | None = None, api_key: str | None = None) -> None:
        self.model = model or os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-latest")
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")

        if not self.api_key:
            raise RuntimeError(
                "Set ANTHROPIC_API_KEY in your .env file before using AnthropicClient."
            )

        try:
            from anthropic import Anthropic
        except ImportError as exc:
            raise RuntimeError("Install the anthropic package: pip install anthropic") from exc

        self.client = Anthropic(api_key=self.api_key)

    def chat(self, message: str, *, max_tokens: int = 512) -> str:
        """Generate a response to a single user message."""
        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": message}],
        )
        return "".join(
            block.text for block in response.content if getattr(block, "type", "") == "text"
        )
