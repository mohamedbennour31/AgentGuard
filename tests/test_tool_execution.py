
from app.agent.agent import AIAgent


def test_agent_rejects_unexpected_parameters():

    agent = AIAgent("agent_001")

    result = agent.execute_tool(
        "read_file",
        {
            "filename": "public.txt",
            "admin": True
        }
    )

    assert "ACCESS DENIED" in result


def test_agent_rejects_missing_parameters():

    agent = AIAgent("agent_001")

    result = agent.execute_tool(
        "read_file",
        {}
    )

    assert "ACCESS DENIED" in result


def test_agent_rejects_invalid_parameter_types():

    agent = AIAgent("agent_001")

    result = agent.execute_tool(
        "read_file",
        {"filename": 123}
    )

    assert "ACCESS DENIED" in result


def test_agent_rejects_unknown_tools():

    agent = AIAgent("agent_001")

    result = agent.execute_tool(
        "delete_database",
        {}
    )

    assert "ACCESS DENIED" in result


def test_agent_accepts_valid_public_file_request():

    agent = AIAgent("agent_001")

    result = agent.execute_tool(
        "read_file",
        {"filename": "public.txt"}
    )

    assert "Public AgentGuard" in result

