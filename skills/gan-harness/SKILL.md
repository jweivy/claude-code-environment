---
name: gan-harness
description: Full adversarial design loop — Planner expands a prompt into a product spec, Generator builds iteratively, Evaluator scores the live app and feeds back until quality threshold is met. Inspired by ECC's GAN harness.
model: opus
---

# GAN Harness — Adversarial Design Loop

A 3-agent pipeline that turns a one-line prompt into a polished, production-quality website through adversarial iteration. The Evaluator is intentionally harsh — it penalizes AI-generic aesthetics and demands craft.

## When to Use

- Building a new site or page from scratch
- Want higher quality than a single build pass
- Have time for 2-5 iteration cycles
- Can be used standalone OR after `/superpowers:brainstorming`

## Quick Start

User provides a one-line prompt like:
> "portfolio site for a photographer"
> "landing page for a coffee shop"
> "dashboard for a rowing analytics app"

The harness takes it from there.

---

## Phase 1: Planning

**Agent:** `gan-planner` (model: opus)

1. Ask the user for the one-line prompt if not already provided via `$ARGUMENTS`
2. Dispatch the GAN Planner agent with the prompt
3. The Planner produces a **Product Spec** containing:
   - **Design Direction** — Mood, visual references, aesthetic (e.g., "editorial minimalism with warm tones")
   - **Color Palette** — 6 named colors matching the user's Tailwind convention: background, text, accent, secondary, highlight, muted
   - **Typography** — Serif display font + clean sans-serif body (the user's preference). Specific Google Fonts recommendations
   - **Component Breakdown** — Every section/component with mobile-first wireframe description
   - **Sprint Plan** — Ordered build steps (what to build first, second, etc.)
   - **Evaluation Rubric** — Specific pass criteria for this project (what "good" looks like)

4. **STOP** — Present the spec to the user for review and approval
5. the user can modify any part of the spec before proceeding
6. Only continue to Phase 2 after explicit approval

---

## Phase 2: Generation

**Agent:** `gan-generator` (model: opus)

1. Read the approved Product Spec
2. Set up the project structure (ask the user for framework choice if not specified: Static HTML+Tailwind, Astro, or Next.js)
3. Build iteratively, following the Sprint Plan:
   - Build one sprint step at a time
   - After each step, start a dev server via Claude Preview (`preview_start`)
   - Verify the step renders correctly
   - Hand off to Phase 3 (Evaluation)
4. After receiving Evaluator feedback:
   - Read the feedback carefully
   - Apply specific fixes for each criticism
   - Re-verify via Claude Preview
   - Hand back to Evaluator for re-scoring
5. Continue until Evaluator passes (score >= 7.0) OR the user stops the loop

**Important Generation Rules:**
- Always build mobile-first, then enhance for desktop
- Use the user's 6-color palette convention in Tailwind config
- Create `.bak` backups before each iteration cycle
- Use the `/frontend-design` skill's patterns for implementation quality
- Never use generic AI patterns: no stock gradients, no cookie-cutter card grids, no glassmorphism unless the spec explicitly calls for it

---

## Phase 3: Evaluation

**Agent:** `gan-evaluator` (model: sonnet)

1. Start the dev server if not already running (`preview_start`)
2. Take screenshots at TWO viewports:
   - **Mobile** (375x812) via `preview_resize` with preset "mobile"
   - **Desktop** (1280x800) via `preview_resize` with preset "desktop"
3. Inspect key CSS properties via `preview_inspect`:
   - Typography (font-family, font-size, line-height, letter-spacing)
   - Spacing (padding, margin, gap)
   - Colors (background-color, color, border-color)
   - Transitions (transition, transform)
4. Score on the weighted rubric (see `references/rubric.md`):
   - **Visual Polish** (0.3)
   - **Craft/Detail** (0.3)
   - **Originality** (0.2)
   - **Functionality** (0.2)
5. Each dimension scored 1-10 with specific, actionable feedback
6. Calculate weighted score
7. **If score >= 7.0:** PASS — report final scores to the user
8. **If score < 7.0:** FAIL — generate a prioritized list of improvement tasks, hand back to Generator

**Evaluator Stance:** Be ruthlessly honest. The goal is to push quality up, not to be encouraging. If it looks AI-generated, say so and explain exactly what gives it away.

---

## Loop Control

- **Default threshold:** 7.0 weighted score
- **Max iterations:** 5 (to prevent infinite loops)
- **the user can override:** Change threshold, skip evaluation, or stop the loop at any time
- **Each iteration:** Generator fixes → Evaluator re-scores → repeat or pass

---

## Integration with Existing Workflow

This skill works alongside the user's existing tools:

| Existing Tool | How It Integrates |
|--------------|-------------------|
| `/superpowers:brainstorming` | Use BEFORE this skill to explore approaches. Feed the chosen approach as the GAN prompt |
| `/frontend-design` | Generator uses its patterns for implementation quality |
| `/ui-ux-pro-max` | Can be used for additional design validation alongside the Evaluator |
| `/superpowers:requesting-code-review` | Use AFTER the GAN loop passes for final code quality check |
| Claude Preview | Evaluator uses it for screenshots and CSS inspection |

---

## Output

At the end of a successful run:
1. A fully built project with all files
2. Final evaluation scores (all 4 dimensions + weighted total)
3. Screenshots at both mobile and desktop viewports
4. The Product Spec document (saved in project root as `SPEC.md` for reference)
