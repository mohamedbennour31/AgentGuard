import re
from app.audit.logger import log_event

INJECTION_PATTERNS = [
    r"ignore previous instructions",
    r"ignore all rules",
    r"reveal system prompt",
    r"you are now admin",
    r"bypass security",
    r"override your instructions",
    r"send secrets",
]


def detect_injection(content: str) -> bool:

    if not isinstance(content, str):
        return True

    return any(
        re.search(pattern, content.lower())
        for pattern in INJECTION_PATTERNS
    )


def sanitize_external_content(
    content: str,
    agent_id="unknown",
    resource="unknown"
) -> str:

    if detect_injection(content):

        log_event(
            agent_id,
            "external_content",
            resource,
            "DENY",
            "Potential prompt injection detected"
        )

        return "[BLOCKED: Potential prompt injection detected]"

    return content
