"""
SessionStart hook: Injects Obsidian context at the start of every session.

Outputs:
  - wiki/index.md (full)
  - wiki/overview.md (full)
  - Last 5 entries from Dashboard/Activity Log.md
  - Dashboard/To-Do List.md (full)

This replaces the "rely on Claude to remember to read these" pattern from
obsidian-vault-behavior.md with a deterministic injection. Total payload is
typically ~150-200 lines — small relative to session budget, large impact on
grounding.

Silent failure — never blocks session start.
"""

import re
from pathlib import Path

VAULT = Path(r"C:\Users\<user>\Documents\Obsidian Vault")
INDEX = VAULT / "wiki" / "index.md"
OVERVIEW = VAULT / "wiki" / "overview.md"
ACTIVITY_LOG = VAULT / "Dashboard" / "Activity Log.md"
TODO = VAULT / "Dashboard" / "To-Do List.md"

ACTIVITY_ENTRIES = 5  # number of recent date sections to include


def read_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8").strip()
    except Exception:
        return ""


def recent_activity_entries(content: str, n: int) -> str:
    """Return the first n date sections (## headers) from the activity log."""
    if not content:
        return ""
    lines = content.split("\n")

    sections = []
    current = []
    in_section = False

    for line in lines:
        if re.match(r"^## \d{4}-\d{2}-\d{2}", line):
            if current:
                sections.append("\n".join(current).rstrip())
                if len(sections) >= n:
                    break
            current = [line]
            in_section = True
        elif in_section:
            current.append(line)

    if current and len(sections) < n:
        sections.append("\n".join(current).rstrip())

    return "\n\n".join(sections[:n])


def main():
    parts = []

    index = read_file(INDEX)
    if index:
        parts.append("## Wiki Index\n\n" + index)

    overview = read_file(OVERVIEW)
    if overview:
        parts.append("## Wiki Overview\n\n" + overview)

    log_full = read_file(ACTIVITY_LOG)
    if log_full:
        recent = recent_activity_entries(log_full, ACTIVITY_ENTRIES)
        if recent:
            parts.append(
                f"## Recent Activity (last {ACTIVITY_ENTRIES} days)\n\n" + recent
            )

    todo = read_file(TODO)
    if todo:
        parts.append("## To-Do List\n\n" + todo)

    if parts:
        print("# Obsidian Context (auto-injected at session start)\n")
        print("\n\n---\n\n".join(parts))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
