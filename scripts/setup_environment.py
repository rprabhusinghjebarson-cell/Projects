"""Create local folders and optional `.env` starter file."""

from __future__ import annotations

import shutil
from pathlib import Path

REQUIRED_DIRS = [
    "assignments",
    "capstone/docs",
    "capstone/notebooks",
    "capstone/src",
    "capstone/tests",
    "configs",
    "datasets/raw",
    "datasets/processed",
    "datasets/sample",
    "datasets/external",
    "docs/syllabus",
    "docs/lecture_notes",
    "docs/references",
    "docs/architecture",
    "docs/diagrams",
    "docs/screenshots",
    "notebooks",
    "outputs/reports",
    "outputs/logs",
    "outputs/images",
    "outputs/exports",
    "projects",
    "prompts/system",
    "prompts/user",
    "prompts/evaluation",
    "prompts/templates",
    "vector_db/chroma",
    "vector_db/faiss",
    "vector_db/embeddings",
]


def main() -> None:
    """Set up the local project workspace."""
    project_root = Path(__file__).resolve().parents[1]

    for directory in REQUIRED_DIRS:
        path = project_root / directory
        path.mkdir(parents=True, exist_ok=True)
        gitkeep = path / ".gitkeep"
        if not gitkeep.exists():
            gitkeep.touch()

    env_example = project_root / ".env.example"
    env_file = project_root / ".env"
    if env_example.exists() and not env_file.exists():
        shutil.copyfile(env_example, env_file)
        print("Created .env from .env.example. Add your real API keys locally.")

    print(f"Workspace ready: {project_root}")


if __name__ == "__main__":
    main()
