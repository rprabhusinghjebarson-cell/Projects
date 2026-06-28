"""Hugging Face helper utilities."""

from __future__ import annotations

import os


def get_hf_token() -> str | None:
    """Return the Hugging Face token if configured."""
    return os.getenv("HF_TOKEN")


def load_sentence_transformer(model_name: str | None = None):
    """Load a sentence-transformers model lazily."""
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise RuntimeError(
            "Install sentence-transformers before loading embedding models."
        ) from exc

    return SentenceTransformer(model_name or os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2"))
