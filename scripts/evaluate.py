"""Run a tiny evaluation example."""

from __future__ import annotations

from src.evaluation.evaluator import evaluate_qa


def main() -> None:
    """Evaluate a baseline predictor."""
    examples = [
        {"question": "What is RAG?", "answer": "retrieval augmented generation"},
        {"question": "What stores embeddings?", "answer": "vector database"},
    ]

    def baseline(question: str) -> str:
        return "retrieval augmented generation" if "RAG" in question else "vector database"

    for row in evaluate_qa(examples, baseline):
        print(row)


if __name__ == "__main__":
    main()
