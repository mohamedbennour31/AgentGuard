
from app.agent.agent import AIAgent


def test_agent_blocks_excessive_requests():

    agent = AIAgent("agent_001")

    results = []

    for _ in range(11):

        result = agent.execute_tool(
            "read_file",
            {"filename": "public.txt"}
        )

        results.append(result)

    assert "ACCESS DENIED: Rate limit exceeded" in results[-1]


def test_agent_allows_requests_within_limit():

    agent = AIAgent("agent_001")

    result = agent.execute_tool(
        "read_file",
        {"filename": "public.txt"}
    )

    assert "Public AgentGuard" in result

