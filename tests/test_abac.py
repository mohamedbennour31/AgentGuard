
from app.security.abac import evaluate_abac


BASIC = {
    "role": "basic",
    "active": True
}

ANALYST = {
    "role": "analyst",
    "active": True
}


def test_basic_can_read_public():

    allowed, _ = evaluate_abac(
        BASIC, "read", "public.txt"
    )

    assert allowed is True


def test_basic_cannot_read_confidential():

    allowed, _ = evaluate_abac(
        BASIC, "read", "report.txt"
    )

    assert allowed is False


def test_analyst_can_read_confidential():

    allowed, _ = evaluate_abac(
        ANALYST, "read", "report.txt"
    )

    assert allowed is True


def test_write_action_is_denied():

    allowed, _ = evaluate_abac(
        ANALYST, "write", "report.txt"
    )

    assert allowed is False


def test_unknown_resource_is_denied():

    allowed, _ = evaluate_abac(
        ANALYST, "read", "secret.txt"
    )

    assert allowed is False


def test_remote_environment_is_denied():

    allowed, _ = evaluate_abac(
        ANALYST,
        "read",
        "report.txt",
        {"environment": "remote"}
    )

    assert allowed is False


def test_inactive_agent_is_denied():

    inactive = {
        "role": "analyst",
        "active": False
    }

    allowed, _ = evaluate_abac(
        inactive, "read", "report.txt"
    )

    assert allowed is False
