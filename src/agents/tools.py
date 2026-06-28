"""Tool registry for agent experiments."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(slots=True)
class Tool:
    """Callable tool with metadata."""

    name: str
    description: str
    func: Callable[[str], str]

    def run(self, argument: str) -> str:
        """Execute the tool."""
        return self.func(argument)


class ToolRegistry:
    """Register and retrieve tools by name."""

    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        """Register a tool."""
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool:
        """Return a registered tool."""
        return self._tools[name]

    def list_tools(self) -> list[str]:
        """List tool names."""
        return sorted(self._tools)
