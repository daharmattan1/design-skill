---
description: CSS-only animation and transition patterns, a motion timing taxonomy, and a keyframe template, each with reduced-motion alternatives.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
# Animation Patterns

A library of starting structures and worked examples. Nothing here is a rule. Restyle everything to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject. Durations and easings are starting values; a project's own motion tokens win.

CSS-only animations and transitions for web interfaces. All patterns include reduced motion alternatives.

---

## Animation Principles

### When to Animate

| Scenario | Animate? | Why |
|----------|----------|-----|
| State change feedback | Yes | Confirms action |
| Loading indication | Yes | Shows progress |
| Entrance/exit | Sparingly | Guides attention |
| Hover effects | Subtly | Affordance |
| Continuous decoration | No | Distracting |
| Every element | No | Overwhelming |

### Performance Rules

1. **Only animate:** `transform`, `opacity` (GPU-accelerated)
2. **Avoid animating:** `width`, `height`, `top`, `left`, `margin`, `padding`
3. **Use `will-change` sparingly:** Only for known animations
4. **Keep durations short:** 150-300ms for micro-interactions

---

## Transition Utilities (Tailwind)

### Basic Transitions

```html
<!-- All properties (default) -->
<button class="transition hover:bg-blue-600">
  Transitions all properties
</button>

<!-- Specific property -->
<button class="transition-colors hover:bg-blue-600">
  Transitions only color
</button>

<!-- Common transition utilities -->
<div class="
  transition-all      /* All properties: avoid in production; name the properties instead */
  transition-colors   /* color, background-color, border-color, etc. */
  transition-opacity  /* opacity */
  transition-shadow   /* box-shadow */
  transition-transform /* transform */
">
```

### Duration

```html
<button class="transition duration-75">75ms</button>
<button class="transition duration-100">100ms</button>
<button class="transition duration-150">150ms (default)</button>
<button class="transition duration-200">200ms</button>
<button class="transition duration-300">300ms</button>
<button class="transition duration-500">500ms</button>
```

### Timing Functions

```html
<button class="transition ease-linear">Linear</button>
<button class="transition ease-in">Ease in (accelerate)</button>
<button class="transition ease-out">Ease out (decelerate)</button>
<button class="transition ease-in-out">Ease in-out</button>

<!-- Custom cubic-bezier in config or arbitrary value -->
<button class="transition [transition-timing-function:cubic-bezier(0.34,1.56,0.64,1)]">
  Custom spring
</button>
```

### Delay

```html
<div class="transition delay-75">75ms delay</div>
<div class="transition delay-100">100ms delay</div>
<div class="transition delay-150">150ms delay</div>
<div class="transition delay-200">200ms delay</div>
<div class="transition delay-300">300ms delay</div>
```

---

## Common Interaction Patterns

### Button Hover

```html
<!-- Subtle color shift -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg
               transition-colors duration-150
               hover:bg-blue-700">
  Hover me
</button>

<!-- Scale effect -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg
               transition-transform duration-150
               hover:scale-105 active:scale-95">
  Hover me
</button>

<!-- Shadow lift -->
<button class="bg-white text-gray-900 px-6 py-3 rounded-lg shadow
               transition-shadow duration-200
               hover:shadow-lg">
  Hover me
</button>

<!-- Combined (subtle recommended) -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg
               transition-[background-color,box-shadow,transform] duration-150
               hover:bg-blue-700 hover:shadow-lg hover:-translate-y-0.5
               motion-reduce:hover:translate-y-0">
  Hover me
</button>
```

### Card Hover

```html
<!-- Shadow lift -->
<article class="bg-white rounded-xl border border-gray-200 p-6
                transition-shadow duration-200
                hover:shadow-lg">
  Card content
</article>

<!-- Border highlight -->
<article class="bg-white rounded-xl border-2 border-gray-200 p-6
                transition-colors duration-200
                hover:border-blue-500">
  Card content
</article>

<!-- Subtle scale -->
<article class="bg-white rounded-xl border border-gray-200 p-6
                transition-transform duration-200
                hover:scale-[1.02]">
  Card content
</article>
```

### Link Underline

```html
<!-- Underline on hover -->
<a href="#" class="text-blue-600 underline-offset-4
                   decoration-transparent hover:decoration-blue-600
                   transition-colors duration-150">
  Hover for underline
</a>

<!-- Growing underline -->
<a href="#" class="text-blue-600 relative
                   after:absolute after:bottom-0 after:left-0 after:h-0.5
                   after:w-full after:bg-blue-600
                   after:origin-left after:scale-x-0
                   after:transition-transform after:duration-200
                   hover:after:scale-x-100 focus-visible:after:scale-x-100">
  Growing underline
</a>
```

