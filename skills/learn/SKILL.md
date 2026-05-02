---
name: learn
description: Personal learning system — assesses topic complexity and delivers the right resources. Quick topics get a chat answer. Moderate topics get curated YouTube videos. Complex topics get full learning paths with NotebookLM audio overviews (20-30 min), curated videos, persistent notebooks, and optional quizzes/flashcards. Use when the user says "teach me", "learn about", "explain", or invokes /learn directly.
model: sonnet
---

# Learn

Assess topic complexity and deliver personalized learning resources. the user learns best from substantial audio/video content (20-30 min deep dives), not short summaries.

**Vault:** `C:\Users\<user>\Documents\Obsidian Vault`
**References:** `C:\Users\<user>\Documents\references\`
**Learning outputs:** `C:\Users\<user>\Documents\learning-outputs\`
**NotebookLM CLI reference:** Read `references/nlm-commands.md` in this skill directory for exact CLI syntax.

## Parse Arguments

`$ARGUMENTS` contains the topic and optional flags.

Flags:
- `--deep` — force deep tier
- `--moderate` — force moderate tier
- `--quiz` — include quiz generation (deep tier)
- `--flashcards` — include flashcard generation (deep tier)

Extract the topic string and any flags. If no flags, Claude assesses complexity automatically.

## Complexity Assessment

Unless overridden by flags, assess the topic:

| Tier | Criteria | Examples |
|------|----------|---------|
| **Quick** | Single concept, well-defined, answerable in a paragraph | "What's a loss function?", "What does ReLU do?" |
| **Moderate** | Focused topic with good existing resources, needs some curation | "How does fine-tuning work?", "What is RAG?" |
| **Deep** | Broad/complex topic, multiple sub-concepts, benefits from structured learning | "Teach me transformer attention", "How do diffusion models work?", "Explain RLHF end to end" |

When in doubt, go one tier up — it's better to over-deliver than under-deliver.

---

## Tier 1: Quick Answer

Just respond in chat. No files, no tools, no notes. Be clear and concise. If the user wants more depth, he'll ask.

---

## Tier 2: Moderate — Curated Resources

### Step 1: Search for existing videos

Use WebSearch to find highly-rated YouTube videos on the topic. Look for:
- Videos from known quality educators (3Blue1Brown, Andrej Karpathy, StatQuest, Yannic Kilcher, etc.)
- High view counts and positive engagement
- Appropriate length (10-30 min preferred)
- Recent uploads preferred for fast-moving topics

Pick the best 1-3 videos. Prioritize quality over quantity.

### Step 2: Write Obsidian learning note

Write to `Projects/Learning/<Topic Name>.md`:

```markdown
---
title: <Topic Name>
tags: [learning, <topic-tags>]
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: learning-note
tier: moderate
status: active
---

# <Topic Name>

## Overview
<2-3 paragraph explanation — assume smart 12th-grader baseline, skip introductory definitions and jump to what makes this topic interesting>

## Recommended Videos
<For each video:>
- **[Video Title](URL)** (<duration>) by <creator>
  - Why this video: <1 sentence on why it was chosen>
  - Key concepts covered: <bullet list>

## Key Concepts
- [ ] <concept 1>
- [ ] <concept 2>
- [ ] <concept 3>

