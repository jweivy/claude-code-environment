# Ingest Prompt Templates

## Knowledge Extraction Frame

When reading a source, answer these questions to identify what the wiki needs:

1. **What are the 3-5 most important ideas?** → These become concept pages or updates to existing concept pages
2. **Who or what deserves its own page?** → Named tools, platforms, people, organizations → entity pages
3. **What does this teach you how to do?** → Processes, workflows, techniques → update existing how-to sections
4. **What claims does it make?** → Facts, statistics, comparisons → need source attribution in the wiki
5. **How does this connect to what the wiki already knows?** → This is the most important question. A disconnected page is worth far less than one woven into the existing web of knowledge.
6. **Does this resolve any open To-Do items or raise new tasks?** → Connect to the user's active work

## Synthesis Frame

When merging new information with existing pages, follow these rules:

- **New source agrees with existing content** → Strengthen the claim by adding the new source as additional evidence. Add to the `sources` frontmatter array. Don't just append — weave the new information into the existing narrative.
- **New source disagrees with existing content** → Do NOT silently overwrite. Add an "Open Questions" or "Debate" section that presents both views with their sources. Let the user decide which to trust.
- **New source adds nuance** → Integrate into the existing narrative. Don't create a separate section for the new info — that creates fragmentation. Rewrite the relevant paragraph to incorporate both old and new understanding.
- **New source is genuinely new topic** → Create a new page, but immediately connect it to existing pages via `[[wikilinks]]` in both directions.

## Cross-Reference Discovery

When identifying connections between pages, look for these relationship types:

- **Is-a** → "FFmpeg is a CLI tool" → entity type relationship
- **Uses** → "Reddit Story Bot uses ElevenLabs" → dependency relationship
- **Contrasts-with** → "ElevenLabs vs OpenAI TTS" → comparison relationship
- **Part-of** → "Audio post-processing is part of the video pipeline" → composition
- **Created-by** → "Cafe Daily was built by the user" → attribution
- **Applied-in** → "Viral psychology is applied in scriptwriting" → cross-domain connection

## Page Quality Checklist

Before finishing any page:
- [ ] Complete frontmatter: title, tags (from controlled vocabulary), sources, updated, type, summary
- [ ] At least 2 `[[wikilinks]]` to other pages
- [ ] `summary` field is 2-4 sentences that let Claude judge relevance without reading the body
- [ ] Source attribution for every factual claim
- [ ] No duplicated information (link to the authoritative page instead)
