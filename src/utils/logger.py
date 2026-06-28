"""Logging setup for scripts and apps."""

from __future__ import annotations

import logging
import os


def get_logger(name: str = "iitm_agentic_ai") -> logging.Logger:
    """Return a configured logger."""
    level_name = os.getenv("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    return logging.getLogger(name)
