"""One-off sanitizer. Runs in-place on files in this repo to strip personal info.
Intentionally conservative: edits text replacements only, never deletes content.
After running, manual review is still required for the README and CLAUDE.md.
"""

import re
from pathlib import Path

ROOT = Path(__file__).parent

# (pattern, replacement, is_regex)
REPLACEMENTS = [
    (r"C:\\Users\\jweiy\\Documents\\Obsidian Vault", "${OBSIDIAN_VAULT}", False),
    (r"C:/Users/jweiy/Documents/Obsidian Vault", "${OBSIDIAN_VAULT}", False),
    (r"C:\\Users\\jweiy\\Documents\\Claude-Projects", "${PROJECTS_DIR}", False),
    (r"C:/Users/jweiy/Documents/Claude-Projects", "${PROJECTS_DIR}", False),
    (r"C:\\Users\\jweiy\\.claude", "${CLAUDE_DIR}", False),
    (r"C:/Users/jweiy/.claude", "${CLAUDE_DIR}", False),
    (r"C:\\Users\\jweiy", "${HOME}", False),
    (r"C:/Users/jweiy", "${HOME}", False),
    (r"\bJulian\b", "the user", True),
    (r"\bjweiy\b", "<user>", True),
    (r"\bjweivy\b", "<github-user>", True),
    (r"jweiyeet@gmail\.com", "<user-email>", True),
    # Project-specific names → generic stand-ins so examples still parse
    (r"\bcafedaily\b", "client-site-example", True),
    (r"\bcafe-daily\b", "client-site-example", True),
    (r"\bbrooksparanoia\.live", "example-game.live", True),
    (r"\bBrooks School\b", "<school>", True),
    (r"\bparanoia game tracker\b", "social-game tracker", True),
    (r"\bSnowcap\b", "<vendor>", True),
    (r"\bShawsheen Luncheonette\b", "<example-business>", True),
    (r"\bCRACK'D Kitchen[^.\n]*", "<example-business>", True),
    (r"\bK&K\b", "<vendor>", True),
    (r"\bSchlage\b", "<example>", True),
    (r"\bXBoat\b", "<rowing-system>", True),
    (r"\browing\.ai\b", "<project>", True),
]


def sanitize_file(path: Path) -> bool:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return False
    original = text
    for pat, repl, is_regex in REPLACEMENTS:
        if is_regex:
            text = re.sub(pat, repl, text)
        else:
            text = text.replace(pat, repl)
    if text != original:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def main():
    changed = []
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        if p.name == "sanitize.py":
            continue
        if p.suffix not in {".md", ".py", ".json", ".txt", ".yml", ".yaml", ""}:
            continue
        if sanitize_file(p):
            changed.append(p.relative_to(ROOT))
    print(f"Sanitized {len(changed)} files:")
    for p in changed:
        print(f"  {p}")


if __name__ == "__main__":
    main()
