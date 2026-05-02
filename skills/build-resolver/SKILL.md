---
name: build-resolver
description: Diagnoses and fixes build/dev server errors in web projects (Next.js, Astro, Vite, Tailwind, npm)
model: sonnet
---

# Build Error Resolver

A dedicated skill for diagnosing and fixing build failures. Faster than general debugging because it knows the user's web stack and common failure patterns.

## When to Use

- Build command (`npm run build`, `npm run dev`, `astro build`, etc.) fails
- Vercel deployment build fails but local works (or vice versa)
- Dev server crashes or won't start
- TypeScript compilation errors blocking build

## Process

### Step 1: Capture the Error

Read the full error output. If the user hasn't provided it, run the build command to reproduce:

```bash
npm run build 2>&1 | head -100
```

### Step 2: Classify the Error

Determine which category the error falls into:

| Category | Signals | Common Fix |
|----------|---------|------------|
| **Dependency conflict** | `ERESOLVE`, `peer dep`, `Could not resolve` | Delete lock + node_modules, reinstall |
| **Missing dependency** | `Cannot find module`, `Module not found` | `npm install <package>` |
| **Config error** | `Invalid configuration`, config file path in trace | Fix config file syntax/values |
| **Type error** | `TS2xxx`, `Type X is not assignable` | Fix type annotations or add `as` cast |
| **Syntax error** | `SyntaxError`, `Unexpected token` | Fix the syntax at the line indicated |
| **Version mismatch** | `not compatible with`, `requires X but found Y` | Align versions in package.json |
| **Import error** | `Cannot use import`, `require is not defined` | Fix ESM/CJS mismatch in config |
| **Env var missing** | `undefined`, config reads from `process.env` | Add to `.env` or `.env.local` |
| **Vercel vs local** | Works locally, fails on Vercel (or vice versa) | Check Node version, env vars, build command differences |

### Step 3: Investigate

Based on the category, check the relevant files:

- **Always read:** `package.json`, the error-referenced file
- **Dependency issues:** `package-lock.json` or `pnpm-lock.yaml`, check for duplicate packages
- **Config issues:** `next.config.js/ts`, `astro.config.mjs`, `vite.config.ts`, `tailwind.config.js/ts`, `tsconfig.json`
- **Vercel issues:** `vercel.json` or `vercel.ts`, check `engines` field in package.json, compare with Vercel build logs
- **Env issues:** `.env`, `.env.local`, `.env.production`, check `.gitignore`

### Step 4: Fix

Apply the fix. Be surgical — change only what's needed.

**Common fix patterns for the user's stack:**

**Next.js:**
- `next.config.js` → `next.config.ts` migration issues: check export format
- App Router: `'use client'` directive missing on components using hooks
- Image optimization: `remotePatterns` instead of deprecated `domains`

**Astro:**
- Integration not in `astro.config.mjs` integrations array
- Missing `client:load` or `client:visible` on interactive components
- Content collections schema mismatch

**Tailwind:**
- `content` paths don't match actual file locations
- Custom colors defined in `theme.extend` but used without the prefix
- Purge removing classes used only in JS-generated markup

**Vite:**
- `optimizeDeps.include` needed for CJS dependencies
- Path aliases not matching between `vite.config` and `tsconfig`

**npm/pnpm:**
- `--legacy-peer-deps` as last resort for peer dep conflicts
- `npm dedupe` to resolve version conflicts
- Check if `node_modules/.cache` needs clearing

### Step 5: Verify

Re-run the exact build command that failed. Confirm it passes.

```bash
npm run build
```

If it fails again with a **different** error, go back to Step 2 with the new error. If it fails with the **same** error, escalate to the user with a clear diagnosis of what you tried and why it didn't work.

### Step 6: Report

Brief summary:
- What the error was (one line)
- What caused it (one line)
- What you fixed (one line)
- Whether the build now passes

Do NOT give a lengthy explanation. the user can read the diff.
