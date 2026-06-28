"""Run a local no-API demo agent."""

from __future__ import annotations

from src.agents.basic_agent import BasicAgent


def main() -> None:
    """Run the demo agent."""
    agent = BasicAgent()
    print(agent.run("Hello! I am ready to build my IITM capstone."))


if __name__ == "__main__":
    main()
