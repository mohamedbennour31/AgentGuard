from app.agent.agent import AIAgent
from app.audit.logger import get_logs


def test_denied_action_is_logged():

    agent = AIAgent("agent_001")

    request = {
        "tool": "read_file",
        "parameters": {
            "filename": "report.txt"
        }
    }

    result = agent.process_request(request)

    assert "ACCESS DENIED" in result

    logs = get_logs()

    assert logs[0][2] == "agent_001"
    assert logs[0][5] == "DENY"


def test_allowed_action_is_logged():

    agent = AIAgent("agent_001")

    request = {
        "tool": "read_file",
        "parameters": {
            "filename": "public.txt"
        }
    }

    agent.process_request(request)

    logs = get_logs()

    assert logs[0][5] == "ALLOW"
