# Project Organization Standards

Apply to all new projects from the start.

## Frontend Framework Selection

When the user starts a new project, ALWAYS ask which frontend approach to use before writing any code:
- **Static HTML + Tailwind** — Simple brochure sites, landing pages (1-5 pages, no dynamic features)
- **Astro** — Multi-page sites that need some interactivity. Great middle ground — mostly HTML but can add React/Svelte components where needed.
- **React + Next.js** — Apps with user accounts, dynamic data, dashboards, e-commerce, or anything with a backend.

Recommend one based on the project scope. the user prefers Astro or React for anything beyond a basic brochure site.

## Modular Rules (.rules/ folder)
Every non-trivial project gets a `.rules/` folder. Split rules by concern — one file each for: `agents.md`, `git-workflow.md`, `testing.md`, `performance.md`, `hooks.md`, `coding-style.md`. CLAUDE.md imports them with a brief pointer. This keeps rules scannable and easy to update.

## Subagent Definitions (subagents/ folder)
Multi-agent projects get a `subagents/` folder, one `.md` per agent. Use `/new-subagent` to scaffold — the skill enforces required fields (name, description, model tier, allowed tools, I/O, forbidden actions). Tight scopes = small context + easy debugging.

## Model Selection
Match model to task — don't default to Opus:
- **Haiku** — simple structured outputs, templated generation, cheap repeated tasks
- **Sonnet** — analysis, research, content generation, most agent work
- **Opus** — only when output quality genuinely justifies the cost (complex reasoning, full website generation)
