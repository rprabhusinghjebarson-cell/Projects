from src.workflows.state import WorkflowState
from src.workflows.workflow import Workflow


def test_workflow_runs_steps() -> None:
    def step(state: WorkflowState) -> WorkflowState:
        state.outputs["done"] = True
        return state

    result = Workflow([step]).run()

    assert result.outputs["done"] is True
