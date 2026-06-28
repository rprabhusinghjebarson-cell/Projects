from src.evaluation.metrics import exact_match, token_overlap


def test_exact_match_ignores_case_and_whitespace() -> None:
    assert exact_match(" Agentic AI ", "agentic ai")


def test_token_overlap() -> None:
    assert token_overlap("agentic systems use tools", "systems use tools") == 1.0
