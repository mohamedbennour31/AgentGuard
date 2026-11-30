
from app.security.policy_engine import authorize


def test_basic_can_read_public():

    allowed, _ = authorize(
        "agent_001",
        "read_file",
        {"filename": "public.txt"}
    )

    assert allowed is True


def test_basic_cannot_read_report():

    allowed, _ = authorize(
        "agent_001",
        "read_file",
        {"filename": "report.txt"}
    )

    assert allowed is False


def test_analyst_can_read_report():

    allowed, _ = authorize(
        "agent_002",
        "read_file",
        {"filename": "report.txt"}
    )

    assert allowed is True


def test_unknown_agent_is_denied():

    allowed, _ = authorize(
        "unknown_agent",
        "read_file",
        {"filename": "public.txt"}
    )

    assert allowed is False


def test_unknown_tool_is_denied():

    allowed, _ = authorize(
        "agent_002",
        "delete_file",
        {"filename": "report.txt"}
    )

    assert allowed is False


def test_invalid_parameters_are_denied():

    allowed, _ = authorize(
        "agent_002",
        "read_file",
        None
    )

    assert allowed is False
