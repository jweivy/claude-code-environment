---
paths:
  - "${OBSIDIAN_VAULT}\\**"
---

# Obsidian Vault — Operations Reference

the user's vault at `C:\Users\<user>\Documents\Obsidian Vault`. Full conventions in `SCHEMA.md` at the vault root.

## Source Folders
- `Sessions/` — Auto-saved session logs (PreCompact hook). Immutable after creation.
- `Projects/` — Project-specific notes and decisions.
- `Research/` — Deep-dive reference documents.
- `Dashboard/` — To-do list + activity log.

Each note gets YAML frontmatter (date, project, tags). Use `[[wiki-links]]`.

**What to store**: Decisions, problems solved, approaches that worked/failed, technical discoveries, project context. When in doubt, save it. Condense: extract what matters, drop the fluff.

**When to store**: Before context compaction, after major milestones, when learning something new, at session end.

## Wiki Layer (Claude owns this)
`wiki/` contains compiled, synthesized knowledge maintained by Claude via wiki-skills:
- `wiki/index.md` — Master catalog of every wiki page
- `wiki/overview.md` — High-level synthesis of all knowledge
- `wiki/log.md` — Append-only change log
- `wiki/pages/` — Flat, slug-named pages (e.g., `reddit-story-bot.md`)

**the user never edits wiki/ directly.** Claude creates and maintains these pages.

## Wiki Skills
- **`/wiki-ingest`** — After adding content to Research/, or when the user shares a URL/article.
- **`/wiki-query`** — When answering questions that span multiple source notes.
- **`/wiki-lint`** — Periodically (every 5-10 ingests) or on request.
- **`/wiki-update`** — When new info contradicts or extends existing wiki pages.

## PreCompact Hook
Saves session summaries to `Sessions/` when running in the terminal REPL. **Does not work in VS Code extension** — use `/log-work` instead.

## Active Hooks (settings.json)
- **PreCompact** — Dumps session summary to Obsidian `Sessions/` via Python script
- **PostToolUse (Edit)** — Runs `black` formatter on edited `.py` files
- **Stop** — Plays completion beep + runs `auto-session-logger.py` to capture session context

Note: Stop hook may create empty directories for non-git sessions. Run `/log-work` manually if no session note appears.