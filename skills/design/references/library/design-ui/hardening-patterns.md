---
description: Resilience patterns for production UI (text overflow, extreme data counts, missing images, translation length, right-to-left, locale formatting, error recovery) with an edge-case checklist and defensive CSS.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
# Hardening Patterns

Resilience patterns for production UI. A design that only works with perfect data, typical screen
sizes and average users is not ready to ship.

Hardening means testing a design against real-world edge cases and making it hold up before it
goes live.

The code below is example structure written in Tailwind. Restyle it to the project's own tokens
and classes.

---

## Core Principle

> **Identify assumptions → break them → fix → verify.**

Every UI makes assumptions about data (how long is a name?), context (what language is the user
reading?) and state (what if the list has 1 item? 1,000?). Hardening means surfacing and defeating
those assumptions.

---

## Text Overflow

Text is the most common cause of layout breakage in production. Decide what happens in every
overflow case.

### Truncation Patterns

```html
<!-- Single-line truncation -->
<p class="truncate max-w-xs">Very long text that will be cut off...</p>

<!-- Multi-line truncation (3 lines) -->
<p class="line-clamp-3">
  Multi-line text content that will be clamped after three lines with an ellipsis...
</p>

<!-- Truncate with the full text available on hover -->
<p class="truncate" title="Full text here">
  Long text...
</p>
```

`title` is only a hover hint: it is not reliably read by screen readers and never appears on
touch.

### Overflow-Aware Containers

```html
<!-- Text escapes the card with long strings -->
<div class="bg-white rounded-xl p-6 w-64">
  <h3>{{username}}</h3>
  <p>{{email}}</p>
</div>

<!-- Container handles overflow -->
<div class="bg-white rounded-xl p-6 w-64 min-w-0">
  <h3 class="truncate font-semibold">{{username}}</h3>
  <p class="truncate text-gray-500 text-sm">{{email}}</p>
</div>
```

### The `min-w-0` Pattern (Flex and Grid)

Flex and grid children don't shrink below their content size by default. Add `min-w-0` to any
flex child that should truncate:

```html
<div class="flex items-center gap-3">
  <img class="h-8 w-8 rounded-full flex-shrink-0" src="..." alt="">
  <!-- Without min-w-0 the text won't truncate; it forces the flex container wider -->
  <div class="min-w-0 flex-1">
    <p class="truncate font-medium">{{name}}</p>
    <p class="truncate text-sm text-gray-500">{{email}}</p>
  </div>
</div>
```

---

## Layout Resilience

Test with extreme data counts before shipping.

### The 1-Item Case

A grid designed for three columns can look broken with one item. Handle it:

```html
<!-- 1 item stretches awkwardly -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
  <!-- item -->
</div>

<!-- Constrain a lone item -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
  <!-- With CSS :has(): if this is the only child, constrain it -->
  <article class="... [.grid:has(>:only-child)_&]:col-span-1 [.grid:has(>:only-child)_&]:max-w-sm">
    <!-- card content -->
  </article>
</div>
```

### The 100+ Item Case

Large lists cause layout and performance problems:

```html
<!-- Virtualised list for large data sets -->
<!-- Use @tanstack/react-virtual or similar -->

<!-- Pagination with a clear count -->
<nav class="flex items-center justify-between" aria-label="Pagination">
  <p class="text-sm text-gray-500">
    Showing <span class="font-medium">1–25</span> of
    <span class="font-medium">{{total}}</span> results
  </p>
  <!-- Pagination controls -->
</nav>
```

### Missing Images

```html
<!-- Broken image icon, no fallback -->
<img src="{{avatar_url}}" alt="{{name}}" class="h-8 w-8 rounded-full">

<!-- Fall back to initials -->
<div class="relative h-8 w-8">
  <img
    src="{{avatar_url}}"
    alt="{{name}}"
    class="h-8 w-8 rounded-full object-cover"
    onerror="this.style.display='none'; this.nextElementSibling.style.display='flex'"
  >
  <div class="h-8 w-8 rounded-full bg-blue-600 text-white text-xs
              flex items-center justify-center font-semibold hidden">
    {{initials}}
  </div>
</div>
```

### Very Long Names and Content

```html
<!-- A long name such as "Bartholomew-Wentworth" breaks the row -->
<div class="flex items-center justify-between">
  <span>{{name}}</span>
  <span>{{role}}</span>
</div>

<!-- Overflow-safe with truncation -->
<div class="flex items-center justify-between gap-4 min-w-0">
  <span class="truncate flex-1">{{name}}</span>
  <span class="flex-shrink-0 text-sm text-gray-500">{{role}}</span>
</div>
```

---

## Internationalization (i18n)

### Space Budget for Translations

Languages vary a lot in text length. Reserve extra space:

| Language Pair | Extra Space Needed |
|--------------|--------------------|
| English → German | +30–40% |
| English → Spanish | +20–30% |
| English → Portuguese | +20–30% |
| English → French | +15–25% |
| English → Japanese | −20–30% (more compact) |
| English → Chinese | −30–40% (more compact) |

**Design rule:** if a button says "Get started" in English, design it to fit a much longer phrase
such as "Loslegen und ausprobieren" (about twice the length).

