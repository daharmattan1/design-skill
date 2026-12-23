---
description: A detection reference for design defaults nobody chose (the looks that make a page read as machine-made), with a quick scan, a full taxonomy by category and a worked before and after.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
<!-- Adapted in part from Anthropic's frontend-design skill (https://github.com/anthropics/skills), Apache-2.0. Modified. See NOTICE.md. -->
# AI Slop Test

A reference for spotting generic, unmemorable patterns that make a page read as machine-made to an
experienced designer or user.

**The frame for everything below: slop is a default nobody chose.** Every pattern listed here is
a legitimate choice somewhere. A look the subject or the project calls for is a choice, not slop:
if the project's rules or existing site use Inter, a centered hero or a dark background with one
bright accent, that is the project's look and you keep it. A pattern is a finding only when it
appears because nothing else was decided, on a subject whose world would have suggested something
else.

It extends the default-look taxonomy in [aesthetic-directions.md](aesthetic-directions.md) and
the anti-pattern section of [fatal_flaws.md](fatal_flaws.md). In a review, each hit is a finding
with evidence (the element, the value) and the reason it reads as a default here; a page with no
hits is a clean result.

---

## The Primary Question

Before the checklist, ask one question:

> **"Would someone immediately take this for AI-generated?"**

If yes, use the lists below to name the specific defaults responsible, so the fix can target them
rather than restyling everything.

---

## Current AI-Default Looks

_Source: [Anthropic frontend-design](../../vendor/anthropic-frontend-design/frontend-design.md) (Apache-2.0).
These are specific current defaults. What makes them slop is that they appear **regardless of
subject**._

Machine-made design currently clusters around a few looks. When a design lands on one of these
**without the subject, the user or the project calling for it**, it is a default, not a choice:
revisit the axes nobody decided.

1. **Warm cream + serif + terracotta**: a near-`#F4F1EA` cream background, a high-contrast serif
   display face, and a single terracotta/rust accent.
2. **Near-black + one acid accent**: a near-black background with a single bright acid-green or
   vermilion accent.
3. **Broadsheet**: hairline rules, zero border-radius, dense newspaper-like columns.
4. **The card kit**: everything cut into identical rounded cards, one radius whatever the hierarchy,
   the same soft grey shadow under each, gradient washes as decoration.
5. **Template chrome**, the same on every subject: a spaced-out capitals label above each heading,
   facts joined by middle dots, labels built as a word, a dash and a fragment, a tinted near-black
   standing in for black, monospace for small data labels, an arrow after link and button text.

All of them are legitimate when asked for or when the subject suggests them. The tell is when they
appear on a subject whose world would have suggested something else.

---

## Quick 30-Second Scan

Eleven red flags from Impeccable's taxonomy, then three about type. Each is worth a look; each becomes a finding only
when nothing in the subject or the project explains it.

| # | Red Flag | Why it often reads as a default |
|---|----------|-------------|
| 1 | **Purple/violet gradient on white** | The best-known machine-made cliché. Signals template, not craft. |
| 2 | **Gradient text** (`text-transparent` + `bg-clip-text`) | Extremely common on generated landing pages. |
| 3 | **Glassmorphism panels** (`backdrop-blur` + `bg-white/10`) | Attractive in isolation, overused to exhaustion. |
| 4 | **Nested cards** (card inside a card inside a card) | Suggests hierarchy could not be made any other way. |
| 5 | **Hero metric boxes** (large stat + tiny label, e.g. "98% Satisfaction") | Every generic product hero looks identical with these. |
| 6 | **Cyan/teal on dark backgrounds** as primary accent | The stock "futuristic tech" palette. |
| 7 | **Rounded rectangle + drop shadow** as the only container shape | No shape language of its own. |
| 8 | **Bouncy spring animations** on every element entrance | A default animation preset, not intentional motion. |
| 9 | **A stock sans (Inter, Roboto, Arial, system-ui) as the only typeface**, on a project with no type rules of its own | The most common web fonts; chosen by default far more often than on purpose. If the project already uses one, it is the project's choice: keep it. |
| 10 | **Fully saturated colours** (pure red, blue, green) | Harsh and unrefined; suggests no colour system. |
| 11 | **Everything centered, everything equal** | No hierarchy, no flow, no visual story. |

