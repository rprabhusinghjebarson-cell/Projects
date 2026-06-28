"""Simple evaluation metrics."""

from __future__ import annotations


def exact_match(prediction: str, expected: str) -> bool:
    """Case-insensitive exact match."""
    return prediction.strip().lower() == expected.strip().lower()


def token_overlap(prediction: str, expected: str) -> float:
    """Return token overlap ratio between prediction and expected answer."""
    predicted_tokens = set(prediction.lower().split())
    expected_tokens = set(expected.lower().split())
    if not expected_tokens:
        return 0.0
    return len(predicted_tokens & expected_tokens) / len(expected_tokens)
