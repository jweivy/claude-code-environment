---
name: wiki-query
description: Ask a question against the user's Obsidian wiki and get a sourced answer. The wiki is Claude's compiled memory — always read it before answering from general knowledge. Use this skill when the user asks about past work, project history, cross-cutting knowledge, "what do we know about X", or any question that spans multiple topics. Also use when Claude needs to orient at session start — read the wiki to understand current project state and priorities.
model: sonnet
---

# Wiki Query

Ask a question. Read the wiki. Synthesize with citations. Offer to file the answer back.

The wiki is Claude's primary knowledge source for the user's projects and research. Always prefer wiki content over general knowledge — the wiki may contain decisions, preferences, and context that contradict what Claude "thinks it knows."

**Vault:** `C:\Users\<user>\Documents\Obsidian Vault`

## Pre-condition

Read `wiki/index.md` — this is the navigation entry point. Scan the table summaries to identify which pages are relevant to the question. Do NOT answer from general knowledge first — the wiki is the source of truth.

## Process

### 1. Index scan

Read `wiki/index.md` in full. The table format lets you quickly identify relevant pages by scanning the Summary column. Note which categories are relevant (Projects, Concepts, Entities, Analyses).

### 2. Frontmatter triage

For pages that seem relevant based on the index summary, read their frontmatter `summary` field first. This 2-4 sentence description is designed for Claude to judge relevance without reading the full body. Only read the full body of pages confirmed as relevant.

### 3. Read relevant pages

Read 2-5 full pages identified through triage. Follow one level of `[[slug]]` links if they point to pages that seem relevant to the question.

### 4. Cross-reference Dashboard

Read `Dashboard/To-Do List.md` to surface any open tasks related to the queried topic. Also scan `Dashboard/Activity Log.md` (last 5 entries) for recent work context. the user specifically wants Claude to be aware of what he's actively working on.

### 5. Fallback: Grep search

If index navigation doesn't surface enough, use Grep to search `wiki/pages/` for keywords. This catches information buried in page bodies that isn't reflected in the index summary.

### 6. Escalation: source folders

If wiki pages don't fully answer the question, check `Sessions/` and `Projects/` directly (read-only). If you find useful information that isn't in the wiki yet, flag it: "This info from Sessions/... isn't compiled into the wiki yet — want me to run `/wiki-ingest` on it?"

### 7. Synthesize answer

Write a response that:
- Is grounded in the wiki pages you read
- Cites inline using `[[slug]]` for every claim sourced from a specific page
- Notes agreements and disagreements between pages
- Flags gaps: "The wiki has no page on X" or "[[page]] doesn't cover Y yet"
- Surfaces open To-Do items related to the query
- Suggests follow-up sources to ingest if there are clear gaps

**Format for the question type:**
- Factual → prose with citations
- Comparison → table
- How-it-works → numbered steps
- What-do-we-know-about-X → structured summary with open questions

**Answer template:**
```
> **Based on the wiki:**
> [Synthesized answer with [[citations]]]
>
> **Pages consulted:** [[page-a]], [[page-b]]
> **Open tasks:** [relevant items from Dashboard/To-Do List, if any]
> **Gaps:** [what the wiki doesn't cover]
```

### 8. Offer to file results

After answering, always offer:

> "Worth saving as `wiki/outputs/<suggested-slug>.md`?"

If yes:
- Write the page to `wiki/outputs/` with frontmatter: `type: analysis`, `tags: [analysis]`, `sources: [all cited slugs]`
- Add entry to `wiki/index.md` under the Analyses category table
- Append to `wiki/log.md`:
  ```
  ## [YYYY-MM-DD] query | <question summary>
  Filed as: [[<slug>]]
  ```
- Increment `stats.total_queries_filed` in `.manifest.json`

If no:
- Append to `wiki/log.md`:
  ```
  ## [YYYY-MM-DD] query | <question summary>
  Not filed.
  ```

## Common Mistakes

- **Answering from memory instead of the wiki** — Always read the wiki pages. The wiki may contain the user-specific decisions and context that override general knowledge.
- **Skipping the save offer** — Good query answers compound the wiki's value. Always offer.
- **No citations** — Every factual claim should trace back to a `[[slug]]`. Unsourced claims are invisible to future audit.
- **Ignoring the Dashboard** — the user wants Claude to be aware of active work. Surface relevant tasks from `Dashboard/To-Do List.md` and recent activity from `Dashboard/Activity Log.md`.
