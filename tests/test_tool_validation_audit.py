
from app.agent.agent import AIAgent
from app.audit.logger import get_logs


def test_invalid_tool_request_is_audited():

    agent = AIAgent("agent_001")

    agent.execute_tool(
        "read_file",
        {
            "filename": "public.txt",
            "admin": True
        }
    )

    logs = get_logs()

    assert any(
        log[2] == "agent_001"
        and log[5] == "DENY"
        and "Unexpected parameters" in str(log[6])
        for log in logs
    )

