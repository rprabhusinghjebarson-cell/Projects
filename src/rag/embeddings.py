"""Embedding helpers."""

from __future__ import annotations

import hashlib
import math
import os


class HashEmbeddings:
    """Small deterministic embedding model for tests and offline demos.

    This is not semantically meaningful, but it lets the pipeline run without
    downloading a model.
    """

    def __init__(self, dimensions: int = 64) -> None:
        self.dimensions = dimensions

    def embed(self, text: str) -> list[float]:
        """Return a deterministic normalized vector."""
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        values = [digest[i % len(digest)] / 255 for i in range(self.dimensions)]
        norm = math.sqrt(sum(value * value for value in values)) or 1.0
        return [value / norm for value in values]

    def embed_many(self, texts: list[str]) -> list[list[float]]:
        """Embed many strings."""
        return [self.embed(text) for text in texts]


class SentenceTransformerEmbeddings:
    """Sentence-transformers embedding adapter."""

    def __init__(self, model_name: str | None = None) -> None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as exc:
            raise RuntimeError(
                "Install sentence-transformers to use this embedding model."
            ) from exc

        self.model = SentenceTransformer(
            model_name or os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
        )

    def embed(self, text: str) -> list[float]:
        """Embed one string."""
        return self.model.encode(text, normalize_embeddings=True).tolist()

    def embed_many(self, texts: list[str]) -> list[list[float]]:
        """Embed many strings."""
        return self.model.encode(texts, normalize_embeddings=True).tolist()
