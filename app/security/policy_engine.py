
from app.security.identity import get_agent_identity
from app.security.abac import evaluate_abac
from app.audit.logger import log_event


def authorize(agent_id, tool_name, parameters):

    resource = None

    try:
        identity = get_agent_identity(agent_id)

        if identity is None:
            decision = (False, "Unknown agent identity")

        elif tool_name != "read_file":
            decision = (False, "Unknown or unauthorized tool")

        elif not isinstance(parameters, dict):
            decision = (False, "Invalid parameters")

        else:
            resource = parameters.get("filename")

            if not isinstance(resource, str) or not resource:
                decision = (False, "Invalid resource")
            else:
                decision = evaluate_abac(
                    identity=identity,
                    action="read",
                    resource=resource,
                    context={"environment": "local"}
                )

    except Exception:
        # Fail closed if authorization cannot be evaluated.
        decision = (False, "Authorization evaluation failed")

    allowed, reason = decision

    log_event(
        agent_id=agent_id,
        tool_name=tool_name,
        resource=resource,
        decision="ALLOW" if allowed else "DENY",
        reason=reason
    )

    return allowed, reason

