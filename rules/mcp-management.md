# MCP Server Management

## Always Active (User Scope)
- **Context7** — Library/framework docs lookup
- **claude-mem** — Cross-session memory and search
- **Obsidian** — Vault read/write for sessions, wiki, dashboard

## Configured but Disabled by Default

These are installed at user scope but blocked via `deniedMcpServers` in `settings.json` so they don't load in fresh sessions. When a task needs one, IMMEDIATELY tell the user:

> "This task needs the **[MCP name]** MCP which is currently disabled. Remove it from `deniedMcpServers` in `~/.claude/settings.json` (or run `/mcp` and toggle it on), then restart the session."

| MCP | Enable When | How to Enable |
|-----|-------------|---------------|
| GitHub | Reviewing PRs, reading remote issues, complex repo ops. For simple push/pull/clone, use `gh` CLI or `git` directly. | Edit `deniedMcpServers` in `~/.claude/settings.json` → remove `{"serverName": "github"}`, OR use `/mcp` toggle |
| Vercel | Deploying sites, checking build logs | `/mcp` → enable Vercel |
| Gmail | Reading/sending email when `gws gmail` CLI can't do the job | `/mcp` → enable Gmail (rare — `gws` covers most cases) |
| Google Calendar | Multi-step calendar workflows | `/mcp` → enable (rare — `gws calendar` covers most cases) |
| Google Drive | Drive ops beyond `gws drive` capabilities | `/mcp` → enable (rare — `gws drive` covers most cases) |
| Codex | Codex rescue subagent for second-opinion investigations | `/mcp` → enable Codex |
| Supabase | Database work (<project> backend) | `/mcp` → enable Supabase |
| NotebookLM | Multi-step NotebookLM orchestration (research → generate → download) | `/mcp` → enable NotebookLM |

## GitHub MCP Pattern
GitHub MCP is **installed at user scope but listed in `deniedMcpServers`** so it doesn't auto-load. The PAT is stored once at user scope (no need to re-paste per project), and the user flips it on only when actively reviewing PRs or doing heavy issue/repo ops.

For day-to-day push/pull/clone work, prefer `gh` and `git` CLI — they don't need an MCP at all.

## Google Workspace
The `claude.ai Gmail / Google Calendar / Google Drive` MCPs are **deactivated** because the `gws` CLI covers ~95% of needs at lower context cost. Reach for the MCP only when CLI can't do the task (e.g., complex thread parsing, Drive permission introspection).

## Rules
- Never run with more than 5 MCPs active at once
- When adding new MCPs, add deactivated ones to the table above
- If a task clearly requires a deactivated MCP, prompt the user before doing anything else
- The `claude.ai *` connectors are cloud-managed — they cannot be removed via `claude mcp remove`. Toggle them via the in-session `/mcp` command or at claude.ai connector settings
- CLI reference for gws and NotebookLM is in `mcp-reference.md` — read it when a CLI/MCP question arises (not always loaded)
