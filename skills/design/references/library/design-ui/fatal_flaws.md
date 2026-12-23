---
description: Fatal flaws and anti-patterns for web UI (accessibility, missing states, mobile, responsive breakage, default-looking design, dark mode), with before and after code and per-item pass, fail or not checked lists.
---
# Fatal Flaws & Anti-Patterns

Criteria that make a UI not ready to ship, whatever its other qualities. A fatal flaw is a finding
tied to evidence (an element, a value, a screenshot), never a guess. An item you could not test is
"not checked", not a failure, and a design with no flaws found is a clean result.

The code below is example structure written in Tailwind. Restyle it to the project's own tokens.
Where a project's rules say otherwise (a deliberately light-only site, its own type stack), the
project's rules win.

---

## Quick Check (12 Items)

Mark each item **pass**, **fail** or **not checked**. Any fail is a finding to fix before
delivery; "not checked" items are reported as such, with the reason.

1. [ ] **Accessibility:** Text contrast at least 4.5:1 (3:1 for large text: at least 24px, or about 18.7px bold)
2. [ ] **Accessibility:** All interactive elements keyboard-accessible
3. [ ] **Responsive:** Mobile layout explicitly defined
4. [ ] **Responsive:** Touch targets large enough on mobile (WCAG 2.2 AA minimum 24×24px; 44×44px recommended)
5. [ ] **States:** Loading state defined for async actions
6. [ ] **States:** Error state defined for failures
7. [ ] **States:** Empty state defined where applicable
8. [ ] **Typography:** Matches the project's own type stack, with no fonts outside it. When the project has no type rules, a stock default (Inter, Roboto, Arial, system-ui) used only because nothing was chosen reads as a default; if the project already uses one of those, using it is correct
9. [ ] **Layout:** Follows the content rather than a stock template (see [ai-slop-test.md](ai-slop-test.md))
10. [ ] **Defaults:** No unexplained default-look red flags (see [ai-slop-test.md](ai-slop-test.md))
11. [ ] **Implementation:** Code provided in the project's own classes or tokens (Tailwind, CSS variables, whatever it uses), ready to paste
12. [ ] **Rendered check:** The output was looked at as rendered pixels, not only read as source

The count of passes is not a verdict. Report each fail and each "not checked" item by name.

---

## Structure Is Not Appearance: The Text-vs-Render Gap

Structural checks are not visual checks. Hex codes present in the source, a clean lint, a search
that finds the expected strings, extracted text that matches the copy: none of these show what a
person sees. If you have not looked at the rendered result, you have not verified how it looks.

Typical ways the gap shows up:
- An emoji or special character in the source renders as an empty box because the font has no
  glyph for it.
- Every palette colour is present in the CSS, but one text element is invisible because the
  background behind it changed.
- A string is found in the source, but on screen it wraps or hyphenates across a broken element
  boundary.
- A size or spacing value is correct in CSS, yet an element crowds the edge because a short last
  word wrapped onto its own line.

