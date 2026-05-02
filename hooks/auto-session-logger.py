"""
Stop hook: Auto-session logger.
Writes a minimal Activity Log entry from git state when /log-work wasn't invoked.

- Fires at session end (Stop hook)
- Dedup: skips if same project+branch combo already auto-logged today
- Appends under existing date header if today's header exists (multi-project days)
- Creates new date header if none exists for today
- Silent failure — never blocks session exit
"""

import subprocess
import datetime
import re
from pathlib import Path

ACTIVITY_LOG = Path(
    r"C:\Users\<user>\Documents\Obsidian Vault\Dashboard\Activity Log.md"
)
MAX_COMMITS = 5


def run(cmd):
    """Run a command, return stdout or None on failure."""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        return result.stdout.strip() if result.returncode == 0 else None
    except Exception:
        return None


def get_project_name():
    result = run(["git", "rev-parse", "--show-toplevel"])
    return Path(result).name if result else None


def get_branch():
    return run(["git", "rev-parse", "--abbrev-ref", "HEAD"])


def get_todays_commits():
    output = run(["git", "log", "--since=midnight", "--oneline", "--no-merges"])
    if not output:
        return []
    return [line for line in output.split("\n") if line.strip()]


def get_modified_file_count():
    count = 0
    for cmd in [
        ["git", "diff", "--name-only"],
        ["git", "diff", "--staged", "--name-only"],
    ]:
        output = run(cmd)
        if output:
            count += len([f for f in output.split("\n") if f.strip()])
    return count


def build_entry(project, branch, commits, modified_count):
    """Build the auto-log bullet block (no date header)."""
    lines = [f"- **[Auto-log]** Worked on {project} (`{branch}`)"]

    for commit in commits[:MAX_COMMITS]:
        parts = commit.split(" ", 1)
        msg = parts[1] if len(parts) > 1 else commit
        lines.append(f"- {msg}")

    if len(commits) > MAX_COMMITS:
        remaining = len(commits) - MAX_COMMITS
        lines.append(f"- ...and {remaining} more commit(s)")

    if modified_count > 0:
        lines.append(f"- {modified_count} file(s) modified")

    return "\n".join(lines)


def find_today_header_range(lines, date_header):
    """Find the line index of today's date header and the end of its section.

    Returns (header_index, section_end_index) or (None, None) if not found.
    section_end_index points to the line BEFORE the next ## header (or end of file).
    """
    header_idx = None
    for i, line in enumerate(lines):
        if line.strip() == date_header:
            header_idx = i
            break

    if header_idx is None:
        return None, None

    # Find end of this date's section (next ## header or end of file)
    section_end = len(lines)
    for i in range(header_idx + 1, len(lines)):
        if lines[i].startswith("## "):
            section_end = i
            break

    # Trim trailing blank lines within the section
    while section_end > header_idx + 1 and not lines[section_end - 1].strip():
        section_end -= 1

    return header_idx, section_end


def already_logged(lines, header_idx, section_end, project, branch):
    """Check if this project+branch combo is already auto-logged under today's header."""
    marker = f"**[Auto-log]** Worked on {project} (`{branch}`)"
    for i in range(header_idx, section_end):
        if marker in lines[i]:
            return True
    return False


def find_insert_position(lines):
    """Find where new date headers should be inserted (after '# Activity Log' heading)."""
    for i, line in enumerate(lines):
        if line.strip() == "# Activity Log":
            return i + 1
    return None


def main():
    today = datetime.date.today().isoformat()
    date_header = f"## {today}"

    # Must be in a git repo
    if run(["git", "rev-parse", "--git-dir"]) is None:
        return

    project = get_project_name()
    branch = get_branch()
    if not project or not branch:
        return

    commits = get_todays_commits()
    modified_count = get_modified_file_count()

    # Nothing to log
    if not commits and modified_count == 0:
        return

    # Read Activity Log
    if not ACTIVITY_LOG.exists():
        return
    content = ACTIVITY_LOG.read_text(encoding="utf-8")
    lines = content.split("\n")

    entry_block = build_entry(project, branch, commits, modified_count)

    header_idx, section_end = find_today_header_range(lines, date_header)

    if header_idx is not None:
        # Today's header exists — check if this project+branch already logged
        if already_logged(lines, header_idx, section_end, project, branch):
            return  # Already logged this project+branch today

        # Append under existing date header (after last content line in section)
        insert_at = section_end
        lines.insert(insert_at, "")
        lines.insert(insert_at + 1, entry_block)
    else:
        # No header for today — create new entry at top
        insert_pos = find_insert_position(lines)
        if insert_pos is None:
            return  # Malformed file

        new_entry = f"\n{date_header}\n{entry_block}\n"
        lines.insert(insert_pos, new_entry)

    ACTIVITY_LOG.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass  # Never fail, never block session exit
