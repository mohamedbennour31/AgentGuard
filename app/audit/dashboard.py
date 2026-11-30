
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

import sqlite3
import pandas as pd
import streamlit as st

from app.audit.logger import DB_PATH


# Dashboard configuration
st.set_page_config(
    page_title="AgentGuard Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ AgentGuard Security Dashboard")
st.caption("AI Agent Least-Privilege Monitoring & Security Alerts")


# Load audit records
connection = sqlite3.connect(DB_PATH)

df = pd.read_sql_query(
    "SELECT * FROM audit_logs ORDER BY id DESC",
    connection
)

connection.close()


if df.empty:
    st.warning("No security events recorded yet.")
    st.stop()


# Security statistics
total = len(df)
allowed = len(df[df["decision"] == "ALLOW"])
denied = len(df[df["decision"] == "DENY"])
errors = len(df[df["decision"] == "ERROR"])


# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total)
col2.metric("Allowed Actions", allowed)
col3.metric("Blocked Actions", denied)
col4.metric("Execution Errors", errors)


# Security alerts
st.divider()
st.header("🚨 Security Alerts")

alerts = df[
    df["decision"].isin(["DENY", "ERROR"])
]

if alerts.empty:

    st.success("No security alerts detected.")

else:

    st.warning(
        f"{len(alerts)} security event(s) require attention."
    )

    for _, alert in alerts.head(20).iterrows():

        reason = str(alert["reason"])

        if "Rate limit" in reason:
            st.warning(
                f"⚠️ RATE LIMIT ALERT — "
                f"{alert['agent_id']}: {reason}"
            )

        elif alert["decision"] == "ERROR":
            st.error(
                f"🔴 EXECUTION ERROR — "
                f"{alert['agent_id']}: {reason}"
            )

        else:
            st.error(
                f"🚨 ACCESS DENIED — "
                f"{alert['agent_id']}: {reason}"
            )

        st.caption(
            f"Time: {alert['timestamp']} | "
            f"Tool: {alert['tool_name']} | "
            f"Resource: {alert['resource']}"
        )


# Audit event history
st.divider()
st.subheader("Security Event History")

st.dataframe(
    df,
    use_container_width=True
)


# Authorization statistics
st.subheader("Authorization Decisions")

st.bar_chart(
    df["decision"].value_counts()
)


# Agent activity
st.subheader("Agent Activity")

st.bar_chart(
    df["agent_id"].value_counts()
)


# Manual refresh
if st.button("Refresh Dashboard"):
    st.rerun()

