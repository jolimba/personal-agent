from pathlib import Path

WORKSPACE = Path("Workspace").resolve()


def create_directory(name: str) -> str:
    """Create a directory inside the agent workspace."""

    if not name or name in {".", ".."}:
        return "Invalid directory name."

    if "/" in name or "\\" in name:
        return "Only directory names are allowed, not paths."

    try:
        WORKSPACE.mkdir(parents=True, exist_ok=True)

        directory = WORKSPACE / name

        if directory.exists():
            if directory.is_dir():
                return f"Directory '{name}' already exists."
            return f"'{name}' exists but is not a directory."

        directory.mkdir()

        return f"Directory '{name}' created successfully."

    except PermissionError:
        return "Permission denied while creating the directory."
    except OSError as error:
        return f"Error creating directory: {error}"