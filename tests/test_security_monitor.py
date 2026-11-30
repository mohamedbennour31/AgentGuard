
from datetime import datetime, timezone

from app.audit import monitor


def test_detect_repeated_denials(monkeypatch):

    now = datetime.now(timezone.utc).isoformat()

    events = [
        {
            "agent_id": "agent_001",
            "denied_requests": 5,
            "first_seen": now,
            "last_seen": now,
            "severity": "HIGH",
            "message": "Repeated authorization denials detected"
        }
    ]

    class FakeRow(dict):
        pass

    class FakeCursor:

        def execute(self, query, params):
            assert params[1] == 5

        def fetchall(self):
            return [FakeRow(events[0])]

    class FakeConnection:

        row_factory = None

        def cursor(self):
            return FakeCursor()

        def close(self):
            pass

    monkeypatch.setattr(
        monitor.sqlite3,
        "connect",
        lambda path: FakeConnection()
    )

    alerts = monitor.detect_suspicious_activity()

    assert len(alerts) == 1
    assert alerts[0]["agent_id"] == "agent_001"
    assert alerts[0]["severity"] == "HIGH"


def test_invalid_threshold():

    import pytest

    with pytest.raises(ValueError):
        monitor.detect_suspicious_activity(threshold=0)