Three more from Anthropic's guide, which calls them the commonest tells in the type itself:

| # | Red Flag | Why it often reads as a default |
|---|----------|-------------|
| 12 | **A small label above every heading**, often in spaced-out capitals | It names the section the heading is about to name. |
| 13 | **One headline word picked out** in colour, italics or weight | The same trick on every page, whatever the headline says. |
| 14 | **All-capitals labels** throughout | Shouts the least important words on the page. |

**Result:** any hit with no reason behind it is worth fixing; name it with the element and value.

---

## Full Taxonomy

The left column is what a default looks like. The right column is one deliberate alternative,
not the only one. Where the project has its own rule, the rule wins.

### Typography

| Default signal | Deliberate alternative |
|---------------|------------------------|
| Inter for all text, on a project with no type rules | A display + body pairing chosen for the subject |
| System font stack as "safe default" | System fonts as a deliberate raw or utilitarian choice |
| Same font size throughout | Clear type scale with real contrast (e.g. 72px hero + 16px body) |
| Only Regular and Bold weights | Weights chosen for the roles they play (e.g. 300–800 where the face has them) |
| Gradient text effects | Typographic colour used as a brand element, not decoration |
| All caps applied generically | Uppercase or small caps used for a specific role, with tracking |

---

### Color

| Default signal | Deliberate alternative |
|---------------|------------------------|
| Purple gradient on white | A hue that reflects the brand or subject |
| Cyan/teal as "tech accent" | An accent derived from the actual colour system |
| Blue-500 for all interactive elements | A system where interaction cues are distinct from brand cues |
| Equal visual weight across 3+ colours | One dominant + one sharp accent + neutrals |
| Fully saturated primaries | Calibrated colours (e.g. set in OKLCH) with controlled chroma |
| Stock gray backgrounds (`gray-50`, `gray-100`) picked by default | Neutrals tinted toward the palette, or a background chosen for the subject |
| Rainbow gradient "for visual interest" | Monochrome or limited palette |
| One blue text line inside a black list (even for "emphasis") | Keep text colour consistent; shift only the bullet or marker colour for emphasis. Blue text reads as a link |

For OKLCH-based colour theory, see [color-theory.md](color-theory.md).

---

### Layout

| Default signal | Deliberate alternative |
|---------------|------------------------|
| Centered hero → 3-column features → CTA, whatever the content | Layout that follows the content's rhythm |
| Every section full width with the same padding | Varied widths that pace the page (breakout, inset, offset) |
| Rounded rectangles for every container | Shape language matching the direction |
| Even padding on all sections | Spacing that groups and separates on purpose (tight where related, generous between ideas) |
| Nested cards (card > card > card) | Direct content presentation with typographic hierarchy |
| Hero metric boxes (big number + small label) | Proof shown where it is relevant: a quote, a process, a real result |
| Everything centered horizontally | A clear anchor (often left-aligned) with a reading path |
| Stacked centered footer slab (several text blocks all center-aligned) | Left-align body-text blocks; reserve centering for single short lines |

---

### Component

| Default signal | Deliberate alternative |
|---------------|------------------------|
| Glassmorphism card (blur + semi-transparent) | A solid card with a clear type hierarchy and intentional colour |
| Drop shadow on every element | Elevation only where depth means something |
| Icon + text + card = standard feature grid | A presentation that fits the content: timeline, alternating rows, bento, a table |
| Standard modal with blurred overlay for everything | Slide-in panel, inline expansion or popover where the task suits it |
| Pill badges everywhere | Inline indicators, icon-only status, or colour-coded rows |

---

### Motion

| Default signal | Deliberate alternative |
|---------------|------------------------|
| Everything bounces in (`ease-spring`) | Orchestrated staggered reveal with a chosen easing curve |
| 300ms ease-in-out on every element | Duration and easing matched to element type and importance |
| Parallax for decoration only | Parallax that reveals information or tells a visual story |
| Hover scale on every clickable element | Selective hover feedback: underline, colour shift, or icon motion |
| Every section fades and slides up on scroll | One orchestrated moment, or motion only where it answers an action |
| No reduced-motion support | Full `motion-safe:` / `motion-reduce:` alternative |