---

## Entrance Animations

### Fade In

```html
<!-- Simple fade -->
<div class="animate-fade-in">
  Content fades in
</div>

<!-- CSS (add to stylesheet) -->
<style>
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}
</style>

<!-- With translate (fade up) -->
<style>
@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
.animate-fade-in-up {
  animation: fadeInUp 0.3s ease-out;
}
</style>
```

### Slide In

```html
<!-- Slide from right -->
<style>
@keyframes slideInRight {
  from {
    opacity: 0;
    transform: translateX(20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}
.animate-slide-in-right {
  animation: slideInRight 0.3s ease-out;
}
</style>

<!-- Slide from bottom -->
<style>
@keyframes slideInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
.animate-slide-in-up {
  animation: slideInUp 0.3s ease-out;
}
</style>
```

### Scale In

```html
<style>
@keyframes scaleIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}
.animate-scale-in {
  animation: scaleIn 0.2s ease-out;
}
</style>
```

### Staggered Entrance

```html
<!-- Stagger children with animation-delay -->
<div class="space-y-4">
  <div class="animate-fade-in-up" style="animation-delay: 0ms">Item 1</div>
  <div class="animate-fade-in-up" style="animation-delay: 50ms">Item 2</div>
  <div class="animate-fade-in-up" style="animation-delay: 100ms">Item 3</div>
  <div class="animate-fade-in-up" style="animation-delay: 150ms">Item 4</div>
</div>

<!-- Or with CSS custom properties -->
<style>
.stagger-item {
  animation: fadeInUp 0.3s ease-out both;
  animation-delay: calc(var(--index) * 50ms);
}
</style>

<div class="stagger-item" style="--index: 0">Item 1</div>
<div class="stagger-item" style="--index: 1">Item 2</div>
<div class="stagger-item" style="--index: 2">Item 3</div>
```

---

## Loading States

### Spinner

```html
<!-- Tailwind animate-spin -->
<svg class="animate-spin h-5 w-5 text-blue-600" viewBox="0 0 24 24">
  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" fill="none"/>
  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"/>
</svg>
```

### Pulse (Skeleton)

```html
<!-- Tailwind animate-pulse -->
<div class="animate-pulse space-y-4">
  <div class="h-4 bg-gray-200 rounded w-3/4"></div>
  <div class="h-4 bg-gray-200 rounded"></div>
  <div class="h-4 bg-gray-200 rounded w-5/6"></div>
</div>
```

### Bounce (Loading dots)

```html
<div class="flex gap-1">
  <div class="h-2 w-2 bg-blue-600 rounded-full animate-bounce" style="animation-delay: 0ms"></div>
  <div class="h-2 w-2 bg-blue-600 rounded-full animate-bounce" style="animation-delay: 150ms"></div>
  <div class="h-2 w-2 bg-blue-600 rounded-full animate-bounce" style="animation-delay: 300ms"></div>
</div>
```

### Progress Bar (Indeterminate)

```html
<style>
@keyframes indeterminate {
  0% { transform: translateX(-100%); }
  100% { transform: translateX(400%); }
}
.animate-indeterminate {
  animation: indeterminate 1.5s ease-in-out infinite;
}
</style>

<div class="w-full bg-gray-200 rounded-full h-1 overflow-hidden">
  <div class="bg-blue-600 h-1 w-1/4 rounded-full animate-indeterminate"></div>
</div>
```

---

## Modal / Dialog Animations

### Backdrop Fade

```html
<style>
@keyframes backdropFadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
.animate-backdrop {
  animation: backdropFadeIn 0.15s ease-out;
}
</style>

<div class="fixed inset-0 bg-black/50 animate-backdrop"></div>
```

### Modal Scale + Fade

```html
<style>
@keyframes modalIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}
.animate-modal {
  animation: modalIn 0.2s ease-out;
}
</style>

<div class="bg-white rounded-xl shadow-xl animate-modal">
  Modal content
</div>
```

### Slide Up (Mobile Sheet)

```html
<style>
@keyframes slideUp {
  from {
    transform: translateY(100%);
  }
  to {
    transform: translateY(0);
  }
}
.animate-slide-up {
  animation: slideUp 0.3s ease-out;
}
</style>

<div class="fixed inset-x-0 bottom-0 bg-white rounded-t-2xl animate-slide-up">
  Bottom sheet content
</div>
```

---

## Dropdown / Menu Animations

### Scale + Fade from Origin

```html
<style>
@keyframes dropdownIn {
  from {
    opacity: 0;
    transform: scale(0.95);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}
.animate-dropdown {
  animation: dropdownIn 0.1s ease-out;
  transform-origin: top right; /* Adjust based on position */
}
</style>

<div class="absolute right-0 mt-2 bg-white rounded-lg shadow-lg animate-dropdown">
  Menu items
</div>
```

