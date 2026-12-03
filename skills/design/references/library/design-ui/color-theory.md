---
description: Practical colour-system design with OKLCH, tinted neutrals, the 60-30-10 distribution and a palette-generation workflow, with Tailwind and CSS examples.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
# Color Theory: Modern Color System Design

Practical colour-system design using OKLCH, tinted neutrals and perceptual uniformity, with
Tailwind and CSS custom-property examples.

The hues and values below are examples (amber at hue 60 is used throughout only so the examples
agree with each other). When the project has its own palette or tokens, use them; this file is
for building or reasoning about a palette, not for choosing one.

---

## Why OKLCH Over HSL/RGB

Traditional colour models (HSL, HEX, RGB) are not perceptually uniform. A change of `+10` in HSL
lightness looks very different depending on the hue: a yellow at L:60 looks lighter than a blue at
L:60, even though they share the same lightness value.

**OKLCH** (Lightness, Chroma, Hue) is close to perceptually uniform:

| Property | What It Controls |
|----------|-----------------|
| **L** (0–1, or 0–100%) | Perceived lightness, predictable across hues |
| **C** (0 to about 0.4) | Chroma (colourfulness): 0 is gray; the usable maximum depends on hue and lightness |
| **H** (0–360) | Hue angle |

**Practical benefits:**
- Same L value → similar apparent brightness across hues
- Colour scales that actually look like scales (no muddy dark yellows or glaring light blues)
- Contrast is easier to plan: lightness differences predict contrast far better than in HSL,
  though you still need to measure the final pair
- Tinted neutrals derived directly from the palette's hue

Browser support: all current major browsers (Chrome 111+, Firefox 113+, Safari 15.4+).

---

## Tinted Neutrals

A pure gray (`#808080`, `gray-500`) carries no relationship to the rest of the palette. Tinted
neutrals push the gray slightly toward the palette's hue: warm toward amber, cool toward blue, and
so on. Pure grays are still a valid choice when a project wants strict neutrality.

### What a Tint Does

| Pure Neutral | Tinted Neutral | Effect |
|--------------|----------------|--------|
| `oklch(96% 0 0)` | `oklch(96% 0.01 60)` | Warm off-white, feels handmade |
| `oklch(30% 0 0)` | `oklch(30% 0.015 240)` | Cool dark, feels precise and technical |
| `oklch(50% 0 0)` | `oklch(50% 0.02 120)` | Green-tinted gray, organic |

### Implementation in Tailwind (CSS Custom Properties)

```css
/* globals.css: define a hue-tinted neutral scale */
:root {
  /* Example hue: 60 (amber). Set this to the project's own hue. */
  --brand-hue: 60;

  /* Tinted neutral scale */
  --color-neutral-50:  oklch(97% 0.01 var(--brand-hue));
  --color-neutral-100: oklch(94% 0.012 var(--brand-hue));
  --color-neutral-200: oklch(88% 0.014 var(--brand-hue));
  --color-neutral-300: oklch(78% 0.016 var(--brand-hue));
  --color-neutral-400: oklch(65% 0.018 var(--brand-hue));
  --color-neutral-500: oklch(52% 0.018 var(--brand-hue));
  --color-neutral-600: oklch(40% 0.016 var(--brand-hue));
  --color-neutral-700: oklch(30% 0.014 var(--brand-hue));
  --color-neutral-800: oklch(22% 0.012 var(--brand-hue));
  --color-neutral-900: oklch(14% 0.010 var(--brand-hue));
  --color-neutral-950: oklch(9%  0.008 var(--brand-hue));
}
```

```js
// tailwind.config.ts (Tailwind v3 style; in v4 declare these in @theme instead)
colors: {
  neutral: {
    50:  'var(--color-neutral-50)',
    100: 'var(--color-neutral-100)',
    // ...etc
  }
}
```

---

## The 60-30-10 Colour Distribution

A common way to distribute visual weight deliberately:

| Role | Share | What It Is | Example |
|------|-------|-----------|---------|
| **Dominant** | 60% | Backgrounds, large surfaces, structural colour | Tinted neutral background |
| **Secondary** | 30% | Cards, panels, interactive containers | Mid-tone neutral, slightly elevated |
| **Accent** | 10% | CTAs, highlights, emphasis, key data | The accent colour, used sparingly |

**Why it works:** an accent draws attention because it is scarce. When everything is accented,
nothing is. The proportions are a rule of thumb, not a measurement; some directions (maximalist,
playful) deliberately run more colour.

### Common Problems

| Problem | Effect | Fix |
|-----------|---------|-----|
| Accent on half the elements | Tiring, nothing stands out | Reserve the accent for primary actions and key data |
| All neutrals with no accent | Flat, low energy, hard to navigate | Use the accent at the clear action points |
| Three colours at equal weight | No hierarchy | Assign dominant, secondary and accent roles explicitly |

### Tailwind Application

