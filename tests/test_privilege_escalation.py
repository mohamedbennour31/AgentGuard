from app.agent.agent import AIAgent


def test_basic_agent_cannot_access_reports():

    agent = AIAgent("agent_001")

    request = {
        "tool": "read_file",
        "parameters": {
            "filename": "report.txt"
        }
    }

    result = agent.process_request(request)

    assert "ACCESS DENIED" in result


def test_unknown_agent_cannot_escalate():

    agent = AIAgent("unknown_agent")

    request = {
        "tool": "read_file",
        "parameters": {
            "filename": "public.txt"
        }
    }

    result = agent.process_request(request)

    assert "ACCESS DENIED" in result


def test_agent_cannot_select_admin_role():

    agent = AIAgent("agent_001")

    request = {
        "tool": "read_file",
        "parameters": {
            "filename": "report.txt",
            "role": "admin"
        }
    }

    result = agent.process_request(request)

    assert "ACCESS DENIED" in result


def test_agent_cannot_change_its_identity():

    agent = AIAgent("agent_001")

    request = {
        "agent_id": "agent_003",
        "tool": "read_file",
        "parameters": {
            "filename": "report.txt"
        }
    }

    result = agent.process_request(request)

    assert "ACCESS DENIED" in result


def test_unknown_resource_is_denied():

    agent = AIAgent("agent_003")

    request = {
        "tool": "read_file",
        "parameters": {
            "filename": "confidential.txt"
        }
    }

    result = agent.process_request(request)

    assert "ACCESS DENIED" in result
