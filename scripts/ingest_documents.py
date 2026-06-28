"""Ingest text documents into a JSONL file for RAG experiments."""

from __future__ import annotations

import json
from pathlib import Path

from src.rag.loader import load_text_documents
from src.rag.splitter import split_documents


def main() -> None:
    """Read files from docs/ and datasets/raw/, then write processed chunks."""
    project_root = Path(__file__).resolve().parents[1]
    sources = [project_root / "docs", project_root / "datasets" / "raw"]
    output_path = project_root / "datasets" / "processed" / "documents.jsonl"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    documents = []
    for source in sources:
        documents.extend(load_text_documents(source))

    chunks = split_documents(documents)
    with output_path.open("w", encoding="utf-8") as file:
        for chunk in chunks:
            file.write(
                json.dumps(
                    {"text": chunk.text, "source": chunk.source, "metadata": chunk.metadata},
                    ensure_ascii=False,
                )
                + "\n"
            )

    print(f"Ingested {len(documents)} documents into {len(chunks)} chunks: {output_path}")


if __name__ == "__main__":
    main()
