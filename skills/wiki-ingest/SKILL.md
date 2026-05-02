---
name: wiki-ingest
description: Add a source to the user's Obsidian wiki — a paper, article, URL, file, transcript, or session note. The wiki is Claude's compiled long-term memory; ingesting sources makes knowledge persistently accessible across sessions without re-reading raw material. Use this skill whenever the user shares a URL or article, adds new notes to Research/ or Sessions/, says "add this to the wiki", or wants to save information for future sessions. Even casual "save this" or link-sharing triggers this skill.
model: sonnet
---

# Wiki Ingest

Add a source to the wiki. The wiki is Claude's second brain — a compiled, token-efficient knowledge layer that persists across sessions. Every ingest makes Claude smarter for future conversations by pre-compiling knowledge so it doesn't need to be re-derived.

**Vault:** `C:\Users\<user>\Documents\Obsidian Vault`
**Source folders (read-only):** `Sessions/`, `Projects/`, `Research/`, `Dashboard/`

## Pre-condition

1. Read `SCHEMA.md` at the vault root to confirm conventions (frontmatter, tags, types)
2. Read `wiki/index.md` — scan the table to know what pages already exist
3. Check `.manifest.json` at the vault root — if this source was already ingested and hasn't changed since, tell the user and ask whether to re-ingest or skip

## Stage 1: Accept the source

The source can be:
- **URL** — invoke the `defuddle` skill to extract clean markdown (much better than WebFetch for articles)
- **File path** — read directly from Sessions/, Projects/, Research/, or Dashboard/
- **Pasted text** — use what was provided
- **`$ARGUMENTS`** — passed from the slash command

**Source folders are READ-ONLY.** Never create, modify, or delete files in Sessions/, Projects/, Research/, or Dashboard/. The wiki skills read from these folders but the compiled output goes to `wiki/`. Exception: the `/log-work` skill and auto-logging behavior append to `Dashboard/Activity Log.md`.

## Stage 2: Extract knowledge

Read the source in full — do not skip sections. Then apply the extraction frame from `references/ingest-prompts.md`:

1. What are the 3-5 most important ideas? → concept pages
2. Who or what deserves its own page? → entity pages
3. What does this teach you how to do? → update existing pages
4. What claims does it make? → need source attribution
5. **How does this connect to what the wiki already knows?** → the most important question; connections between pages are what make the wiki compound over time
6. **Does this resolve any open tasks or raise new ones?** → check `Dashboard/To-Do List.md` and connect incoming knowledge to the user's active work

Think about what future-Claude will need in a cold session start. A page is useful if it saves a future conversation from re-deriving the same information from scratch.

## Stage 3: Resolve — surface takeaways BEFORE writing

Present to the user:
- 3-5 bullet points of key takeaways
- What entities/concepts this introduces or updates
- Whether it contradicts anything in the wiki (read relevant existing pages to check)
- Which existing pages would be updated vs which new pages created

Ask: **"Anything you want me to emphasize or de-emphasize?"**

Wait for the user's response before proceeding. This step is not optional — the user has strong opinions about what matters.

**Merge logic:**
- Source **agrees** with existing page → strengthen claims, add source attribution
- Source **disagrees** → add "Open Questions" section, note the contradiction explicitly
- Source **adds nuance** → weave into existing narrative, don't duplicate content
- Source is **genuinely new** → create a new page

## Stage 4: Write pages and maintain coherence

### Write the source summary page

Write `wiki/pages/<slug>.md`. Slugs are lowercase, hyphen-separated, no special characters.

```markdown
---
title: <source title>
tags: [<relevant tags from controlled vocabulary>]
sources: ["[[<source-note-title-or-URL>]]"]
updated: YYYY-MM-DD
type: source-summary
summary: <2-4 sentence description — enough for Claude to judge relevance from frontmatter alone>
---

# <Source Title>

**Source:** <original URL or file path>

## Summary

<2-3 paragraph synthesis in your own words — not copy-paste>

## Key Takeaways

- <bullet>

## Entities & Concepts

<list as [[slug]] links>

## Relation to Other Wiki Pages

<how this connects to existing knowledge>
```

### Update entity and concept pages

For each entity/concept touched by this source:
- **Page exists:** Update relevant sections, add source to frontmatter `sources`, bump `updated`, refresh `summary` field
- **Page doesn't exist:** Create with `type: concept` or `type: entity`, Description, Appearances in Sources, and Related Concepts sections. Include at least 2 `[[wikilinks]]` to other pages.

### Update special files

1. **`wiki/index.md`** — add entries to the correct category table. The one-line summary in the table is critical — it's what Claude scans to decide which pages are relevant in future sessions. Update the stat header line (page count, last updated date).

2. **`wiki/overview.md`** — if this source introduces a significant concept, shifts understanding, or raises a new question: update the relevant section. Add a line to the "Recent Changes" section at the top. Bump `updated` in frontmatter.

3. **`wiki/log.md`** — append only (never rewrite):
   ```
   ## [YYYY-MM-DD] ingest | <source title>
   Pages written: <slugs>
   Pages updated: <slugs>
   ```

4. **`.manifest.json`** — add entry keyed by source path or URL:
   ```json
   { "ingested_at": "<ISO>", "modified_at": "<file mtime or current time for URLs>", "source_type": "<document|session|url|todo>", "pages_created": ["slug"], "pages_updated": ["slug"] }
   ```
   Increment `stats.total_sources_ingested` and update `stats.total_pages`.

## Stage 5: Backlink audit — do not skip

This is a dedicated stage because it's the most commonly skipped and the most important for wiki quality.

Scan ALL existing pages in `wiki/pages/` for mentions of this source's entities, concepts, or key terms that don't yet have `[[wikilinks]]`. Add links where appropriate. Bidirectional links are what make this wiki valuable as a navigation layer — without them, pages become orphaned dead ends that Claude can't discover by following links.

## After completion

- Report briefly: pages created, updated, backlinks added
- Check `stats.total_sources_ingested` in manifest — if it's been 5-10 ingests since the last lint, suggest running `/wiki-lint`