---

## Toast / Notification Animations

### Slide In from Right

```html
<style>
@keyframes toastIn {
  from {
    opacity: 0;
    transform: translateX(100%);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}
@keyframes toastOut {
  from {
    opacity: 1;
    transform: translateX(0);
  }
  to {
    opacity: 0;
    transform: translateX(100%);
  }
}
.animate-toast-in {
  animation: toastIn 0.3s ease-out;
}
.animate-toast-out {
  animation: toastOut 0.2s ease-in forwards;
}
</style>
```

---

## Accordion / Collapse

### Height Animation

```html
<!-- Using grid for smooth height transition -->
<style>
.collapse-content {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 0.2s ease-out;
}
.collapse-content[data-open="true"] {
  grid-template-rows: 1fr;
}
.collapse-content > div {
  overflow: hidden;
}
</style>

<div class="collapse-content" data-open="false">
  <div>
    Content that collapses
  </div>
</div>
```

### Arrow Rotation

```html
<button class="flex items-center gap-2">
  Expand
  <svg class="h-4 w-4 transition-transform duration-200
              data-[open=true]:rotate-180"
       data-open="false">
    <path d="M19 9l-7 7-7-7"/>
  </svg>
</button>
```

---

## Reduced Motion Support

### Always Include

```css
/* Disable animations for users who prefer reduced motion */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

### Tailwind Motion Utilities

```html
<!-- Only animate when motion is OK -->
<div class="motion-safe:animate-bounce">
  Bounces only for users who allow motion
</div>

<!-- Different behavior for reduced motion -->
<div class="opacity-0 motion-safe:animate-fade-in motion-reduce:opacity-100">
  Fades in for normal users, instant for reduced motion
</div>
```

### Per-Animation Override

```css
/* Provide instant alternative */
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}

@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
    animation: none;
    opacity: 1;
  }
}
```

---

## Timing Recommendations

| Animation Type | Duration | Timing |
|----------------|----------|--------|
| **Micro-interactions** | 100-150ms | ease-out |
| **Button hover** | 150ms | ease-out |
| **Dropdown open** | 100-150ms | ease-out |
| **Modal open** | 200ms | ease-out |
| **Modal close** | 150ms | ease-in |
| **Page transitions** | 200-300ms | ease-in-out |
| **Stagger delay** | 30-50ms per item | - |

### Timing Function Cheatsheet

| Function | Feel | Use For |
|----------|------|---------|
| `ease-out` | Decelerating | Entrances, responses to user action |
| `ease-in` | Accelerating | Exits, removals |
| `ease-in-out` | Smooth | State changes, toggle |
| `linear` | Constant | Progress bars, loaders |
| `cubic-bezier(0.34, 1.56, 0.64, 1)` | Springy | Playful interactions |

---

## Motion Timing Taxonomy

A motion timing model adapted from Impeccable: it sorts animations into 4 bands by interaction type and user expectation.

### The 4 Timing Bands

| Band | Duration | Easing | When to Use |
|------|----------|--------|-------------|
| **Feedback** | 100–150ms | ease-out | Button press, toggle, checkbox, radio |
| **State Change** | 200–300ms | ease-in-out | Tab switch, accordion open/close, filter apply |
| **Layout Shift** | 300–500ms | ease-out | Page transition, modal, panel resize, drawer |
| **High-Impact** | 500–800ms | ease-out with exponential finish | Hero load, onboarding step, success celebration |

### Feedback Band (100–150ms)

Immediate confirmation of user action. Should feel instantaneous — if it feels "animated," it's too slow.

```html
<!-- Button press feedback -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg
               transition-[background-color,transform] duration-100 ease-out
               hover:bg-blue-700
               active:scale-95 active:bg-blue-800">
  Submit
</button>

<!-- Toggle/checkbox -->
<div class="w-10 h-6 rounded-full bg-gray-300
            transition-colors duration-150 ease-out
            data-[checked=true]:bg-blue-600">
  <div class="w-4 h-4 m-1 rounded-full bg-white
              transition-transform duration-150 ease-out
              data-[checked=true]:translate-x-4"></div>
</div>
```

### State Change Band (200–300ms)

Tab switches, filter changes, accordion. User perceives a new state, but the transition should feel smooth rather than abrupt.

```html
<!-- Tab content switch -->
<div class="transition-opacity duration-200 ease-in-out
            data-[active=false]:opacity-0 data-[active=false]:pointer-events-none">
  Tab panel content
</div>

