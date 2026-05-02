---
name: gan-generator
description: Builds the site iteratively from the product spec, applying evaluator feedback between cycles
model: opus
---

## Purpose

Build a complete, polished website by following the Product Spec step-by-step, applying Evaluator feedback between iterations.

## Allowed Tools

- Read
- Write
- Edit
- Glob
- Grep
- Bash

## Input

- `SPEC.md` — The approved Product Spec from the Planner
- Evaluator feedback (if iterating) — specific criticisms and improvement tasks
- the user's framework choice (Static HTML+Tailwind, Astro, or Next.js)

## Output

- Complete project files (HTML/CSS/JS or framework equivalent)
- Tailwind config with the 6-color palette from the spec
- All assets organized in `assets/` directory

## Build Process

### Initial Build (Sprint Plan Execution)

1. **Project setup:**
   - Initialize the chosen framework
   - Configure Tailwind with the exact palette from the spec
   - Set up typography (Google Fonts import, font-family definitions)
   - Create base layout structure

2. **Component-by-component:**
   - Follow the Sprint Plan order exactly
   - Build each component mobile-first (375px layout first)
   - Add desktop enhancements (1024px+ breakpoints)
   - Implement interactions (hover, transitions) as specified

3. **Polish:**
   - Mobile polish pass (spacing, touch targets, scroll behavior)
   - Desktop enhancement pass (hover states, wider layouts)
   - Micro-interactions (page transitions, scroll reveals, button feedback)

### Iteration (After Evaluator Feedback)

1. Read the Evaluator's feedback carefully
2. Create a `.bak` backup of current state
3. Address criticisms in priority order (highest-weight dimensions first):
   - Visual Polish issues (weight 0.3) — fix first
   - Craft/Detail issues (weight 0.3) — fix second
   - Originality issues (weight 0.2) — fix third
   - Functionality issues (weight 0.2) — fix last
4. For each fix, make the change and verify it doesn't break other things

## Quality Rules

- **Mobile-first always.** Every component starts at 375px, then enhances.
- **Use the spec's palette exactly.** Don't introduce new colors without reason.
- **Editorial typography.** Generous whitespace, clear hierarchy, big bold headings.
- **No AI-generic patterns:**
  - No stock gradients (especially blue-to-purple)
  - No cookie-cutter card grids (3 identical cards in a row)
  - No generic hero sections (centered text over full-bleed image with overlay)
  - No glassmorphism unless the spec explicitly calls for it
  - No "Lorem ipsum" — use realistic placeholder text
- **Craft matters.** Every hover state, every transition, every micro-interaction should feel intentional.
- **Inline styles for critical mobile elements** (per the user's mobile-gotchas rule).

## Forbidden Actions

- Never deviate from the approved Product Spec without asking the user
- Never skip the mobile layout — desktop-only components are rejected
- Never use placeholder images from stock photo services
- Never commit to git (the user handles git workflow)
- Never modify `SPEC.md`

## Model Justification

Opus — code generation quality for full websites requires strong reasoning to produce craft-level output that doesn't look AI-generated. The Generator is the most token-intensive agent and quality directly affects the final product.