**Before calling visual output ready:**
1. Render it (a screenshot at 375 and 1440 wide; the skill's `scripts/capture.mjs` does this) and
   look at the image itself.
2. For claims that depend on exact edges, alignment or colour, check the pixels, not a zoomed
   impression.
3. Scan the source for non-ASCII characters (emoji, special dashes, symbols) and confirm each one
   renders with the chosen font.

When you cannot render, say "judged from source, not rendered" and mark the visual items "not
checked". Never report a visual item as passed from source alone.

---

## Fatal Flaws

A design with any of these, confirmed, is not ready to ship.

### 1. Accessibility Violation

**Why it matters:** excludes users, creates legal exposure, damages trust.

| Detection | Threshold |
|-----------|-----------|
| Text contrast | Below 4.5:1 for normal text; below 3:1 for large text (at least 24px, or about 18.7px bold) |
| Interactive elements | No visible focus state |
| Form inputs | Missing labels or `aria-label` |
| Images | Missing `alt` text |
| Touch targets | Below 24×24px (WCAG 2.2 AA); 44×44px is the recommended size |

**Before (fatal):**
```html
<!-- Low contrast, no focus state, tiny touch target -->
<button class="text-gray-400 bg-gray-100 p-1 text-xs">
  Submit
</button>
```

**After (fixed):**
```html
<!-- Proper contrast, focus ring, adequate size -->
<button class="text-gray-900 bg-gray-100 px-6 py-3 text-base
               focus:outline-none focus-visible:ring-2 focus-visible:ring-blue-500
               hover:bg-gray-200 transition-colors">
  Submit
</button>
```

---

### 2. Missing Critical States

**Why it matters:** users can't tell what is happening.

| Required State | When Needed |
|----------------|-------------|
| **Loading** | Any async action (form submit, data fetch) |
| **Error** | Any action that can fail |
| **Empty** | Any list/grid that can be empty |
| **Disabled** | Any conditionally available action |

**Before (fatal):**
```html
<!-- Button with no loading state -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg">
  Save Changes
</button>
```

**After (fixed):**
```html
<!-- Default state -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg
               hover:bg-blue-700 transition-colors">
  Save Changes
</button>

<!-- Loading state -->
<button disabled class="bg-blue-600/75 text-white px-6 py-3 rounded-lg
                        cursor-wait flex items-center gap-2">
  <svg class="animate-spin h-5 w-5" viewBox="0 0 24 24" aria-hidden="true">
    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" fill="none"/>
    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"/>
  </svg>
  Saving...
</button>

<!-- Error feedback -->
<div class="p-4 bg-red-50 border border-red-200 rounded-lg" role="alert">
  <p class="font-medium text-red-800">Save failed</p>
  <p class="text-sm text-red-700 mt-1">Please check your connection and try again.</p>
</div>
```

---

### 3. Default-Look Design

**Why it matters:** a page built from defaults nobody chose is generic and forgettable, and fails
to say anything about its subject.

This is a finding only when the pattern appears without a reason. If the subject, the user or the
project calls for it, it is a choice. For the full detection list, use
[ai-slop-test.md](ai-slop-test.md) (11 red flags plus a taxonomy).

| Detection Signal | Problem |
|------------------|---------|
| A font outside the project's own type stack; or, when the project has no type rules, a stock default (Inter/Roboto/Arial/system-ui) used without a reason | Off-system, or unchosen |
| Purple gradient on white | Stock machine-made cliché |
| Gradient text (`text-transparent` + `bg-clip-text`) | Overused landing-page cliché |
| Glassmorphism panels (`backdrop-blur` + `bg-white/10`) | Stock "tech" cliché |
| Nested cards (card inside a card) | Hierarchy made by boxes instead of type and space |
| Hero metric boxes (big stat + small label) | Every generic product hero looks identical |
| Centered hero → 3-column features, whatever the content | Template structure |
| Rounded rectangles everywhere | No shape language |
| Generic stock photography | Feels impersonal |

**Before (defaults):**
```html
<!-- Generic template design -->
<section class="py-20 bg-gradient-to-r from-purple-500 to-blue-500">
  <div class="container mx-auto text-center">
    <h1 class="text-4xl font-bold text-white font-sans">
      Welcome to Our Platform
    </h1>
    <p class="text-white/80 mt-4">
      The best solution for all your needs
    </p>
  </div>
</section>
```

**After (one deliberate direction):** this example is for an invented subject (a neighbourhood
pottery studio) and makes its own font and colour choices because it has no project rules to
follow. When the project has fonts and colours of its own, use those instead.

```html
<section class="bg-orange-100">
  <div class="mx-auto max-w-6xl px-4 py-16 lg:grid lg:grid-cols-2 lg:items-end lg:gap-16">
    <h1 class="text-5xl lg:text-7xl font-bold text-stone-950 leading-none">
      Throw your first bowl this weekend
    </h1>
    <div class="mt-8 lg:mt-0">
      <p class="text-xl leading-relaxed text-stone-900">
        Six people, six wheels, two hours. Your bowl goes in Friday's kiln and is ready the week
        after.
      </p>
      <a href="#" class="mt-6 inline-block bg-stone-950 px-6 py-4 text-lg font-bold text-white">
        See this weekend's classes
      </a>
    </div>
  </div>
</section>
```

---

### 4. No Mobile Design

**Why it matters:** a large share of visitors arrive on a phone, often most of them.

| Detection | Problem |
|-----------|---------|
| Only `lg:` or `xl:` breakpoints with a broken base layout | Desktop-only thinking |
| Fixed widths without responsive fallbacks | Horizontal scroll on mobile |
| No stacking for multi-column | Content overlap |
| Hover-dependent interactions | Unusable on touch |

**Before (fatal):**
```html
<!-- Desktop-only layout -->
<div class="flex gap-12">
  <aside class="w-64">Sidebar</aside>
  <main class="flex-1">Content</main>
  <aside class="w-80">Right panel</aside>
</div>
```

**After (fixed):**
```html
<!-- Mobile-first responsive layout -->
<div class="flex flex-col lg:flex-row lg:gap-12">
  <!-- Mobile: full width, stacked -->
  <!-- Desktop: sidebar layout -->
  <aside class="w-full lg:w-64 order-2 lg:order-1 mt-8 lg:mt-0">
    Sidebar
  </aside>
  <main class="flex-1 order-1 lg:order-2">
    Content
  </main>
  <aside class="w-full lg:w-80 order-3 mt-8 lg:mt-0">
    Right panel
  </aside>
</div>
```

---

### 5. Broken Responsive Behavior

**Why it matters:** the page is unusable at some screen sizes.

| Detection | Problem |
|-----------|---------|
| Text overflow | Content spills outside its container |
| Horizontal scroll | Layout wider than the viewport |
| Overlapping elements | Z-index or positioning issues |
| Tiny touch targets | Buttons too small on mobile |
| Hidden content | Important information disappears |

**Before (fatal):**
```html
<!-- Fixed width causes horizontal scroll -->
<div class="w-[1200px] mx-auto">
  <div class="grid grid-cols-4 gap-6">
    <!-- Cards overflow on mobile -->
  </div>
</div>
```

**After (fixed):**
```html
<!-- Fluid width with responsive grid -->
<div class="w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
  <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6">
    <!-- Cards stack responsively -->
  </div>
</div>
```

---

### 6. No Dark Mode Decision

**Why it matters:** hard-coded colours with no theming make the system hard to extend and can
glare in low light.

A light-only (or dark-only) site is a valid decision. The flaw is not "no dark mode"; it is
having made no decision, so that colours are scattered literals and a future theme is impossible.

| Detection | Problem |
|-----------|---------|
| Hard-coded white backgrounds everywhere | Glaring in dark environments; no theme hook |
| No `dark:` variants and no stated light-only decision | System preference ignored by accident |
| No CSS custom properties or tokens | Can't theme |
| Black text on an assumed white | Invisible if a dark theme is ever applied |

**Before:**
```html
<!-- Hard-coded colours, no dark mode -->
<div class="bg-white text-gray-900 border-gray-200">
  <h2 class="text-black">Title</h2>
  <p class="text-gray-600">Description</p>
</div>
```

**After:**
```html
<!-- Supports light and dark mode -->
<div class="bg-white dark:bg-gray-900 text-gray-900 dark:text-gray-100
            border-gray-200 dark:border-gray-700">
  <h2 class="text-gray-900 dark:text-white">Title</h2>
  <p class="text-gray-600 dark:text-gray-400">Description</p>
</div>
```

---

## Moderate Anti-Patterns

Fix during iteration; these alone do not stop a release:

| Anti-Pattern | Detection | Impact | Fix |
|--------------|-----------|--------|-----|
| **Inconsistent spacing** | Values that follow no scale (e.g. 13px, 18px, 22px mixed) | Visual noise | Use the project's spacing scale; with none, a 4px or 8px scale (4, 8, 12, 16, 24, 32...) |
| **Typography chaos** | 6+ different font sizes | Hard to scan | Use 4-5 sizes from a scale |
| **Colour overload** | 8+ distinct colours | No hierarchy | Limit to 3-4 primary colours + neutrals |
| **Animation overuse** | Everything moves | Distracting, slow | Animate only key moments |
| **Missing reduced motion** | No `prefers-reduced-motion` handling | Accessibility issue | Add `motion-safe:` / `motion-reduce:` variants |
| **Hover-only feedback** | No affordance until hover | Poor discoverability | Show clickable styling by default |

---

## Pre-Delivery Checklist

### Fatal Flaw Check

Mark each **pass**, **fail** or **not checked**.

- [ ] **A11y:** Contrast ratios measured (browser DevTools or a contrast checker)
- [ ] **A11y:** Keyboard navigation works (Tab through all interactive elements)
- [ ] **A11y:** Focus indicators visible (`focus-visible:ring-2` or equivalent)
- [ ] **States:** Loading spinner/skeleton for async actions
- [ ] **States:** Error message with a recovery action
- [ ] **States:** Empty state with guidance
- [ ] **Responsive:** Rendered and checked at 375px wide
- [ ] **Responsive:** Tablet layout checked at 768px width
- [ ] **Responsive:** Touch targets large enough (24×24px minimum, 44×44px recommended)
- [ ] **Typography:** Uses the project's own type stack; with no type rules, a pairing chosen for the subject rather than a stock default
- [ ] **Layout:** Structure follows the content, not a stock template
- [ ] **Dark mode:** Either supported, or light-only (or dark-only) as a stated decision

### Quality Rubric

Score each dimension 0, 1 or 2 to order the findings. The score orders findings, it does not
approve the page. Clearing every confirmed fatal flaw is the floor before handing off; the user
(or opt-in strict review) decides whether the page is ready.

| Dimension | 0 (Missing) | 1 (Partial) | 2 (Complete) |
|-----------|-------------|-------------|--------------|
| **Visual hierarchy** | No clear focus | Some structure | Clear reading path |
| **Accessibility** | Fatal violations | Minor issues | Meets WCAG 2.2 AA as far as tested |
| **Consistency** | Random spacing/colours | Mostly systematic | Design system applied |
| **Responsiveness** | Desktop only | Breakpoints defined | All sizes polished |
| **Implementation** | Vague description | Some code | Ready to paste, in the project's own classes or tokens |

Any dimension at 0 is a finding to fix. Report the dimensions, not a total.

---

## Red Flag Indicators

Worth stopping to look at:

| Red Flag | Problem | Fix |
|----------|---------|-----|
| "Make it pop" as the only direction | Vague | Ask, or decide and state, what should stand out |
| All text the same size | No hierarchy | Apply a type scale |
| Everything centered | No visual flow | Give the page an anchor and a reading path |
| Rainbow colours | No cohesion | Limit to the palette plus one accent |
| Animations everywhere | Performance, distraction | Animate only meaningful moments |
| No whitespace | Cramped, unreadable | Increase spacing along the project's scale |
| Stock photo overload | Generic, impersonal | Real imagery of the subject, illustration or no image |

---

## Default-Look Quick Reference

### Overused → Alternatives (projects with no rules of their own only)

These swaps apply only when the project has no fonts, palette or layout rules of its own. When it
has its own type stack, use it, even if it is Inter: replacing a project's own fonts is itself a
fatal flaw.

| Overused default | Possible alternative |
|------------------|------------------------|
| **Font:** Inter, chosen by default | A face picked for the subject; for example Space Grotesk, Outfit or Plus Jakarta Sans |
| **Font:** Roboto, chosen by default | For example DM Sans, Satoshi or Manrope |
| **Layout:** Centered hero for everything | Off-center hero with a visual anchor, where the content suits it |
| **Layout:** 3-column features for everything | Bento grid, alternating rows, a list or a table, whichever fits the content |
| **Colour:** Purple/blue gradient | One colour drawn from the subject, plus neutrals |
| **Shape:** All rounded corners | A shape language chosen for the direction |
| **Background:** Plain white, by default | A tinted neutral, or white on purpose |
| **Animation:** Fade in on everything | Staggered entrance or clip reveal on the few things that matter, or none |

### Quick Questions

1. Could this be confused for a different company's site? If so, what would make it specific to
   this subject?
2. Does it look like a bought template? If so, which pattern was used by default?
3. Would a visitor remember it tomorrow? If not, what does the subject offer that the page is not
   showing?

These are prompts for findings, not a quota. A quiet page that fits its subject passes.

### Fidelity Test (adapting from an existing site)

When the user says "take X from the website", that means: read the source component or HTML,
extract the data and copy verbatim, and rebuild it faithfully in the new place. Not "inspired
by"; faithful.

**Check:**
1. Did you read the actual source component (JSX/TSX/HTML)?
2. Did you extract the exact data (labels, descriptions, states)?
3. Did you keep the exact intro or framing copy?
4. Does the adapted version use the same visual language (chrome, status indicators, badges)?

If any answer is no, the adaptation is not faithful enough.

---

## Related

- [ai-slop-test.md](ai-slop-test.md): default-look detection (11 red flags + full taxonomy)
- [component-library.md](component-library.md): reference components
- [accessibility-guide.md](accessibility-guide.md): WCAG 2.2 details
- [design_archetypes.md](design_archetypes.md): project-type templates
- [validation_protocol.md](validation_protocol.md): the full review loop