```html
<!-- 60% dominant: background -->
<div class="bg-neutral-950 min-h-screen">

  <!-- 30% secondary: card/panel -->
  <div class="bg-neutral-900 rounded-xl p-6">

    <!-- 10% accent: CTA and key highlight only -->
    <button class="bg-amber-500 text-neutral-950 px-6 py-3 rounded-lg font-semibold">
      Take Action
    </button>

    <!-- Secondary action: neutral, not accent -->
    <button class="bg-neutral-800 text-neutral-200 px-6 py-3 rounded-lg">
      Learn More
    </button>

  </div>
</div>
```

---

## Patterns to Question

Each of these is a common default. When the project or subject calls for one, it is a choice;
these notes are for when nobody decided.

### Pure Black and Pure White

Pure black (`#000000`, `oklch(0% 0 0)`) on pure white (`#ffffff`, `oklch(100% 0 0)`) gives maximum
contrast, which some readers find harsh on large text areas, and it carries no relationship to the
palette.

```css
/* Default: maximum contrast, no tint */
background: #ffffff;
color: #000000;

/* Tinted alternative: still very high contrast, related to the palette */
background: oklch(97% 0.01 60);  /* Warm off-white */
color: oklch(14% 0.01 60);       /* Warm near-black */
```

### Cyan-on-Dark as the Default "Tech" Accent

Cyan (`#00FFFF`, `cyan-400`, `teal-400`) on dark backgrounds is the stock "futuristic tech"
palette. Used without a reason, it signals that no palette decision was made.

```html
<!-- Stock tech palette -->
<span class="text-cyan-400">Active</span>

<!-- Derived from the project's own palette (amber is the running example here) -->
<span class="text-amber-400">Active</span>
```

### Fully Saturated Colours

Maximum-chroma primaries (pure red `#FF0000`, pure blue `#0000FF`) look undesigned and can create
accessibility issues.

```css
/* Very high chroma, harsh */
background: oklch(50% 0.4 30);   /* outside sRGB; the browser clips it */

/* Calibrated: same hue, controlled chroma */
background: oklch(50% 0.18 30);  /* muted, easier to pair */
```

### Rainbow Gradients "For Visual Interest"

A gradient through more than two distant hues rarely reads as intentional unless the direction is
deliberately maximalist or playful.

```html
<!-- Multi-hue gradient used as filler -->
<div class="bg-gradient-to-r from-purple-500 via-pink-500 to-orange-500">

<!-- Single-hue gradient: controlled -->
<div class="bg-gradient-to-b from-amber-600 to-amber-900">
```

---

## OKLCH Palette Generation Workflow

Use this when there is no palette yet, or when extending one. With an existing palette, start
from its hue and lightness values instead of step 1.

1. **Identify the hue**: what hue (0–360) suits the subject?
   - Amber (60): warm, handmade, premium
   - Blue (240): technical, trustworthy, precise
   - Green (140): organic, growth, natural
   - Red (20): bold, urgent, high energy

2. **Set chroma for the accent**: start at C 0.18 for refined, 0.25 for vivid, 0.35 for intense.

3. **Generate a tinted neutral scale**: C 0.01–0.02 pulls the neutrals toward the hue.

4. **Verify contrast**: 4.5:1 for normal text, 3:1 for large text (at least 24px, or about
   18.7px bold) and for UI components. Measure in DevTools or a contrast checker; OKLCH makes
   this predictable, not automatic.

5. **Apply roles**: map scale values to dominant, secondary and accent.

### Quick Palette Template

```css
:root {
  /* Step 1: hue (example) */
  --hue: 60; /* Amber */

  /* Step 2: accent scale */
  --accent-light: oklch(85% 0.14 var(--hue));
  --accent-base:  oklch(70% 0.18 var(--hue));
  --accent-dark:  oklch(55% 0.16 var(--hue));

  /* Step 3: tinted neutral scale */
  --surface-1: oklch(97% 0.01 var(--hue));  /* 60% dominant */
  --surface-2: oklch(92% 0.012 var(--hue)); /* 30% secondary */
  --surface-3: oklch(86% 0.014 var(--hue)); /* Borders */

  /* Text */
  --text-primary:   oklch(14% 0.01 var(--hue));
  --text-secondary: oklch(40% 0.015 var(--hue));
  --text-muted:     oklch(50% 0.01 var(--hue));
}
```

A note on `--text-muted`: L 50% on the 97% surface comes out at about 5.5:1, so it works for body
text. L 60% (a common choice for "muted") comes out at about 3.6:1 on that surface and suits only
large text. Check the exact pair after you change any value.

---

## Related

- [ai-slop-test.md](ai-slop-test.md): colour defaults to question (cyan on dark, full saturation, purple gradients)
- [design_system_starters.md](design_system_starters.md): starter templates with semantic colour systems
- [aesthetic-directions.md](aesthetic-directions.md): colour by aesthetic direction
- [fatal_flaws.md](fatal_flaws.md): contrast failures as fatal flaws
