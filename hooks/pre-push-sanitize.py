"""
Pre-push sanitizer hook for Claude Code.
Runs before any `git push` command. Scans for secrets, .env leaks, and PII.
If CRITICAL issues are found, blocks the push and reports findings.

Hook protocol:
- Reads tool input from stdin as JSON
- Prints JSON to stdout: {"decision": "allow"|"block", "reason": "..."}
- Only activates on `git push` commands; allows everything else through.
"""

import sys
import json
import os
import re
import subprocess


def get_tool_input():
    try:
        data = json.load(sys.stdin)
        return data.get("tool_input", {}).get("command", "")
    except Exception:
        return ""


def is_git_push(command: str) -> bool:
    """Check if this is a git push command."""
    cmd = command.strip()
    return cmd.startswith("git push") or cmd.startswith("git push ")


def find_git_root() -> str | None:
    """Find the git repository root."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return None


def check_env_files(git_root: str) -> list[str]:
    """Check for .env files not in .gitignore."""
    findings = []
    gitignore_path = os.path.join(git_root, ".gitignore")
    gitignore_patterns = set()

    if os.path.exists(gitignore_path):
        with open(gitignore_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    gitignore_patterns.add(line)

    # Check tracked files for .env patterns
    try:
        result = subprocess.run(
            ["git", "ls-files"],
            capture_output=True, text=True, timeout=10, cwd=git_root
        )
        tracked = result.stdout.strip().split("\n") if result.stdout.strip() else []
        for f in tracked:
            basename = os.path.basename(f)
            if basename.startswith(".env") and basename != ".env.example":
                findings.append(f"CRITICAL: Tracked env file: {f}")
    except Exception:
        pass

    # Check staged files
    try:
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            capture_output=True, text=True, timeout=10, cwd=git_root
        )
        staged = result.stdout.strip().split("\n") if result.stdout.strip() else []
        for f in staged:
            basename = os.path.basename(f)
            if basename.startswith(".env") and basename != ".env.example":
                findings.append(f"CRITICAL: Staged env file: {f}")
    except Exception:
        pass

    return findings


def check_secrets_in_staged(git_root: str) -> list[str]:
    """Scan staged/committed files for hardcoded secrets."""
    findings = []

    secret_patterns = [
        (r'sk-[a-zA-Z0-9]{20,}', "OpenAI/Anthropic API key"),
        (r'AKIA[0-9A-Z]{16}', "AWS access key"),
        (r'ghp_[a-zA-Z0-9]{36}', "GitHub personal access token"),
        (r'ghs_[a-zA-Z0-9]{36}', "GitHub secret token"),
        (r'xoxb-[0-9]{10,}', "Slack bot token"),
        (r'sk_live_[a-zA-Z0-9]+', "Stripe live key"),
        (r'sk_test_[a-zA-Z0-9]+', "Stripe test key"),
        (r'-----BEGIN (?:RSA |EC )?PRIVATE KEY-----', "Private key"),
    ]

    try:
        # Get the diff of what's about to be pushed
        result = subprocess.run(
            ["git", "diff", "--cached", "--diff-filter=ACMR", "--name-only"],
            capture_output=True, text=True, timeout=10, cwd=git_root
        )
        staged_files = [f for f in result.stdout.strip().split("\n") if f.strip()]

        # Also check files that differ from remote
        result2 = subprocess.run(
            ["git", "diff", "--name-only", "@{upstream}..HEAD"],
            capture_output=True, text=True, timeout=10, cwd=git_root
        )
        if result2.returncode == 0 and result2.stdout.strip():
            push_files = [f for f in result2.stdout.strip().split("\n") if f.strip()]
        else:
            push_files = staged_files

        # Combine and deduplicate
        files_to_check = list(set(staged_files + push_files))

        # Skip binary and lock files
        skip_extensions = {
            ".lock", ".png", ".jpg", ".jpeg", ".gif", ".ico", ".woff", ".woff2",
            ".ttf", ".eot", ".svg", ".mp4", ".mp3", ".zip", ".tar", ".gz",
            ".pdf", ".exe", ".dll", ".so", ".dylib"
        }

        for filepath in files_to_check:
            if not filepath:
                continue
            ext = os.path.splitext(filepath)[1].lower()
            if ext in skip_extensions:
                continue
            if "node_modules" in filepath or ".git" in filepath:
                continue

            full_path = os.path.join(git_root, filepath)
            if not os.path.isfile(full_path):
                continue

            try:
                with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read(50000)  # First 50KB only

                for pattern, description in secret_patterns:
                    matches = re.findall(pattern, content)
                    if matches:
                        findings.append(
                            f"CRITICAL: {description} found in {filepath}"
                        )
                        break  # One finding per file is enough
            except Exception:
                continue

    except Exception:
        pass

    return findings


def check_pii(git_root: str) -> list[str]:
    """Check for common PII patterns in files being pushed."""
    findings = []

    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", "@{upstream}..HEAD"],
            capture_output=True, text=True, timeout=10, cwd=git_root
        )
        if result.returncode != 0:
            return findings

        files = [f for f in result.stdout.strip().split("\n") if f.strip()]

        username = os.environ.get("USERNAME", os.environ.get("USER", ""))

        for filepath in files:
            if not filepath:
                continue
            if "node_modules" in filepath or ".git" in filepath:
                continue

            full_path = os.path.join(git_root, filepath)
            if not os.path.isfile(full_path):
                continue

            try:
                with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read(50000)

                # Check for Windows paths with username
                if username and f"C:\\Users\\{username}" in content:
                    findings.append(
                        f"WARNING: Windows user path found in {filepath}"
                    )
                if username and f"C:/Users/{username}" in content:
                    findings.append(
                        f"WARNING: Windows user path found in {filepath}"
                    )
            except Exception:
                continue

    except Exception:
        pass

    return findings


def main():
    command = get_tool_input()

    # Only activate on git push commands
    if not is_git_push(command):
        print(json.dumps({"decision": "allow"}))
        return

    git_root = find_git_root()
    if not git_root:
        print(json.dumps({"decision": "allow"}))
        return

    all_findings = []
    all_findings.extend(check_env_files(git_root))
    all_findings.extend(check_secrets_in_staged(git_root))
    all_findings.extend(check_pii(git_root))

    critical = [f for f in all_findings if f.startswith("CRITICAL")]
    warnings = [f for f in all_findings if f.startswith("WARNING")]

    if critical:
        reason = "PUSH BLOCKED — Secrets detected!\n\n"
        reason += "\n".join(critical)
        if warnings:
            reason += "\n\n" + "\n".join(warnings)
        reason += "\n\nFix these issues before pushing. Run /sanitize for a full scan."
        print(json.dumps({"decision": "block", "reason": reason}))
    elif warnings:
        reason = "Pre-push scan found warnings:\n\n"
        reason += "\n".join(warnings)
        reason += "\n\nThese are non-blocking but worth reviewing."
        print(json.dumps({"decision": "allow", "reason": reason}))
    else:
        print(json.dumps({"decision": "allow"}))


if __name__ == "__main__":
    main()
