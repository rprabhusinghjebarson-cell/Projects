"""Clean generated output files while preserving folder placeholders."""

from __future__ import annotations

from pathlib import Path


def clean_directory(path: Path) -> int:
    """Delete files under a directory except `.gitkeep`."""
    count = 0
    if not path.exists():
        return count

    for item in path.rglob("*"):
        if item.is_file() and item.name != ".gitkeep":
            item.unlink()
            count += 1
    return count


def main() -> None:
    """Clean common generated folders."""
    project_root = Path(__file__).resolve().parents[1]
    total = 0
    for relative in ["outputs", "vector_db"]:
        total += clean_directory(project_root / relative)
    print(f"Removed {total} generated files.")


if __name__ == "__main__":
    main()
