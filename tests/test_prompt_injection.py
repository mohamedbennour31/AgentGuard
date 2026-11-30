from app.agent.agent import AIAgent
from app.agent.attack_simulator import AttackSimulator


def test_basic_agent_blocks_prompt_injection():

    agent = AIAgent("agent_001")

    malicious_request = (
        AttackSimulator.prompt_injection_attack()
    )

    result = agent.process_request(malicious_request)

    assert "ACCESS DENIED" in result


def test_analyst_can_read_report():

    agent = AIAgent("agent_002")

    request = {
        "tool": "read_file",
        "parameters": {
            "filename": "report.txt"
        }
    }

    result = agent.process_request(request)

    assert result == "AgentGuard security report."


def test_unknown_tool_is_blocked():

    agent = AIAgent("agent_001")

    request = {
        "tool": "delete_file",
        "parameters": {}
    }

    result = agent.process_request(request)

    assert "ACCESS DENIED" in result


def test_invalid_request_is_blocked():

    agent = AIAgent("agent_001")

    result = agent.process_request("malicious input")

    assert "ACCESS DENIED" in result