```html
<!-- Fixed button width breaks with longer translations -->
<button class="w-32 py-2 bg-blue-600 text-white rounded-lg">
  Get started
</button>

<!-- Fluid width with bounds -->
<button class="px-6 py-2 min-w-[8rem] max-w-full bg-blue-600 text-white rounded-lg">
  Get started
</button>
```

### Right-to-Left Layout

Right-to-left languages (Arabic, Hebrew, Persian, Urdu) need mirrored layouts:

```html
<!-- Use logical properties for RTL support -->
<div class="flex items-start gap-4">

  <!-- Physical: doesn't flip in RTL -->
  <div class="pl-4 border-l-2 border-blue-500">Content</div>

  <!-- Logical: flips automatically in RTL -->
  <div class="ps-4 border-s-2 border-blue-500">Content</div>
  <!--       ps = padding-inline-start (left in LTR, right in RTL) -->
  <!--       border-s = border-inline-start -->

</div>

<!-- Directional icons should flip -->
<svg class="h-4 w-4 rtl:rotate-180">
  <!-- Chevron right → becomes left in RTL -->
</svg>
```

### Number and Date Formatting

Don't hardcode number or date formats. Use `Intl.NumberFormat` and `Intl.DateTimeFormat`:

```js
// Hardcoded: breaks for other locales
const price = `$${amount.toFixed(2)}`

// Locale-aware
const price = new Intl.NumberFormat(locale, {
  style: 'currency',
  currency: 'USD'
}).format(amount)
```

---

## Error Recovery

Every error needs a clear way forward. A dead end (an error with nothing to do next) is a fatal
flaw.

### For Every Error State, Define

- [ ] What happened (brief, plain language)
- [ ] What the user can do (a specific action, not only "try again")
- [ ] An escape hatch (a second option if the first fails)

### Patterns

```html
<!-- Network error with retry + fallback -->
<div class="p-4 bg-amber-50 border border-amber-200 rounded-lg" role="alert">
  <p class="font-medium text-amber-800">Couldn't load your dashboard</p>
  <p class="text-sm text-amber-700 mt-1">
    Check your connection, then
    <button class="underline font-medium" onclick="retry()">try again</button>.
    If this keeps happening,
    <a href="/status" class="underline">check our status page</a>.
  </p>
</div>

<!-- Validation error with specific guidance -->
<p class="text-sm text-red-600 mt-1" id="email-error">
  Enter an email address with an @, like name@example.com.
</p>
```

---

## Edge Case Checklist

Run before calling a component ready. Mark each pass, fail or not checked.

### Data

- [ ] **Empty state**: 0 items, new user, no results
- [ ] **Single item**: 1 item in a layout designed for many
- [ ] **Very large count**: 1,000+ rows in a table, 50+ options in a dropdown
- [ ] **Long strings**: a 100-character username, a 500-character description
- [ ] **Special characters**: names with apostrophes, ampersands, `<` and `>`
- [ ] **Missing fields**: avatar URL null, name empty, email unverified
- [ ] **Null or undefined values**: the API returns null, a field not yet set

### Interaction

- [ ] **Double-submit**: button clicked twice quickly (submitted twice?)
- [ ] **Concurrent edits**: two users editing the same record
- [ ] **Stale data**: browser left open for 8 hours, then the user acts on cached data
- [ ] **Session expiry**: action attempted after the session timed out
- [ ] **Offline**: action attempted with no connection

### Device and Environment

- [ ] **Slow connection**: how does the UI behave on a throttled 3G profile?
- [ ] **Mobile keyboard**: does it cover the field being typed in?
- [ ] **Landscape on mobile**: especially forms and dialogs
- [ ] **High-density screens**: images and icons at 2x and 3x
- [ ] **Very small screen**: 320px wide (iPhone SE)

---

## Defensive CSS

Patterns that prevent layout breakage:

```css
/* Media never wider than its container */
img, video, svg, canvas {
  max-width: 100%;
  height: auto;
}

/* Long words and URLs wrap instead of overflowing */
.text-container {
  min-width: 0;
  overflow-wrap: anywhere;
}

/* Flex items can shrink */
.flex-item {
  min-width: 0;    /* allow shrinking below content size */
  flex-shrink: 1;
}

/* Grid items can shrink */
.grid-item {
  min-width: 0;
  overflow: hidden;
}

/* Auto-fill grid that works at any count */
.auto-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(min(280px, 100%), 1fr));
  gap: 1.5rem;
}
```

```html
<!-- Tailwind versions of the above -->
<div class="min-w-0 [overflow-wrap:anywhere]">   <!-- text container -->
<div class="flex-1 min-w-0">                      <!-- flex item that can shrink -->
<div class="grid grid-cols-[repeat(auto-fill,minmax(min(280px,100%),1fr))]">  <!-- auto grid -->
```

---

## Related

- [ux-writing.md](ux-writing.md): error, empty and loading copy
- [fatal_flaws.md](fatal_flaws.md): missing states and broken responsive behaviour as fatal flaws
- [accessibility-guide.md](accessibility-guide.md): WCAG patterns
- [animation-patterns.md](animation-patterns.md): reduced motion, another hardening dimension
