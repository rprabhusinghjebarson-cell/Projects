"""Download or warm up local models used by the course workspace."""

from __future__ import annotations

import os


def main() -> None:
    """Download the configured sentence-transformers embedding model."""
    model_name = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise SystemExit("Install sentence-transformers before downloading models.") from exc

    SentenceTransformer(model_name)
    print(f"Model ready: {model_name}")


if __name__ == "__main__":
    main()
