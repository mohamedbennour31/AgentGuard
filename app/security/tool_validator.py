
TOOL_SCHEMAS = {
    "read_file": {
        "required": {
            "filename": str
        },
        "optional": {}
    },
    "get_user": {
        "required": {
            "user_id": str
        },
        "optional": {}
    }
}


def validate_tool_request(tool_name, parameters):

    if not isinstance(tool_name, str):
        return False, "Invalid tool name"

    if tool_name not in TOOL_SCHEMAS:
        return False, "Unknown tool"

    if not isinstance(parameters, dict):
        return False, "Parameters must be a dictionary"

    schema = TOOL_SCHEMAS[tool_name]

    required = schema["required"]
    optional = schema["optional"]

    allowed = set(required) | set(optional)

    supplied = set(parameters)

    missing = set(required) - supplied

    unexpected = supplied - allowed

    if missing:
        return False, "Missing required parameters"

    if unexpected:
        return False, "Unexpected parameters"

    for name, expected_type in {
        **required,
        **optional
    }.items():

        if name in parameters:

            value = parameters[name]

            if not isinstance(value, expected_type):
                return False, f"Invalid parameter type: {name}"

            if not value.strip():
                return False, f"Empty parameter: {name}"

    return True, "Parameters valid"

