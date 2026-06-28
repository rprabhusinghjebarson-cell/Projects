"""Document loading utilities for local RAG experiments."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(slots=True)
class Document:
    """Simple text document container."""

    text: str
    source: str
    metadata: dict[str, str] = field(default_factory=dict)


def load_text_documents(
    root: str | Path, suffixes: tuple[str, ...] = (".txt", ".md")
) -> list[Document]:
    """Load text-like files recursively from a directory."""
    root_path = Path(root)
    if not root_path.exists():
        return []

    documents: list[Document] = []
    for path in root_path.rglob("*"):
        if path.is_file() and path.suffix.lower() in suffixes:
            documents.append(
                Document(
                    text=path.read_text(encoding="utf-8", errors="ignore"),
                    source=str(path),
                    metadata={"suffix": path.suffix.lower()},
                )
            )
    return documents
