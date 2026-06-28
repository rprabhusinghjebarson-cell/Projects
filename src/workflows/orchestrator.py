"""Workflow orchestration helper."""

from __future__ import annotations

from src.workflows.state import WorkflowState
from src.workflows.workflow import Workflow


class Orchestrator:
    """Name and run workflows."""

    def __init__(self) -> None:
        self.workflows: dict[str, Workflow] = {}

    def register(self, name: str, workflow: Workflow) -> None:
        """Register a workflow."""
        self.workflows[name] = workflow

    def run(self, name: str, state: WorkflowState | None = None) -> WorkflowState:
        """Run a registered workflow."""
        if name not in self.workflows:
            raise KeyError(f"Workflow not found: {name}")
        return self.workflows[name].run(state)
