from src.agents.basic_agent import BasicAgent


def test_basic_agent_returns_demo_response() -> None:
    agent = BasicAgent()

    response = agent.run("hello")

    assert "hello" in response
    assert len(agent.memory.messages) == 2
