
from app.security.identity import (
    authenticate_agent,
    get_agent_identity
)


def test_agent_identity_exists():

    identity = get_agent_identity("agent_001")

    assert identity is not None
    assert identity["role"] == "basic"


def test_unknown_agent():

    assert get_agent_identity("unknown") is None


def test_agent_identity_cannot_be_modified():

    identity = get_agent_identity("agent_001")
    identity["role"] = "admin"

    assert get_agent_identity("agent_001")["role"] == "basic"


def test_inactive_agent(monkeypatch):

    from app.security.identity import AGENT_IDENTITIES

    monkeypatch.setitem(
        AGENT_IDENTITIES["agent_001"],
        "active",
        False
    )

    assert get_agent_identity("agent_001") is None
