"""Simple in-memory vector store for starter RAG experiments."""

from __future__ import annotations

import math
from dataclasses import dataclass

from src.rag.loader import Document


@dataclass(slots=True)
class SearchResult:
    """Search result from a vector store."""

    document: Document
    score: float


def cosine_similarity(left: list[float], right: list[float]) -> float:
    """Compute cosine similarity for two vectors."""
    if len(left) != len(right):
        raise ValueError("Vectors must have the same dimensions")

    numerator = sum(a * b for a, b in zip(left, right, strict=True))
    left_norm = math.sqrt(sum(a * a for a in left))
    right_norm = math.sqrt(sum(b * b for b in right))
    denominator = left_norm * right_norm
    if denominator == 0:
        return 0.0
    return numerator / denominator


class InMemoryVectorStore:
    """Tiny vector store for tests and local prototypes."""

    def __init__(self) -> None:
        self._items: list[tuple[Document, list[float]]] = []

    def add(self, documents: list[Document], vectors: list[list[float]]) -> None:
        """Add documents and vectors."""
        if len(documents) != len(vectors):
            raise ValueError("documents and vectors must have equal length")
        self._items.extend(zip(documents, vectors, strict=True))

    def search(self, query_vector: list[float], *, top_k: int = 3) -> list[SearchResult]:
        """Return top-k nearest documents."""
        results = [
            SearchResult(document=document, score=cosine_similarity(query_vector, vector))
            for document, vector in self._items
        ]
        return sorted(results, key=lambda item: item.score, reverse=True)[:top_k]
