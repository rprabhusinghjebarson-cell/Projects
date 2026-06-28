"""Google Gemini client wrapper."""

from __future__ import annotations

import os


class GeminiClient:
    """Small wrapper around google-genai."""

    def __init__(self, model: str | None = None, api_key: str | None = None) -> None:
        self.model = model or os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")

        if not self.api_key:
            raise RuntimeError("Set GOOGLE_API_KEY in your .env file before using GeminiClient.")

        try:
            from google import genai
        except ImportError as exc:
            raise RuntimeError(
                "Install the google-genai package: pip install google-genai"
            ) from exc

        self.client = genai.Client(api_key=self.api_key)

    def chat(self, message: str) -> str:
        """Generate text for a single prompt."""
        response = self.client.models.generate_content(model=self.model, contents=message)
        return response.text or ""
