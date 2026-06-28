"""CrewAI placeholder utilities."""

from __future__ import annotations


def crewai_available() -> bool:
    """Return whether CrewAI is importable."""
    try:
        import crewai  # noqa: F401
    except ImportError:
        return False
    return True
