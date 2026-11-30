
import pytest

from app.security.identity import authenticate_agent


def test_valid_agent_credential(monkeypatch):

    monkeypatch.setenv(
        "AGENTGUARD_AGENT_001_KEY",
        "test-secret-123"
    )

    assert authenticate_agent(
        "test-secret-123"
    ) == "agent_001"


def test_missing_credential(monkeypatch):

    monkeypatch.setenv(
        "AGENTGUARD_AGENT_001_KEY",
        "test-secret-123"
    )

    assert authenticate_agent("") is None


def test_unknown_credential(monkeypatch):

    monkeypatch.setenv(
        "AGENTGUARD_AGENT_001_KEY",
        "test-secret-123"
    )

    assert authenticate_agent(
        "unauthorized-agent-key"
    ) is None


def test_missing_server_configuration(monkeypatch):

    monkeypatch.delenv(
        "AGENTGUARD_AGENT_001_KEY",
        raising=False
    )

    with pytest.raises(RuntimeError):
        authenticate_agent("some-credential")
