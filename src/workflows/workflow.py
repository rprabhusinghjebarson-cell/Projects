"""Simple sequential workflow runner."""

from __future__ import annotations

from collections.abc import Callable

from src.workflows.state import WorkflowState

Step = Callable[[WorkflowState], WorkflowState]


class Workflow:
    """Run steps sequentially over a shared state object."""

    def __init__(self, steps: list[Step] | None = None) -> None:
        self.steps = steps or []

    def add_step(self, step: Step) -> None:
        """Add a workflow step."""
        self.steps.append(step)

    def run(self, state: WorkflowState | None = None) -> WorkflowState:
        """Run all steps."""
        current_state = state or WorkflowState()
        for step in self.steps:
            current_state = step(current_state)
        return current_state
