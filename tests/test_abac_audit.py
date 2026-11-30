
import sqlite3

from app.security.policy_engine import authorize
from app.audit.logger import DB_PATH


def test_abac_denial_is_logged():

    authorize(
        "agent_001",
        "read_file",
        {"filename": "report.txt"}
    )

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT decision, agent_id, resource
        FROM audit_logs
        ORDER BY id DESC LIMIT 1
    """)

    result = cursor.fetchone()
    connection.close()

    assert result == (
        "DENY",
        "agent_001",
        "report.txt"
    )


def test_abac_allow_is_logged():

    authorize(
        "agent_002",
        "read_file",
        {"filename": "report.txt"}
    )

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT decision, agent_id, resource
        FROM audit_logs
        ORDER BY id DESC LIMIT 1
    """)

    result = cursor.fetchone()
    connection.close()

    assert result == (
        "ALLOW",
        "agent_002",
        "report.txt"
    )

