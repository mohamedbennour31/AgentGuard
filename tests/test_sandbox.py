
import pytest

from app.sandbox.file_sandbox import read_sandbox_file


def test_read_public_file():

    content = read_sandbox_file("public.txt")

    assert "Public AgentGuard" in content


def test_read_report_file():

    content = read_sandbox_file("report.txt")

    assert "AgentGuard security report." in content


def test_path_traversal_blocked():

    with pytest.raises(PermissionError):
        read_sandbox_file("../identity.py")


def test_absolute_path_blocked():

    with pytest.raises(PermissionError):
        read_sandbox_file("/etc/passwd")


def test_unknown_file():

    with pytest.raises(FileNotFoundError):
        read_sandbox_file("missing.txt")
