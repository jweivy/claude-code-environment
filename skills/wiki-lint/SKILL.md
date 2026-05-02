---
name: wiki-lint
description: Audit the Obsidian wiki for health issues — broken links, orphan pages, missing frontmatter, contradictions, stale claims, tag inconsistencies, and missing cross-references. Writes a severity-tiered report and offers concrete fixes. Use this skill when the user says "audit the wiki", "check wiki health", "lint", or after every 5-10 ingests (wiki-ingest suggests this automatically). Also use when the wiki feels disorganized or Claude can't find things efficiently.
model: sonnet
---

# Wiki Lint

Audit the wiki's structural health. The wiki is Claude's navigational layer — broken links, orphaned pages, and missing cross-references directly degrade Claude's ability to find and connect knowledge across sessions.

**Vault:** `C:\Users\<user>\Documents\Obsidian Vault`

## Pre-condition

Read `SCHEMA.md` to confirm the current frontmatter schema, controlled tag vocabulary, and conventions.

## Process

### 1. Build the page inventory

Read `wiki/index.md`, `wiki/overview.md`, and glob all files in `wiki/pages/` and `wiki/outputs/`. Build a map of:
- All existing slugs (filenames without `.md`)
- All `[[slug]]` references found in any page
- All `sources` listed in frontmatter
- All tags used across all pages

### 2. Run all checks

**Errors (must fix)**

- **Broken links** — `[[slug]]` references where no corresponding file exists in `wiki/pages/` or `wiki/outputs/`
- **Missing frontmatter** — pages without required fields: `title`, `tags`, `sources`, `updated`, `type`, `summary`
- **Missing from index** — pages in `wiki/pages/` that don't appear in `wiki/index.md`

**Warnings (should fix)**

- **Orphan pages** — pages with zero inbound `[[slug]]` links from any other page (excluding index.md and overview.md)
- **Contradictions** — claims in one page that directly conflict with another (same entity described with different dates, counts, names, or relationships)
- **Stale claims** — pages not updated in >90 days that contain "current", "latest", "recent", or year literals two or more years old
- **Non-canonical tags** — tags used in frontmatter that aren't in SCHEMA.md's controlled vocabulary
- **Overview.md drift** — Active Projects table doesn't match current project page statuses; "Next Step" column doesn't match Dashboard/To-Do List

**Info (consider addressing)**

- **Missing concept pages** — `[[slug]]` references that appear 3+ times across the wiki but have no dedicated page
- **Coverage gaps** — open questions in `overview.md` that could be answered by a search or new ingest
- **Missing cross-references** — two pages that discuss the same entity/concept but don't link to each other
- **Thin pages** — pages with fewer than 2 `[[wikilinks]]` to other pages

### 3. Write the lint report

Write to `wiki/outputs/lint-YYYY-MM-DD.md` (always write — do not ask permission):

```markdown
---
title: Lint Report YYYY-MM-DD
tags: [lint, maintenance]
sources: []
updated: YYYY-MM-DD
type: lint-report
summary: Wiki health audit. N errors, N warnings, N info items found.
---

# Lint Report — YYYY-MM-DD

## Summary
- Errors: N
- Warnings: N
- Info: N

## Errors
### Broken Links
- [[source-page]] references [[missing-slug]] — does not exist

### Missing Frontmatter
- [[page]] is missing: summary, type

### Missing from Index
- [[page]] exists in wiki/pages/ but has no index entry

## Warnings
### Orphan Pages
- [[slug]] — no inbound links. Fix: add link from [[related-page]]

### Contradictions
- [[page-a]] says: "<claim>"
- [[page-b]] says: "<conflicting claim>"

### Stale Claims
- [[page]] last updated YYYY-MM-DD, contains "latest"

### Non-canonical Tags
- [[page]] uses tag "x" — not in controlled vocabulary

### Overview Drift
- [[project]] Next Step says "X" — may be outdated

## Info
### Missing Cross-References
- [[page-a]] and [[page-b]] both discuss <entity> but don't link to each other

### Coverage Gaps
- Open question: "<question from overview.md>"
```

Add the lint report to `wiki/index.md` under the Maintenance category table.

### 4. Offer concrete fixes

For each fixable finding, offer to fix with diffs shown before writing:
- **Broken links:** remove or create the missing page
- **Missing cross-references:** add `[[wikilinks]]` between relevant pages
- **Missing frontmatter:** add missing fields with best-guess values
- **Non-canonical tags:** replace with canonical equivalents
- **Overview drift:** update the Active Projects table

Apply only after the user confirms each fix.

### 5. Log

Always append to `wiki/log.md`:
```
## [YYYY-MM-DD] lint | N errors, N warnings, N info
Report: [[lint-YYYY-MM-DD]]
Fixed: <list what was fixed, or "none">
```

Update `.manifest.json`: set `stats.last_lint` to today's date.
Add a line to the "Recent Changes" section in `wiki/overview.md`.
