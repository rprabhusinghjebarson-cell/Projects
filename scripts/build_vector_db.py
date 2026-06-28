"""Build a small local vector index from processed documents."""

from __future__ import annotations

import json
from pathlib import Path

from src.rag.embeddings import HashEmbeddings
from src.rag.loader import Document
from src.rag.retriever import SimpleRetriever
from src.utils.helpers import write_json


def main() -> None:
    """Build a lightweight searchable index summary.

    The starter version uses deterministic hash embeddings so it works offline.
    Replace `HashEmbeddings` with `SentenceTransformerEmbeddings` when you are
    ready for semantic retrieval.
    """
    project_root = Path(__file__).resolve().parents[1]
    input_path = project_root / "datasets" / "processed" / "documents.jsonl"
    output_path = project_root / "vector_db" / "index_summary.json"

    if not input_path.exists():
        raise SystemExit("Run scripts/ingest_documents.py first.")

    documents: list[Document] = []
    for line in input_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            documents.append(
                Document(text=row["text"], source=row["source"], metadata=row["metadata"])
            )

    retriever = SimpleRetriever(HashEmbeddings())
    retriever.add_documents(documents)

    write_json(
        output_path,
        {
            "documents_indexed": len(documents),
            "embedding_model": "HashEmbeddings",
            "note": "Starter offline index summary. Use Chroma/FAISS for production RAG.",
        },
    )
    print(f"Vector index summary written: {output_path}")


if __name__ == "__main__":
    main()