<!-- Filter result transition -->
<div class="transition-opacity duration-[250ms] ease-in-out
            grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
  <!-- Items — use JS to apply/remove with CSS transition -->
</div>
```

### Layout Shift Band (300–500ms)

Page transitions, modals, side panels. User's attention moves to a new location — the transition guides that attention.

```html
<!-- Modal open (300ms + 150ms backdrop) -->
<div class="fixed inset-0 bg-black/50
            transition-opacity duration-150 ease-out">
  <div class="bg-white rounded-xl shadow-xl
              transition-[opacity,transform] duration-300 ease-out
              motion-safe:animate-scale-in">
    Modal content
  </div>
</div>

<!-- Slide-in drawer (400ms) -->
<aside class="fixed right-0 top-0 h-full w-80 bg-white shadow-xl
              transition-transform duration-400 ease-out
              translate-x-full data-[open=true]:translate-x-0">
  Drawer content
</aside>
```

### High-Impact Band (500–800ms)

Hero moments that deserve attention. Reserve for: first page load reveal, onboarding completion, major success states.

```html
<!-- Hero headline staggered reveal -->
<div>
  <h1 class="motion-safe:animate-fade-in-up opacity-0 motion-reduce:opacity-100"
      style="animation-delay: 100ms; animation-fill-mode: both; animation-duration: 600ms">
    Headline
  </h1>
  <p class="motion-safe:animate-fade-in-up opacity-0 motion-reduce:opacity-100"
     style="animation-delay: 250ms; animation-fill-mode: both; animation-duration: 500ms">
    Subheadline
  </p>
  <button class="motion-safe:animate-fade-in-up opacity-0 motion-reduce:opacity-100"
          style="animation-delay: 400ms; animation-fill-mode: both; animation-duration: 400ms">
    CTA
  </button>
</div>
```

### Motion Budget

When the project has no motion rules of its own, a useful budget is to animate only in these 4 categories, and to question any animation that fits none of them.

| Category | What Qualifies |
|----------|---------------|
| **Hero moment** | First load reveal, onboarding completion, upgrade success |
| **Feedback** | Button/toggle responses, form validation, micro-confirmations |
| **Transitions** | Navigation, modals, drawers, tab switches |
| **Delight** | Rare moments — confetti, mascot, celebration — 1 per product |

### Easing Recommendation

**Prefer exponential easing over default ease-in-out:**

```css
/* Default — often feels flat */
transition-timing-function: ease-in-out;

/* Exponential out — decelerates smoothly, feels more natural */
transition-timing-function: cubic-bezier(0.16, 1, 0.3, 1);

/* Quick — for feedback-band interactions */
transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
```

```html
<!-- Tailwind arbitrary value -->
<div class="transition-transform duration-300
            [transition-timing-function:cubic-bezier(0.16,1,0.3,1)]">
```

### Anti-Patterns (Motion Slop)

| Slop Pattern | Fix |
|--------------|-----|
| Spring/bounce (`cubic-bezier(0.34,1.56,...)`) on every element | Reserve for playful delight only — use exponential for everything else |
| 300ms ease-in-out on all transitions | Apply the timing band that matches the interaction type |
| Animate on every scroll event | Animate only on state change or explicit user action |
| No `motion-safe:` / `motion-reduce:` | Include a reduced-motion alternative |

---

## Animation CSS Template

Add these to your global stylesheet:

```css
/* Base animations */
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes fadeInDown {
  from { opacity: 0; transform: translateY(-10px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes scaleIn {
  from { opacity: 0; transform: scale(0.95); }
  to { opacity: 1; transform: scale(1); }
}

@keyframes slideInRight {
  from { opacity: 0; transform: translateX(20px); }
  to { opacity: 1; transform: translateX(0); }
}

@keyframes slideInLeft {
  from { opacity: 0; transform: translateX(-20px); }
  to { opacity: 1; transform: translateX(0); }
}

/* Animation classes */
.animate-fade-in { animation: fadeIn 0.2s ease-out; }
.animate-fade-in-up { animation: fadeInUp 0.3s ease-out; }
.animate-fade-in-down { animation: fadeInDown 0.3s ease-out; }
.animate-scale-in { animation: scaleIn 0.2s ease-out; }
.animate-slide-in-right { animation: slideInRight 0.3s ease-out; }
.animate-slide-in-left { animation: slideInLeft 0.3s ease-out; }

/* Reduced motion */
@media (prefers-reduced-motion: reduce) {
  .animate-fade-in,
  .animate-fade-in-up,
  .animate-fade-in-down,
  .animate-scale-in,
  .animate-slide-in-right,
  .animate-slide-in-left {
    animation: none;
    opacity: 1;
    transform: none;
  }
}
```
