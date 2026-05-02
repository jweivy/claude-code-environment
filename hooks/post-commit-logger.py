"""
PostToolUse hook for Bash commands.
After a successful git commit, reminds Claude to log the work to the Activity Log.

Hook protocol:
- Reads tool result from stdin as JSON
- Prints a message to stdout if a successful commit is detected
- Uses a marker file with 20-minute cooldown to avoid repeated reminders
  across multiple commits in the same session.
"""

import sys
import json
import os
import re
import subprocess
import time
from pathlib import Path

ACTIVITY_LOG = r"C:\Users\<user>\Documents\Obsidian Vault\Dashboard\Activity Log.md"
MARKER = Path.home() / ".claude-last-commit-log-reminder"
COOLDOWN_SECONDS = 1200  # 20 minutes


def get_project_name():
    """Extract project name from git repo root or remote URL."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        if result.returncode == 0 and result.stdout.strip():
            return Path(result.stdout.strip()).name
    except Exception:
        pass
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    command = data.get("tool_input", {}).get("command", "")

    # Only trigger on git commit commands
    if not re.search(r"\bgit\s+commit\b", command):
        return

    exit_code = data.get("tool_result", {}).get("exitCode")
    stdout = data.get("tool_result", {}).get("stdout", "")
    stderr = data.get("tool_result", {}).get("stderr", "")
    output = stdout + stderr

    # Only trigger if the commit succeeded (contains [branch hash] pattern)
    if exit_code != 0:
        return
    if not re.search(r"\[\S+\s+[a-f0-9]{7,}\]", output):
        return

    # Cooldown — don't remind more than once per 20 minutes
    if MARKER.exists():
        try:
            age = time.time() - MARKER.stat().st_mtime
            if age < COOLDOWN_SECONDS:
                return
        except Exception:
            pass

    # Touch marker to start cooldown
    MARKER.touch()

    # Gather context
    branch_match = re.search(r"\[(\S+)\s+[a-f0-9]+\]", output)
    branch = branch_match.group(1) if branch_match else "unknown"
    project = get_project_name() or "unknown project"

    print(
        f"AUTO-LOG: Commit on '{branch}' in [{project}]. "
        f"Append a brief entry to Activity Log ({ACTIVITY_LOG}) "
        "— date header, 3-4 bullets of what was accomplished, "
        "session note link if one exists. Skip if already logged this session."
    )


if __name__ == "__main__":
    main()