For timing, see [animation-patterns.md](animation-patterns.md).

---

## Before/After: The Most Common Default

The "generic product hero" looks like this.

**Before (defaults throughout):**
```html
<section class="py-20 bg-gradient-to-r from-purple-500 to-blue-500">
  <div class="container mx-auto text-center">
    <h1 class="text-5xl font-bold text-white font-inter">
      The Future of Work
    </h1>
    <p class="text-white/80 mt-4 text-xl">
      AI-powered platform for modern teams
    </p>
    <div class="flex justify-center gap-6 mt-12">
      <div class="bg-white/20 backdrop-blur-md rounded-xl p-6 text-center text-white">
        <div class="text-4xl font-bold">98%</div>
        <div class="text-sm">Satisfaction</div>
      </div>
      <!-- 2 more metric boxes -->
    </div>
  </div>
</section>
```

**After (one deliberate direction):** this is one possible direction for an invented subject, a
small independent bike-repair workshop, chosen to show decisions being made. It is not a target
look. With a project of its own, the project's fonts, colours and layout rules replace every
choice here.

```html
<section class="bg-lime-50">
  <div class="mx-auto max-w-6xl px-4 py-16 lg:grid lg:grid-cols-[3fr_2fr] lg:gap-16">
    <div>
      <h1 class="text-5xl lg:text-7xl font-bold text-green-950 leading-none">
        Bring it in by ten. Ride it home tonight.
      </h1>
      <p class="mt-8 max-w-lg text-xl leading-relaxed text-green-950">
        Punctures, brakes and gears are done the same day. Two mechanics, and they will tell you
        what does not need replacing.
      </p>
    </div>
    <table class="mt-12 w-full text-left text-lg text-green-950 lg:mt-0">
      <caption class="pb-4 text-left font-bold">What it costs</caption>
      <tbody>
        <tr class="border-t border-green-950"><th scope="row" class="py-3 font-normal">Puncture</th><td class="text-right">&pound;14</td></tr>
        <tr class="border-t border-green-950"><th scope="row" class="py-3 font-normal">Brake service</th><td class="text-right">&pound;32</td></tr>
        <tr class="border-t border-green-950"><th scope="row" class="py-3 font-normal">Wheel trued</th><td class="text-right">&pound;22</td></tr>
      </tbody>
    </table>
  </div>
</section>
```

**What changed:** the headline is a promise only this shop could make. The price list is the main
object, because the price is what someone with a broken bike came to find out. The headline and the
list share the row, so there is something to look at besides text. There is no label above the
heading, no word picked out in colour, and no row of made-up numbers. The prices are invented here;
on a real page they come from the shop.

---

## Practical Workflow

### 30-Second Scan

1. Look at the page rendered at 1440 and 375 wide (screenshots if you can get them; otherwise
   work from source and say so).
2. Run the 14 red flags above.
3. Ask: "Would I know who made this? Could it be anyone?"

### If Red Flags Are Found

1. Check whether the subject, the user or the project explains the pattern. If so, it is a
   choice: leave it.
2. Otherwise, name the category (Typography / Color / Layout / Component / Motion) and the
   element.
3. Propose the deliberate alternative that fits this subject, and re-check that the page now has
   a specific character.

### "Would You Remember It Tomorrow?" Questions

- Could this be confused with a competitor's site? If so, look for one element that only this
  subject could have (see "One Memorable Element" in
  [aesthetic-directions.md](aesthetic-directions.md)).
- Does it look like a bought template? If so, find the pattern that was used by default and
  replace it with one that follows the content.
- Would a visitor remember it tomorrow? If not, ask what the subject offers that the page is
  not yet showing.

These are prompts, not quotas: a quiet page that does its job and fits its subject passes.

---

## Related

- [fatal_flaws.md](fatal_flaws.md): what makes a UI not ready to ship; default-looking design is one category
- [aesthetic-directions.md](aesthetic-directions.md): vocabulary for deliberate alternatives
- [validation_protocol.md](validation_protocol.md): the full review loop
- [color-theory.md](color-theory.md): OKLCH colour systems instead of saturated stock palettes
- [animation-patterns.md](animation-patterns.md): motion timing instead of bouncy defaults
