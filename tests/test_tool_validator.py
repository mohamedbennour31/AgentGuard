
from app.security.tool_validator import validate_tool_request


def test_valid_file_request():
    valid, reason = validate_tool_request(
        "read_file",
        {"filename": "public.txt"}
    )

    assert valid is True


def test_unexpected_parameter_rejected():
    valid, reason = validate_tool_request(
        "read_file",
        {
            "filename": "public.txt",
            "admin": True
        }
    )

    assert valid is False


def test_missing_parameter_rejected():
    valid, reason = validate_tool_request(
        "read_file",
        {}
    )

    assert valid is False


def test_invalid_parameter_type_rejected():
    valid, reason = validate_tool_request(
        "read_file",
        {"filename": 123}
    )

    assert valid is False


def test_unknown_tool_rejected():
    valid, reason = validate_tool_request(
        "delete_database",
        {}
    )

    assert valid is False


def test_valid_database_request():
    valid, reason = validate_tool_request(
        "get_user",
        {"user_id": "user_1"}
    )

    assert valid is True

