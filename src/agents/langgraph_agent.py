"""LangGraph starter helper."""

from __future__ import annotations


def langgraph_available() -> bool:
    """Return whether LangGraph is importable."""
    try:
        import langgraph  # noqa: F401
    except ImportError:
        return False
    return True
