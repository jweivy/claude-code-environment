---
paths:
  - "**/*.html"
  - "**/*.css"
  - "**/*.tsx"
  - "**/*.jsx"
  - "**/*.vue"
  - "**/*.svelte"
---

# Mobile-Specific Lessons (Hard-Won)

These patterns were learned through real debugging on the user's projects:

- **Mobile menu must be OUTSIDE `<nav>`** — If the nav uses `backdrop-filter` when scrolled, nesting the menu inside creates a WebKit compositing bug that makes backgrounds transparent on iOS.
- **Never use `touch-action: pan-x`** — It blocks vertical scrolling and traps users in horizontal scroll sections.
- **Separate mobile/desktop layouts for complex components** — Use `md:hidden` / `hidden md:block` rather than trying to make one layout work at all sizes (e.g., hours display: compact card on mobile, big editorial numbers on desktop).
- **Test from different scroll positions** — Mobile bugs often only appear when the page is scrolled (navbar state changes, sticky elements kick in).
- **Use inline styles for critical mobile elements** — Tailwind CDN custom classes can fail to render on mobile. Use `style=""` with hardcoded hex for backgrounds, borders, and colors on mobile menu panels.
