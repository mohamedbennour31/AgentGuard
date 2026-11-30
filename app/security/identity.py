
import os
import hashlib
import hmac

from dotenv import load_dotenv

load_dotenv()


# Server-controlled identity registry.
# Never allow the LLM or user to assign roles.
AGENT_IDENTITIES = {
    "agent_001": {
        "role": "basic",
        "active": True
    },

    "agent_002": {
        "role": "analyst",
        "active": True
    }
}


def authenticate_agent(credential: str):

    if not isinstance(credential, str) or not credential:
        return None

    expected = os.getenv("AGENTGUARD_AGENT_001_KEY")

    if not expected:
        raise RuntimeError(
            "Agent credentials are not configured."
        )

    supplied_hash = hashlib.sha256(
        credential.encode()
    ).digest()

    expected_hash = hashlib.sha256(
        expected.encode()
    ).digest()

    if hmac.compare_digest(supplied_hash, expected_hash):
        identity = get_agent_identity("agent_001")

        if identity and identity["active"]:
            return "agent_001"

    return None


def get_agent_identity(agent_id: str):

    if not isinstance(agent_id, str):
        return None

    identity = AGENT_IDENTITIES.get(agent_id)

    if identity is None or not identity["active"]:
        return None

    return identity.copy()

