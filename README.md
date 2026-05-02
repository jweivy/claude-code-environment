# Claude Code Environment

A long-term-memory layer and automation system built on top of [Claude Code](https://docs.claude.com/en/docs/claude-code/overview). It gives Claude persistent project context across sessions, an automatically maintained knowledge graph, and a curated skill library — all through the same `~/.claude/` config surface that Claude Code already exposes.

I built this for myself because I kept losing context between sessions: every conversation started from zero, every project re-explained from scratch, every workflow preference re-typed. This repo is the system that fixed that.

```
┌─────────────────────────────────────────────────────────────┐
│                       Claude Code session                   │
│                                                             │
│  ┌──────────┐   ┌──────────────┐   ┌────────────────────┐   │
│  │  rules/  │   │   skills/    │   │      hooks/        │   │
│  │ (always) │   │ (on demand)  │   │ (event-triggered)  │   │
│  └────┬─────┘   └──────┬───────┘   └─────────┬──────────┘   │
│       │                │                     │              │
│       └────────────────┴─────────────────────┘              │
│                          │                                  │
│                          ▼                                  │
│            ┌─────────────────────────────┐                  │
│            │       Obsidian Vault        │                  │
│            │  wiki/  Sessions/  Daily/   │                  │
│            └─────────────────────────────┘                  │
└─────────────────────────────────────────────────────────────┘
```

## What it does

**Three layers, one outcome — Claude shows up to every session already oriented:**

1. **Hooks** wire Claude Code's lifecycle events to a local Obsidian vault. Every session starts with the wiki index, recent activity, and the to-do list auto-injected. Every session ends by appending an entry to an activity log. Every commit gets logged. A pre-tool-use hook scans staged files for secrets before they leave the machine.

2. **Skills** are reusable, on-demand capabilities. The `wiki-*` skills (ingest, query, lint, update) build and maintain a synthesized knowledge graph from raw notes. Domain skills (`research`, `learn`, `gan-harness`, `build-resolver`) handle common work patterns end-to-end.

3. **Rules** are always-loaded behavioral conventions — how to handle MCP servers, the project structure I expect, when to ask before changing system settings.

The interesting part isn't any single piece. It's that they reinforce each other: hooks feed the vault, skills compile the vault into knowledge pages, rules tell Claude when to read those pages. The system gets smarter the longer I use it.

## Why this is different from a `dotfiles` repo

Most Claude Code configs are a `settings.json` and a `CLAUDE.md`. Two things make this one different:

- **Auto-injected context at session start.** Instead of relying on Claude to *remember* to check the wiki, a `SessionStart` hook reads the wiki index, the most recent activity, and the to-do list and feeds them straight into the session as a system message. Grounding is deterministic, not best-effort. ([`hooks/session-start-context.py`](hooks/session-start-context.py))

- **A compiled knowledge layer.** Raw notes in `Sessions/` and `Research/` are the *source*. The `wiki-ingest` skill compiles them into curated pages with frontmatter, cross-references, and a synthesized overview. Future sessions read the wiki, not the raw notes — token-efficient and de-duplicated. ([`skills/wiki-ingest/`](skills/wiki-ingest/))

The pattern is a deliberate borrow from how humans actually work: take messy notes during the work, then later promote what mattered into a clean reference. Doing that *for the AI* makes every future session start from the consolidated version instead of the messy one.

## Repo layout

```
.
├── CLAUDE.md                  # Top-level system instructions for Claude Code
├── AGENTS.md                  # Tool-agnostic conventions (Codex, Cursor, Copilot too)
├── settings.example.json      # Copy to ~/.claude/settings.json and customize
│
├── hooks/                     # Lifecycle hooks (Python, run on Claude Code events)
│   ├── session-start-context.py    # Inject wiki + todo + activity log on SessionStart
│   ├── auto-session-logger.py      # Append session summary on Stop
│   ├── post-commit-logger.py       # Detect git commits, log to activity log
│   ├── build-failure-detector.py   # Flag failing builds in PostToolUse
│   └── pre-push-sanitize.py        # Block secrets from leaving the machine
│
├── skills/                    # Reusable Claude Code skills
│   ├── wiki-ingest/                # Add a source → compile into wiki pages
│   ├── wiki-query/                 # Answer a question against the wiki
│   ├── wiki-lint/                  # Audit wiki health (orphans, broken links, drift)
│   ├── wiki-update/                # Revise pages when knowledge changes
│   ├── log-work/                   # Append a session entry to the activity log
│   ├── research/                   # 4-agent parallel research → confidence-tagged synthesis
│   ├── learn/                      # Personalized learning paths (videos, NotebookLM, notes)
│   ├── gan-harness/                # Adversarial Planner/Generator/Evaluator design loop
│   └── build-resolver/             # Diagnose & fix Next.js / Astro / Vite / Tailwind errors
│
├── rules/                     # Always-loaded behavioral rules
│   ├── mcp-management.md           # Which MCPs are active, which are denied by default, why
│   ├── obsidian-vault-behavior.md  # Auto-logging, session-start reads
│   ├── obsidian-vault-operations.md# How to read/write the vault safely
│   ├── project-standards.md        # Frontend framework selection, modular rules, model choice
│   └── mobile-gotchas.md           # Mobile-first reminders for web work
│
└── obsidian-templates/        # Starter files for a new vault
    ├── wiki-index.md
    ├── wiki-overview.md
    ├── activity-log.md
    └── todo-list.md
```

## Quickstart

Requires Claude Code installed and Python 3 on PATH.

```bash
# 1. Clone
git clone <this-repo> ~/claude-code-environment
cd ~/claude-code-environment

# 2. Set the vault path (create the folder first if you don't have an Obsidian vault yet)
export OBSIDIAN_VAULT="$HOME/Documents/Obsidian Vault"

# 3. Seed the vault
mkdir -p "$OBSIDIAN_VAULT"/{wiki,Dashboard,Sessions}
cp obsidian-templates/wiki-index.md     "$OBSIDIAN_VAULT/wiki/index.md"
cp obsidian-templates/wiki-overview.md  "$OBSIDIAN_VAULT/wiki/overview.md"
cp obsidian-templates/activity-log.md   "$OBSIDIAN_VAULT/Dashboard/Activity Log.md"
cp obsidian-templates/todo-list.md      "$OBSIDIAN_VAULT/Dashboard/To-Do List.md"

# 4. Wire up Claude Code
cp settings.example.json ~/.claude/settings.json
# Then edit it: replace <REPO> with the absolute path to this repo,
# and update additionalDirectories with your vault + projects paths.

# 5. Drop CLAUDE.md and AGENTS.md into your home (or per-project)
cp CLAUDE.md AGENTS.md ~/

# 6. Symlink (or copy) the skills, hooks, and rules
ln -s "$(pwd)/skills" ~/.claude/skills
ln -s "$(pwd)/hooks"  ~/.claude/hooks
ln -s "$(pwd)/rules"  ~/.claude/rules
```

Open a fresh Claude Code session — you should see the auto-injected Obsidian context block at the top.

## Highlights

### Session-start grounding

Without this hook, Claude starts every session blind to project state. With it, the first system message in every session looks like this:

```
# Obsidian Context (auto-injected at session start)

## Wiki Index
[full wiki index — what projects exist, what concepts are filed, what's been researched]

## Wiki Overview
[1-page synthesis of current state across all projects]

## Recent Activity (last 5 days)
[the last 5 dated entries from the activity log]

## To-Do List
[the active to-do list]
```

This is ~150-200 lines and costs maybe 2-3% of a session's context budget. In return, Claude knows what I've been working on, what's in flight, and what I've already learned — without me having to re-explain.

### Wiki-as-compiled-memory

The vault has two kinds of content:

- **Raw notes** in `Sessions/`, `Research/`, `Daily/` — written during the work. Messy, dated, conversational.
- **Compiled wiki pages** in `wiki/` — synthesized by the `wiki-ingest` skill. Clean, frontmatter'd, cross-referenced, deduplicated.

Future sessions only read the wiki. Raw notes stay around as the source of truth, but they don't burn context budget every time Claude needs to recall something.

This separation matters because it enforces a discipline: information only lives in the wiki if it's been compiled. When the wiki gets stale, `wiki-lint` flags it. When facts change, `wiki-update` revises pages and shows diffs.

### Skills as workflow primitives

Each skill is one focused workflow. A few that earn their keep:

- **`research`** — spawns four parallel sub-agents (Stack, Features, Architecture, Pitfalls) for any technical question, then synthesizes their findings into a confidence-tagged report. Cuts research that used to take an hour into one tool call.
- **`gan-harness`** — adversarial design loop with a Planner, Generator, and Evaluator. Useful for UI work where I can't articulate the spec but I know it when I see it.
- **`learn`** — assesses topic complexity and routes to the right resource: chat answer for trivial, curated YouTube video for moderate, full learning path with NotebookLM audio overview + persistent notebook + flashcards for complex.
- **`build-resolver`** — diagnoses build/dev-server errors in Next.js, Astro, Vite, Tailwind, npm. Stack-aware, not a generic search-and-paste.

## Design choices worth calling out

- **Hooks are Python, not bash.** Cross-platform (this runs on Windows), and the logic is too involved for shell scripts. ~700 lines of Python total across all five hooks.
- **Hooks fail silently.** A failing hook *never* blocks a session. Defensive `try/except` everywhere — better to lose one log entry than to lock the user out.
- **Skills declare when to trigger, not just what they do.** Each `SKILL.md` has a `description` field that's read by Claude Code's skill matcher. Writing good triggering descriptions is most of the skill-design work.
- **MCP servers are off by default.** Five active MCPs is the cap (context budget reasons). New MCPs land in `deniedMcpServers` and only flip on when a task actually needs them. ([`rules/mcp-management.md`](rules/mcp-management.md))

## What I'd build next

- **Vector search over the vault.** Today the wiki is hand-compiled by `wiki-ingest`. A vector index would let `wiki-query` retrieve raw notes too, not just compiled pages.
- **Cross-project knowledge transfer.** When I solve a problem in project A, the answer often applies to project B. Right now that transfer is manual.
- **Skill telemetry.** Which skills get used? Which never trigger because their `description` is wrong? A small `Stop` hook could log skill invocations and surface unused ones for cleanup.

## License

MIT. Use freely. If you build on it, I'd love to see what you do.
