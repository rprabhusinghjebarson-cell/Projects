"""Local deterministic embeddings for FAISS-based MVP retrieval."""

from __future__ import annotations

import hashlib
import math
import re

try:
    from langchain_core.embeddings import Embeddings
except ImportError:  # pragma: no cover - compatibility fallback
    from langchain.embeddings.base import Embeddings


class HashEmbeddings(Embeddings):
    """A small deterministic bag-of-words hashing embedding model.

    It keeps the MVP runnable without downloading model weights or spending
    embedding API credits while still producing real FAISS vectors.
    """

    def __init__(self, dimensions: int = 384) -> None:
        self.dimensions = dimensions

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Embed multiple documents."""
        return [self._embed(text) for text in texts]

    def embed_query(self, text: str) -> list[float]:
        """Embed one query."""
        return self._embed(text)

    def _embed(self, text: str) -> list[float]:
        tokens = re.findall(r"[a-zA-Z][a-zA-Z0-9_]+", text.lower())
        vector = [0.0] * self.dimensions
        for token in tokens:
            digest = hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest()
            index = int.from_bytes(digest[:4], byteorder="little") % self.dimensions
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vector[index] += sign

        norm = math.sqrt(sum(value * value for value in vector))
        if norm == 0:
            return vector
        return [value / norm for value in vector]
