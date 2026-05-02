---
name: log-work
description: Append a dated entry to the user's Activity Log in Obsidian. Use when the user says "log this", "add to activity log", wraps up a session, or as a manual fallback for the auto-logging behavior. Also triggered by completion signals like "good job", "we're done", "nice work" — but those are handled automatically via CLAUDE.md instructions; this skill is the explicit version.
model: haiku
---

# Log Work

Append a work entry to `Dashboard/Activity Log.md` in the Obsidian vault.

**Vault:** `C:\Users\<user>\Documents\Obsidian Vault`

## Process

### 1. Read current state + check for today's entry

Read `Dashboard/Activity Log.md`. Search for a `## YYYY-MM-DD` header matching today's date.
- **If today's entry exists:** new bullets will be merged into it (see Step 3).
- **If no entry for today:** a new header will be created.

### 2. Summarize the session

Review what was accomplished in this conversation. Draft:
- **3-4 bullet points** of key accomplishments — concise, scannable, action-oriented
- **Session link:** `- Session: [[session-note-title]]`

If `$ARGUMENTS` were provided, incorporate that context into the bullets.

If a session note doesn't exist yet in `Sessions/`, create one with:
- Filename: `YYYY-MM-DD <short descriptive title>.md`
- YAML frontmatter: `date`, `project`, `tags`
- Content: concise summary of decisions, problems solved, current state, gotchas

### 3. Insert or merge

- **No entry for today:** Insert a new `## YYYY-MM-DD` block at the top of the log (after the `# Activity Log` heading), maintaining reverse-chronological order.
- **Entry for today already exists:** Append the new bullets to the existing entry's block (before the next `## YYYY-MM-DD` or end of file). Do NOT create a duplicate date header.

### 4. Confirm

Say: "Logged to Activity Log." — nothing more unless the user asks.

## Example entry

```markdown
## 2026-04-07
- Built 4 wiki skills (ingest, query, lint, update) for Obsidian vault
- Upgraded SCHEMA.md with extended frontmatter and controlled tag vocabulary
- Created Dashboard/ folder with Activity Log, replacing To-Do List/
- Session: [[2026-04-07 Wiki skills implementation]]
```
