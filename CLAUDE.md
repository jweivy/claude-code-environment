# CLAUDE.md — System Instructions

@AGENTS.md

**Always review your work before responding** — re-read files you edited, verify commands succeeded, and sanity-check claims against actual state before reporting back.

## Environment
- On Windows, prefer PowerShell for file operations. Watch for EPERM/file lock issues — check for open processes before file ops.
- Desktop path may be `${HOME}/OneDrive/Desktop` if OneDrive is enabled, not `${HOME}/Desktop`.

## Workflow

### Workflow Order
For non-trivial tasks: brainstorm (`/superpowers:brainstorming`) → plan (`/superpowers:writing-plans`) → build → review (`/superpowers:requesting-code-review`). Always start new projects with brainstorming and planning before touching code.

### Git Workflow

- Confirm branch before changes. Feature branches for experiments.
- Commit after meaningful milestones. Create `*.bak` before improvement cycles.
- Push only with explicit approval.

### Design Approach

- **Always use `/ui-ux-pro-max`**: Invoke the UI/UX Pro Max skill for ALL front-end design work — components, pages, layouts, color palettes, typography, responsive design, design system decisions.
- **Ask about vibe first**: aesthetic decisions warrant a quick check-in.
- **Editorial typography**: Serif display font + clean sans-serif body. Big bold headings, generous whitespace.

## Obsidian Knowledge Vault

Vault location is set via the `OBSIDIAN_VAULT` env var. Behavioral rules (auto-logging, session-start context injection) in `rules/obsidian-vault-behavior.md`. Vault operations in `rules/obsidian-vault-operations.md`.

## Self-Improvement Protocol

After every project or major milestone, update this CLAUDE.md and rule files with new workflow patterns, technical gotchas, preferences, and tool usage patterns. Keep everything practical and actionable. Don't bloat CLAUDE.md.

## Additional Rules

Detailed rules in `rules/` (loaded automatically). See individual files for MCP management, mobile gotchas, project standards, and Obsidian conventions.
