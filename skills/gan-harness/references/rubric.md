# GAN Harness Evaluation Rubric

## Scoring Scale

| Score | Meaning |
|-------|---------|
| 1-2 | Broken or fundamentally wrong |
| 3-4 | Functional but clearly amateur or AI-generated |
| 5-6 | Decent but generic — could be any template |
| 7-8 | Distinctive and polished — feels intentional |
| 9-10 | Exceptional — would impress a professional designer |

**Pass threshold: Weighted score >= 7.0**

---

## Dimension 1: Visual Polish (Weight: 0.3)

What makes a site visually polished vs. rough:

### Typography (high impact)
- **9-10:** Clear hierarchy, intentional scale, proper line-heights, letter-spacing on display text, consistent vertical rhythm
- **7-8:** Good hierarchy, mostly consistent, minor spacing issues
- **5-6:** Basic hierarchy exists but feels generic — system fonts or poorly paired Google Fonts
- **3-4:** No clear hierarchy, inconsistent sizes, poor readability
- **1-2:** Typography is broken or illegible

### Color Harmony
- **9-10:** Palette feels cohesive and intentional, accent color used sparingly for impact, good contrast ratios
- **7-8:** Palette works, occasional overuse of accent, contrast is fine
- **5-6:** Colors feel safe/generic, no personality, default-looking
- **3-4:** Colors clash or feel random, poor contrast
- **1-2:** Colors are broken or inaccessible

### Spacing & Layout
- **9-10:** Generous whitespace, consistent rhythm, breathing room between sections, responsive grid feels natural
- **7-8:** Good spacing, mostly consistent, minor crowding or excess
- **5-6:** Spacing feels templated — uniform and predictable
- **3-4:** Crowded or too sparse, inconsistent margins
- **1-2:** Layout is broken

---

## Dimension 2: Craft & Detail (Weight: 0.3)

The difference between "built" and "crafted":

### Hover States & Interactions
- **9-10:** Every interactive element has a thoughtful hover/focus state, transitions are smooth (200-300ms), feels tactile
- **7-8:** Most interactive elements have hover states, transitions present
- **5-6:** Basic hover states (opacity or color change only), default transitions
- **3-4:** Missing hover states on obvious interactive elements
- **1-2:** No interactive feedback at all

### Micro-interactions
- **9-10:** Scroll reveals, button feedback, subtle animations that enhance without distracting
- **7-8:** Some animations present, well-timed
- **5-6:** No animations or only basic fade-ins
- **3-4:** Animations feel jarring or cheap
- **1-2:** Animations are broken or nauseating

### Responsive Behavior
- **9-10:** Mobile layout is purpose-built (not shrunk desktop), touch targets are generous, content priority changes meaningfully between viewports
- **7-8:** Good mobile layout, minor issues with spacing or priority
- **5-6:** Mobile works but clearly an afterthought — same content priority, just stacked
- **3-4:** Mobile has layout breaks or unusable elements
- **1-2:** Mobile is broken

### Attention to Detail
- **9-10:** Border radii are consistent, shadows are subtle and cohesive, icons match the aesthetic, no orphaned text, images are properly sized
- **7-8:** Mostly consistent, 1-2 inconsistencies
- **5-6:** Noticeable inconsistencies in radius, shadow, or icon style
- **3-4:** Sloppy — mixed styles, default browser UI showing through
- **1-2:** Clearly unfinished

---

## Dimension 3: Originality (Weight: 0.2)

Does this feel like a unique creation or an AI template?

### AI-Generic Patterns to Penalize
Automatically deduct 2-3 points if ANY of these are present:
- **Generic gradient hero:** Full-width gradient (especially blue-to-purple) with centered white text
- **Cookie-cutter card grid:** 3 identical cards in a row with icon, title, and description
- **Stock testimonial layout:** Circular avatar + quote + name in a slider
- **Default SaaS pricing table:** 3 columns with "Basic / Pro / Enterprise"
- **Glassmorphism everywhere:** Frosted glass cards for no design reason
- **Excessive rounded corners:** Everything at border-radius: 9999px
- **Generic CTA pattern:** Big button centered under a block of text, every section

### What Originality Looks Like
- **9-10:** Unique layout choices, unexpected compositions, personality in the design, you couldn't tell this was AI-built
- **7-8:** Some unique elements, overall feels intentional rather than templated
- **5-6:** Professional but could be any Tailwind template — nothing memorable
- **3-4:** Clearly AI-generated — follows the "AI website" aesthetic
- **1-2:** Looks like a default framework starter

---

## Dimension 4: Functionality (Weight: 0.2)

Does it actually work?

### Core Function
- **9-10:** Everything works perfectly, no console errors, all links resolve, forms function, images load
- **7-8:** All core features work, 1-2 minor issues (missing alt text, minor console warning)
- **5-6:** Core works but noticeable issues (broken link, image not loading, console errors)
- **3-4:** Major feature is broken (navigation, key CTA, form)
- **1-2:** Page doesn't render or is fundamentally broken

### Performance
- **9-10:** Fast load, no layout shift, images optimized, smooth scrolling
- **7-8:** Reasonable load time, minor shifts
- **5-6:** Slow or janky, unoptimized images
- **3-4:** Very slow, major layout shifts
- **1-2:** Page is unusable due to performance

### Accessibility Basics
- **9-10:** Semantic HTML, proper heading hierarchy, sufficient contrast, keyboard navigable, alt text on images
- **7-8:** Mostly accessible, 1-2 gaps
- **5-6:** Basic HTML structure but missing accessibility features
- **3-4:** Poor semantic HTML, contrast issues
- **1-2:** Completely inaccessible

---

## Weighted Score Calculation

```
weighted_score = (visual_polish * 0.3) + (craft_detail * 0.3) + (originality * 0.2) + (functionality * 0.2)
```

| Weighted Score | Verdict |
|---------------|---------|
| >= 7.0 | PASS — Ship it |
| 6.0-6.9 | CLOSE — 1-2 more iterations should get there |
| 5.0-5.9 | NEEDS WORK — Significant improvements needed |
| < 5.0 | RESTART — Fundamental issues, may need spec revision |
