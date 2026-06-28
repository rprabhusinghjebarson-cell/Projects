"""Tiny scheduler abstraction for future workflow jobs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ScheduledJob:
    """Scheduled job metadata."""

    name: str
    cron: str
    enabled: bool = True
