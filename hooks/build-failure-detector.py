"""
Post-tool hook that detects build command failures.
When a build/dev command fails, reminds Claude to use /build-resolver.

Hook protocol:
- Reads tool result from stdin as JSON
- Prints a message to stdout if a build failure is detected
- Only activates on build-related commands that exited with errors.
"""

import sys
import json

BUILD_COMMANDS = [
    "npm run build",
    "npm run dev",
    "npx next build",
    "npx next dev",
    "npx astro build",
    "npx astro dev",
    "npx vite build",
    "npx vite dev",
    "pnpm build",
    "pnpm dev",
    "yarn build",
    "yarn dev",
    "tsc",
    "npx tsc",
]


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return

    command = data.get("tool_input", {}).get("command", "")
    exit_code = data.get("tool_result", {}).get("exitCode")
    stdout = data.get("tool_result", {}).get("stdout", "")
    stderr = data.get("tool_result", {}).get("stderr", "")

    # Only check build-related commands
    is_build = any(command.strip().startswith(bc) for bc in BUILD_COMMANDS)
    if not is_build:
        return

    # Only trigger on failure
    if exit_code is None or exit_code == 0:
        return

    output = (stdout + stderr).lower()

    # Check for common build error signals
    error_signals = [
        "error", "failed", "cannot find module", "module not found",
        "syntaxerror", "typeerror", "eresolve", "enoent",
        "build failed", "compilation failed", "exit code 1"
    ]

    has_error = any(signal in output for signal in error_signals)

    if has_error:
        print(
            "Build failure detected. "
            "Consider using /build-resolver for structured diagnosis and fix."
        )


if __name__ == "__main__":
    main()
