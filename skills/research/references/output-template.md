# Research Output Templates

## Per-Dimension Research File

Each researcher writes one file following this structure:

```markdown
# [Dimension] Research: [Topic]

**Researcher:** [stack|features|architecture|pitfalls]
**Date:** YYYY-MM-DD
**Confidence:** [HIGH/MEDIUM/LOW]

## Executive Summary
<2-3 sentences: the single most important finding for this dimension>

## Findings

### [Category 1]
<Findings with confidence tags on every factual claim>

Example:
- Express 5.x supports async error handlers natively [VERIFIED: expressjs.com/5x/api]
- Prisma is the most popular TypeScript ORM as of 2025 [CITED: State of JS 2025]
- SQLite handles ~100 concurrent users without issues [ASSUMED]

### [Category 2]
...

## Recommendations
- **Use:** <what to adopt> — <reasoning> [confidence tag]
- **Avoid:** <what to skip> — <reasoning> [confidence tag]
- **Investigate further:** <low-confidence areas>

## Sources
- <URL 1>
- <URL 2>
```

## Confidence Tag Reference

| Tag | Meaning | When to Use |
|-----|---------|------------|
| `[VERIFIED: <source>]` | Confirmed against official/primary docs | Checked npm, official docs, GitHub repo |
| `[CITED: <source>]` | Found in credible secondary source | Blog, tutorial, survey, high-vote SO answer |
| `[ASSUMED]` | From training data, not source-checked | General knowledge, no URL to back it up |

**Rule:** When in doubt, use `[ASSUMED]`. Over-tagging is better than false confidence.

## Obsidian Research Note

The synthesizer writes this to `Research/<topic-slug>.md`:

```markdown
---
title: "Research: <Topic>"
tags: [research, <domain-tags>]
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: research-report
dimensions: [stack, features, architecture, pitfalls]
confidence: <overall HIGH/MEDIUM/LOW>
---

# Research: <Topic>

## Executive Summary
<2-3 paragraphs synthesized from all 4 dimensions>

## Key Findings

### Stack
<Top findings with confidence tags>

### Features
<Top findings with confidence tags>

### Architecture
<Top findings with confidence tags>

### Pitfalls
<Top findings with confidence tags>

## Recommendations

### Use These
- **[Item]** — [reasoning] [tag]

### Avoid These
- **[Item]** — [reasoning] [tag]

### Investigate Further
- **[Item]** — [what's unclear]

## Contradictions & Tensions
<Where researchers disagreed>

## Confidence Assessment

| Dimension | Confidence | Notes |
|-----------|-----------|-------|
| Stack | | |
| Features | | |
| Architecture | | |
| Pitfalls | | |

## Next Steps
<Actionable recommendations for what to do with this research>

## Related
- [[<related Obsidian notes>]]
```

## Topic Slug Convention

Lowercase, hyphens, no special characters:
- "POS System for Retail" → `pos-system-for-retail`
- "Adding Auth to Next.js" → `adding-auth-to-nextjs`
- "Real-Time Video Analysis App" → `real-time-video-analysis-app`
