"""OpenAI client wrapper.

The API key is read from `OPENAI_API_KEY`. Keep it in `.env`, not in source code.
"""

from __future__ import annotations

import os
from typing import Any


class OpenAIClient:
    """Small wrapper around the OpenAI Responses API."""

    def __init__(self, model: str | None = None, api_key: str | None = None) -> None:
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")

        if not self.api_key:
            raise RuntimeError("Set OPENAI_API_KEY in your .env file before using OpenAIClient.")

        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError("Install the openai package: pip install openai") from exc

        self.client = OpenAI(api_key=self.api_key)

    def chat(self, message: str, *, system: str = "You are a helpful assistant.") -> str:
        """Send a single-turn chat-style request and return text output."""
        response: Any = self.client.responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": system},
                {"role": "user", "content": message},
            ],
        )
        return response.output_text
