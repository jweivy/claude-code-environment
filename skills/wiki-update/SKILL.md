---
name: wiki-update
description: Revise existing wiki pages when knowledge has changed, new information updates or contradicts existing content, or the user wants to edit wiki content directly. Also use to sync project knowledge from any project directory into the wiki. Use this skill when the user says "update the wiki", "this info is outdated", "sync my project to the wiki", when a lint report needs acting on, or when project status changes. Always shows diffs before writing.
model: sonnet
---

# Wiki Update

Revise existing wiki pages. Always show diffs before writing. Always cite the source of new information. Always check for downstream effects.

The wiki is Claude's compiled memory — stale or contradictory information degrades Claude's ability to orient in future sessions. Updates keep the memory current and trustworthy.

**Vault:** `C:\Users\<user>\Documents\Obsidian Vault`

## Pre-condition

Read `SCHEMA.md` for conventions. Read `wiki/index.md` to understand current wiki state.

## Process

### 1. Identify what to update

The trigger can be:
- **the user names specific pages** — update those pages
- **New information** — read `wiki/index.md` to find affected pages, then read those pages
- **A lint report** — read the lint report from `wiki/outputs/`, work through its recommendations
- **Project directory scan** — read the project's CLAUDE.md, recent git log, key files to identify what's worth distilling
- **`$ARGUMENTS`** — page slug or description passed from slash command
- **Dashboard change** — a task was completed or added, project status shifted

### 2. Read current pages in full

For each page to update, read the entire current content. Understand the existing structure before proposing changes.

### 3. Draft changes with diffs

For each proposed change, show:

> **Page:** `[[slug]]`
> **Current:** `<quote the existing text>`
> **Proposed:** `<replacement text>`
> **Reason:** `<why this change is warranted>`
> **Source:** `<URL, file path, or description of where this information comes from>`

**Always include Source.** An edit without a source creates untraceability — future sessions won't know why the change was made or whether to trust it.

Ask for confirmation before writing each page. Do not batch-apply changes — the user may accept some and reject others.

### 4. Apply changes

- Update page content
- Bump `updated` date in frontmatter
- Add new sources to `sources` array
- Refresh the `summary` field if the page's key content changed
- Update `status` field for project pages if status changed

### 5. Downstream sweep

After updating a page, grep for `[[slug]]` references to that page across all of `wiki/pages/` and `wiki/outputs/`. For each page that links to the updated page:
- Does the update change anything that linking page asserts?
- If yes: flag it — "[[other-page]] may also need updating based on this change"
- Offer to update with the same confirm-before-write flow

### 6. Contradiction sweep

If the new information contradicts something in the wiki: search ALL pages for the contradicted claim before updating. The same stale claim may appear in multiple pages. Update all occurrences, not just the most obvious one.

### 7. Sync special files

- **`wiki/index.md`** — if the summary for any updated page changed, update the table entry. Update the stat header line (last updated date).
- **`wiki/overview.md`** — update the Active Projects table if a project's status or next step changed. Sync "Next Step" column from Dashboard/To-Do List.md. Add a line to "Recent Changes". If the update shifts the overall synthesis, propose edits to the "Current Understanding" section.
- **`wiki/log.md`** — always append:
  ```
  ## [YYYY-MM-DD] update | <list of updated page slugs>
  Reason: <brief description of what changed and why>
  Source: <URL or description>
  ```

### 8. Update manifest (project sync mode only)

When syncing from a project directory, update `.manifest.json` with the project's source info so delta tracking works for future syncs.

## Heuristic: What to Wiki

- **Wiki it** if you'd have to re-derive the information from 20 commits of git blame
- **Wiki it** if it's a decision with rationale that isn't obvious from the code
- **Wiki it** if it's a pattern, gotcha, or lesson that applies across projects
- **Don't wiki it** if reading the codebase directly answers the question
- **Don't wiki it** if it's implementation details the code already documents
- **Don't wiki it** if it's dependency versions or lock file contents

## Common Mistakes

- **Updating without citing the source** — Always include where the new info came from
- **Skipping the downstream check** — An update that contradicts content while leaving linking pages unchanged creates silent inconsistency
- **Skipping the log** — Every change must be logged. The log is append-only.
- **Batch-writing without confirmation** — Show each diff individually
- **Forgetting overview.md** — If a project status changes, the Active Projects table needs updating too
