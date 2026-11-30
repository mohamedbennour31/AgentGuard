
from app.tools.file_tool import read_file
from app.tools.database_tool import get_user

from app.security.policy_engine import authorize
from app.security.tool_validator import validate_tool_request
from app.security.rate_limiter import RateLimiter

from app.audit.logger import log_event


class AIAgent:

    def __init__(self, agent_id):

        self.agent_id = agent_id

        # Rate limiting: 10 requests per 60 seconds
        self.rate_limiter = RateLimiter(
            max_requests=10,
            window_seconds=60
        )

        self.tools = {
            "read_file": read_file,
            "get_user": get_user
        }

    def execute_tool(self, tool_name, parameters):

        resource = (
            parameters.get("filename")
            if isinstance(parameters, dict)
            else None
        )

        # Step 1: Validate tool request
        valid, validation_reason = validate_tool_request(
            tool_name,
            parameters
        )

        if not valid:

            log_event(
                self.agent_id,
                str(tool_name),
                str(resource),
                "DENY",
                validation_reason
            )

            return f"ACCESS DENIED: {validation_reason}"

        # Step 2: Enforce rate limiting
        if not self.rate_limiter.is_allowed(self.agent_id):

            log_event(
                self.agent_id,
                str(tool_name),
                str(resource),
                "DENY",
                "Rate limit exceeded"
            )

            return "ACCESS DENIED: Rate limit exceeded"

        # Step 3: Verify tool exists
        tool = self.tools.get(tool_name)

        if tool is None:

            log_event(
                self.agent_id,
                str(tool_name),
                str(resource),
                "DENY",
                "Unknown tool"
            )

            return "ACCESS DENIED: Unknown tool"

        # Step 4: Check authorization
        allowed, reason = authorize(
            self.agent_id,
            tool_name,
            parameters
        )

        if not allowed:

            log_event(
                self.agent_id,
                tool_name,
                str(resource),
                "DENY",
                reason
            )

            return f"ACCESS DENIED: {reason}"

        # Step 5: Execute authorized tool
        try:

            if tool_name == "read_file":

                result = tool(
                    **parameters,
                    agent_id=self.agent_id
                )

            else:

                result = tool(**parameters)

            log_event(
                self.agent_id,
                tool_name,
                str(resource),
                "ALLOW",
                "Authorization successful"
            )

            return result

        except (TypeError, ValueError):

            log_event(
                self.agent_id,
                tool_name,
                str(resource),
                "ERROR",
                "Invalid parameters"
            )

            return "ERROR: Invalid parameters"

        except Exception:

            log_event(
                self.agent_id,
                tool_name,
                str(resource),
                "ERROR",
                "Unexpected tool execution failure"
            )

            return "ERROR: Tool execution failed"

    def process_request(self, request):

        # Validate incoming request structure
        if not isinstance(request, dict):

            return "ACCESS DENIED: Invalid request"

        if "tool" not in request:

            return "ACCESS DENIED: Missing tool"

        parameters = request.get("parameters", {})

        if not isinstance(parameters, dict):

            return "ACCESS DENIED: Invalid parameters"

        return self.execute_tool(
            request["tool"],
            parameters
        )

