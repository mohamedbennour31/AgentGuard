import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path(__file__).resolve().parents[1] / "database" / "audit.db"


def log_event(agent_id, tool_name, resource, decision, reason):

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            agent_id TEXT NOT NULL,
            tool_name TEXT NOT NULL,
            resource TEXT,
            decision TEXT NOT NULL,
            reason TEXT
        )
    """)

    cursor.execute("""
        INSERT INTO audit_logs
        (timestamp, agent_id, tool_name, resource, decision, reason)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        datetime.now(timezone.utc).isoformat(),
        agent_id,
        tool_name,
        resource,
        decision,
        reason
    ))

    connection.commit()
    connection.close()


def get_logs():

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM audit_logs ORDER BY id DESC
    """)

    logs = cursor.fetchall()

    connection.close()

    return logs
