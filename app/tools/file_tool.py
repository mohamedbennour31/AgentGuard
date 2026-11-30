from app.sandbox.file_sandbox import read_sandbox_file
from app.security.input_guard import sanitize_external_content


def read_file(filename: str, agent_id="unknown") -> str:

    try:
        content = read_sandbox_file(filename)

        return sanitize_external_content(
            content,
            agent_id=agent_id,
            resource=filename
        )

    except (PermissionError, FileNotFoundError):
        return "ERROR: File access denied or unavailable."
