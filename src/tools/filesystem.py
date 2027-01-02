from pathlib import Path

WORKSPACE = Path("Workspace").resolve()

def create_directory(name: str) -> str:
    """
    Create a directory inside the agent workspace.

    Args:
        name: Name of the directory to create.
    """

    if not name or name in {".", ".."}:
        return "Invalid directory name."
    if "/" in name or "\\" in name:
        return "Only directory names are allowed, not paths."