## Related Topics
- [[<related topic 1>]]
- [[<related topic 2>]]
```

### Step 3: Present to the user

Brief summary: "Here's a learning note for X — I found [N] good videos. Start with [recommended one] ([duration]). Note saved to Projects/Learning/."

---

## Tier 3: Deep — Full Learning Path

### Step 1: Check existing knowledge

1. Search Obsidian vault for related notes (grep for topic keywords across Projects/, Research/, wiki/pages/)
2. Check `references/` for relevant materials
3. Identify what the user already knows vs. gaps — baseline is smart 12th-grader level plus anything found in his vault. Feed this into the audio `--focus` parameter so the audio skips prerequisites he already has.

### Step 2: Research — Hybrid Claude + NotebookLM

**Check NotebookLM auth first** (prefix all nlm commands with `PYTHONIOENCODING=utf-8` on Windows):
```bash
PYTHONIOENCODING=utf-8 nlm notebook list 2>&1 | head -5
```
If auth error → tell the user: "NotebookLM auth expired. Run `nlm login` in a terminal, then retry." Stop here.

**If authenticated, proceed:**

1. Create a NotebookLM notebook:
```bash
nlm notebook create "<Topic Name> — Learning"
```
Save the notebook ID from the output.

2. Add any relevant existing sources from vault/references:
```bash
nlm source add --notebook-id <ID> --file "<path to source>"
```

3. Run deep research:
```bash
nlm research start --mode deep --notebook-id <ID> "<topic research query>"
```
This takes ~5 minutes and finds ~40 sources. While waiting, proceed to YouTube search.

4. Search YouTube (via WebSearch) for highly-rated existing videos — same criteria as Tier 2 but aim for 3-5 videos covering different aspects of the topic.

5. Check research status and import (use the notebook ID and task ID from step 3):
```bash
nlm research status <notebook-id>
nlm research import <notebook-id> <task-id>
```

### Step 3: Generate learning materials

**Always generate long-form audio:**
```bash
nlm audio create <notebook-id> --format deep_dive --length long --focus "<focus instruction>" --confirm
```

Compose the `--focus` value to skip anything a smart 12th-grader would already know. Structure it as:
`"<core topic>. Skip introductory/foundational concepts — assume the listener has AP-level math, science, and coding literacy. Focus on mechanisms, tradeoffs, implementation details, and nuances."`

Example for "transformer attention":
`"Multi-head attention in transformers. Skip basic neural network concepts — assume the listener is comfortable with linear algebra basics and what training a model means. Focus on how Q/K/V projections work, why scaled dot-product attention matters, multi-head diversity, and positional encoding tradeoffs."`

**Video decision:**
- If great YouTube videos were found → curate those (list in the note)
- If no good YouTube videos exist → generate a NotebookLM video too

**Download generated content:**
```bash
mkdir -p "/c/Users/<user>/Documents/learning-outputs/<topic-slug>"
nlm download audio <notebook-id> "/c/Users/<user>/Documents/learning-outputs/<topic-slug>/audio-overview.mp3"
# If video was generated:
nlm download video <notebook-id> "/c/Users/<user>/Documents/learning-outputs/<topic-slug>/video-overview.mp4"
```

### Step 4: Optional extras (if --quiz or --flashcards flags, or if Claude thinks it'd help)

**Quizzes:**
```bash
nlm quiz create <notebook-id> --count 10 --difficulty 3 --confirm
nlm download quiz <notebook-id> "/c/Users/<user>/Documents/learning-outputs/<topic-slug>/quiz.md"
```

**Flashcards:**
```bash
nlm flashcards create <notebook-id> --difficulty medium --confirm
nlm download flashcards <notebook-id> "/c/Users/<user>/Documents/learning-outputs/<topic-slug>/flashcards.md"
```

### Step 5: Create Obsidian learning note

Write to `Projects/Learning/<Topic Name>.md`:

```markdown
---
title: <Topic Name>
tags: [learning, <topic-tags>]
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: learning-note
tier: deep
status: active
notebook-id: <NotebookLM notebook ID>
---

# <Topic Name>

## Overview
<3-5 paragraph synthesis of the topic — Claude's own explanation drawing from the research>

## Learning Path

### 1. Start Here
<Recommended first resource — usually the best YouTube video or a short intro>

### 2. Deep Dive
- **Audio Overview:** [audio-overview.mp3](file:///${HOME}/Documents/learning-outputs/<topic-slug>/audio-overview.mp3) (20-30 min deep dive)
<If video generated:>
- **Video Overview:** [video-overview.mp4](file:///${HOME}/Documents/learning-outputs/<topic-slug>/video-overview.mp4)

### 3. Curated Videos
<For each video:>
- **[Video Title](URL)** (<duration>) by <creator>
  - Why: <1 sentence>
  - Watch for: <key concepts>

### 4. Go Deeper (Optional)
<Additional resources, papers, or related topics for further exploration>

## Key Concepts
- [ ] <concept 1>
- [ ] <concept 2>
- [ ] <concept 3>
- [ ] <concept 4>
- [ ] <concept 5>

## Study Resources
- **NotebookLM Notebook:** `<notebook-id>` — chat with it for follow-up questions, generate more quizzes
<If quiz generated:>
- **Quiz:** [quiz.md](file:///${HOME}/Documents/learning-outputs/<topic-slug>/quiz.md)
<If flashcards generated:>
- **Flashcards:** [flashcards.md](file:///${HOME}/Documents/learning-outputs/<topic-slug>/flashcards.md)

## Related Topics
- [[<related topic 1>]]
- [[<related topic 2>]]

## Notes
<Space for the user to add personal notes as he learns>
```

### Step 6: Present the package

Concise summary to the user:
- "Here's your learning path for <topic>."
- Recommended starting point
- What was generated (audio, video, quiz, etc.)
- Mention the notebook ID for follow-up questions
- Total curated videos found
- "Learning note saved to Projects/Learning/<Topic Name>.md"

---

## Error Handling

- **NotebookLM auth expired:** Tell the user to run `nlm login`. Don't retry automatically.
- **Research takes too long:** `nlm research status` to check. If still pending after checking, tell the user it's still running and offer to proceed with what's available.
- **No good YouTube videos found:** Note this in the learning note, generate NotebookLM video instead.
- **Download fails:** Report the error, provide the notebook ID so the user can download manually.

## Important Notes

- **Existing videos first** — always search YouTube before generating. Better quality, zero cost.
- **Audio is always long-form** — the user learns best from 20-30 min deep dives. Never generate short/brief overviews.
- **Notebooks persist** — each topic's NotebookLM notebook is a living study companion. Save the ID in the Obsidian note.
- **Don't over-generate** — quizzes and flashcards are opt-in. Only create when flagged or when Claude judges it genuinely helpful.
- **Assume smart 12th-grader knowledge** — the user has the baseline of a sharp AP-level student: solid algebra, intro calculus, basic statistics, general science literacy, comfort with code concepts (variables, loops, APIs), and common tech awareness (what AI, apps, and websites are at a high level). Skip anything at or below that level. Don't define "what is a neural network" or "what is an API" — jump straight to the interesting parts. This applies to all tiers but matters most for Tier 3 audio focus instructions.
