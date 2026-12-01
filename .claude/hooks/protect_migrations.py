"""PreToolUse hook: refuse any edit to a migration that is already in a v* tag.

Reads the hook input (JSON) on stdin. Exit code 2 blocks the tool call and
sends the message on stderr back to the agent.
"""

import json
import subprocess
import sys
from pathlib import Path


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def main():
    data = json.load(sys.stdin)
    file_path = (data.get("tool_input") or {}).get("file_path", "")
    path = Path(file_path)
    if (
        path.parent.name != "migrations"
        or path.suffix != ".py"
        or path.name == "__init__.py"
    ):
        return 0

    root = git("rev-parse", "--show-toplevel").stdout.strip()
    if not root:
        return 0
    relative = path.resolve().relative_to(Path(root).resolve()).as_posix()

    for tag in git("tag", "--list", "v*").stdout.split():
        if git("cat-file", "-e", f"{tag}:{relative}").returncode == 0:
            print(
                f"Refused: {relative} is part of tag {tag}. "
                "A shipped migration is never modified (CLAUDE.md; assignment 2, section 4). "
                "Write a new migration instead.",
                file=sys.stderr,
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
