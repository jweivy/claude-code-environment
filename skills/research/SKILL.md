---
name: research
description: Technical research before building — spawns 4 parallel researcher agents (Stack, Features, Architecture, Pitfalls) that investigate different dimensions, then synthesizes findings into a confidence-tagged report. Use when starting a new project, evaluating tech choices, or before brainstorming. Triggers on "research", "investigate", "what should I use for", "tech stack for", "how should I build".
model: sonnet
---

# Research — GSD-Inspired Technical Due Diligence

Spawn 4 parallel researcher agents to investigate a technical topic from different angles, then synthesize findings into a structured, confidence-tagged report. Saves to both Obsidian and the project directory.

## When to Use

- Starting a new project and need to evaluate tech choices
- Deciding between libraries, frameworks, or architectural approaches
- Before `/superpowers:brainstorming` to ground the exploration in real data
- When the user says "research", "investigate", "what should I use for", "what's the best way to build"

## Parse Arguments

`$ARGUMENTS` contains the research topic/question.

Examples:
- `/research building a real-time video analysis app`
- `/research POS system for a small retail store`
- `/research adding auth to a Next.js app`

If no arguments, ask the user what to research.

## Workflow

### Step 1: Frame the Research

Before spawning agents, establish scope:

1. Parse the topic from `$ARGUMENTS`
2. Check if we're inside a project directory (has `package.json`, `CLAUDE.md`, `.git`, etc.)
   - **If yes:** This is project-scoped research. Agents should also analyze the existing codebase.
   - **If no:** This is greenfield research. Agents focus on ecosystem/landscape only.
3. Determine the **research question** for each dimension:
   - **Stack:** "What libraries, frameworks, and APIs should we use for [topic]?"
   - **Features:** "What implementation patterns and approaches exist for [topic]?"
   - **Architecture:** "How should [topic] be structured and organized?"
   - **Pitfalls:** "What commonly goes wrong when building [topic]?"

### Step 2: Spawn 4 Researchers in Parallel

Dispatch **all 4 agents simultaneously** using the Agent tool. Each agent uses the `researcher` agent definition (see `agents/researcher.md`) but receives a different `dimension` in its prompt.

**All 4 agents MUST be dispatched in a single message** (parallel execution, not sequential).

For each agent, construct a prompt like:

```
You are a [DIMENSION] researcher. Your research question: "[QUESTION]"

Topic: [TOPIC]
Dimension: [stack|features|architecture|pitfalls]
Project context: [yes/no, and if yes, the project root path]

Read the researcher agent instructions in agents/researcher.md for your full brief.
Then conduct your research and write your findings to:
[OUTPUT_PATH]/.research/[DIMENSION].md

Tag every claim with confidence: [VERIFIED: source], [CITED: docs], or [ASSUMED].
```

**Agent configuration for each:**
- `subagent_type`: Do NOT set (use general-purpose)
- `model`: `sonnet`
- Each agent writes to `.research/[dimension].md` in the project directory, OR to a temp location if no project

### Step 3: Synthesize

After all 4 agents complete, dispatch the **synthesizer agent** (see `agents/synthesizer.md`):

1. Read all 4 research files
2. Produce a `SUMMARY.md` with:
   - Executive summary (2-3 paragraphs)
   - Key findings by dimension
   - Recommendations (what to use, what to avoid, what needs more investigation)
   - Confidence assessment (how solid is the evidence per dimension)
   - Next steps (what to brainstorm/plan next)
3. Tag overall confidence: HIGH / MEDIUM / LOW per dimension

### Step 4: Save to Both Locations

**Project directory** (if inside a project):
```
.research/
├── stack.md
├── features.md
├── architecture.md
├── pitfalls.md
└── SUMMARY.md
```

**Obsidian vault** (always):
Write the synthesized report to `C:\Users\<user>\Documents\Obsidian Vault\Research\<Topic Slug>.md` with frontmatter:

```markdown
---
title: "Research: <Topic>"
tags: [research, <topic-tags>]
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: research-report
dimensions: [stack, features, architecture, pitfalls]
confidence: <overall HIGH/MEDIUM/LOW>
---
```

The Obsidian note contains the full SUMMARY.md content plus links to the raw research files if they're in a project directory.

### Step 5: Present to the user

Concise summary:
- "Researched [topic] across 4 dimensions."
- Top 2-3 recommendations
- Any LOW confidence areas that need manual verification
- "Full report saved to Research/ in Obsidian and .research/ in the project."
- If this feeds into brainstorming: "Ready for `/superpowers:brainstorming` — the research is available as context."

## Integration with Superpowers

This skill slots in **before** brainstorming:

```
/research "topic"           ← technical due diligence (this skill)
    ↓
/superpowers:brainstorming  ← reads research, explores approaches
    ↓
/superpowers:writing-plans  ← creates implementation plan
```

Not mandatory — brainstorming still works standalone. But when research exists, brainstorming should read `.research/SUMMARY.md` as input context.

## Error Handling

- **WebSearch fails:** Fall back to Context7 for library docs. Note reduced confidence.
- **Context7 unavailable:** Use WebSearch + WebFetch for official docs. Tag as `[CITED: docs]`.
- **Agent times out:** Report partial results. Note which dimension is incomplete.
- **No project directory:** Skip project-scoped analysis. Write raw files to a temp directory, still save Obsidian note.

## Important Notes

- **Researchers run on Sonnet** — 4 parallel Sonnet agents is cost-effective. Don't upgrade to Opus unless the user explicitly asks.
- **Confidence tags are mandatory** — every factual claim gets `[VERIFIED]`, `[CITED]`, or `[ASSUMED]`. This is the core quality signal.
- **Don't over-research** — each agent should spend ~2-3 minutes, not 10. Breadth over depth. the user can always deep-dive specific findings later.
- **Existing codebase matters** — if inside a project, agents should read relevant files (package.json, config files, existing patterns) and factor them into recommendations.
- **No implementation** — this skill researches and reports. It never writes production code, creates components, or modifies the project.
