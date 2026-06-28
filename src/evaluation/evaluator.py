"""Evaluation runner."""

from __future__ import annotations

from collections.abc import Callable

from src.evaluation.metrics import exact_match, token_overlap


def evaluate_qa(
    examples: list[dict[str, str]], predictor: Callable[[str], str]
) -> list[dict[str, float | bool | str]]:
    """Evaluate question-answer examples with simple metrics."""
    rows: list[dict[str, float | bool | str]] = []
    for example in examples:
        prediction = predictor(example["question"])
        expected = example["answer"]
        rows.append(
            {
                "question": example["question"],
                "prediction": prediction,
                "answer": expected,
                "exact_match": exact_match(prediction, expected),
                "token_overlap": token_overlap(prediction, expected),
            }
        )
    return rows
