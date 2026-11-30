
import sqlite3

from datetime import datetime, timezone, timedelta

from app.audit.logger import DB_PATH


def detect_suspicious_activity(
    threshold=5,
    window_minutes=5
):

    if threshold < 1 or window_minutes < 1:
        raise ValueError("Threshold and window must be positive")

    cutoff = (
        datetime.now(timezone.utc)
        - timedelta(minutes=window_minutes)
    ).isoformat()

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                agent_id,
                COUNT(*) AS denied_requests,
                MIN(timestamp) AS first_seen,
                MAX(timestamp) AS last_seen

            FROM audit_logs

            WHERE decision = 'DENY'
            AND timestamp >= ?

            GROUP BY agent_id

            HAVING COUNT(*) >= ?

            ORDER BY denied_requests DESC
        """, (cutoff, threshold))

        results = cursor.fetchall()

        alerts = []

        for row in results:

            alerts.append({
                "agent_id": row["agent_id"],
                "denied_requests": row["denied_requests"],
                "first_seen": row["first_seen"],
                "last_seen": row["last_seen"],
                "severity": "HIGH",
                "message": (
                    "Repeated authorization denials detected"
                )
            })

        return alerts

    finally:
        connection.close()

