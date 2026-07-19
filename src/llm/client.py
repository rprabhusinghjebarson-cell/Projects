"""OpenAI/Gemini LLM client with deterministic fallback."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True, slots=True)
class LLMGeneration:
    """LLM generation metadata."""

    text: str
    provider: str
    model: str


class WellnessLLM:
    """Generate final wellness explanations using OpenAI or Gemini."""

    def __init__(self, provider: str | None = None) -> None:
        load_dotenv(override=True)
        self.provider = (provider or os.getenv("LLM_PROVIDER", "auto")).strip().lower()

    def generate(self, prompt: str, fallback_text: str) -> LLMGeneration:
        """Generate text using the selected provider, or return fallback text."""
        if self.provider in {"auto", "openai"} and os.getenv("OPENAI_API_KEY"):
            return self._generate_openai(prompt)

        if self.provider in {"auto", "gemini", "google"} and os.getenv("GOOGLE_API_KEY"):
            return self._generate_gemini(prompt)

        return LLMGeneration(text=fallback_text, provider="local_fallback", model="deterministic")

    def _generate_openai(self, prompt: str) -> LLMGeneration:
        """Generate using OpenAI Responses API."""
        from openai import OpenAI

        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        response = client.responses.create(model=model, input=prompt)
        return LLMGeneration(text=response.output_text, provider="openai", model=model)

    def _generate_gemini(self, prompt: str) -> LLMGeneration:
        """Generate using Google Gemini."""
        from google import genai

        model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
        client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
        response = client.models.generate_content(model=model, contents=prompt)
        return LLMGeneration(text=response.text or "", provider="gemini", model=model)
