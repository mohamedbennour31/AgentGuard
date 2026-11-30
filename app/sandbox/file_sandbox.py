
from pathlib import Path


SANDBOX_ROOT = (
    Path(__file__).resolve().parent / "workspace"
).resolve()


def read_sandbox_file(filename):

    if not isinstance(filename, str) or not filename:
        raise PermissionError("Invalid filename")

    requested = Path(filename)

    # Only allow simple filenames
    if requested.name != filename or filename in (".", ".."):
        raise PermissionError("Invalid path")

    target = (SANDBOX_ROOT / filename).resolve()

    # Prevent path traversal and symlink escapes
    if not target.is_relative_to(SANDBOX_ROOT):
        raise PermissionError("Access outside sandbox denied")

    if not target.is_file():
        raise FileNotFoundError("File not found")

    return target.read_text(encoding="utf-8").rstrip("\n")
