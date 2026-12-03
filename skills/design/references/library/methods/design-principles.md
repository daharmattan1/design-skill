---
description: Building principles with worked code for web UI, covering mobile-first layout, component variants, accessibility, dark mode, states, motion, modern layouts, pre-design and output checklists, and notes for handing a design to whoever builds it.
---

# Design principles for building

Depth for [make.md](../../make.md), opened when a design is being built. make.md's method (pin
the job, two shapes, build the recommended one, look at it rendered) still governs; this file holds
the building principles and worked code.

**The code here is worked examples, not a look.** Class names such as `blue-600`, `gray-200` or
`rounded-lg` are stand-ins. Restyle every example to the project's own tokens and components
(Tailwind, CSS variables, whatever it uses). Where the project has a rule, the rule wins over any
number in this file.

---

## Foundations when the project has none

Use these only when the project has no scale, palette or breakpoints of its own. When it has them,
take its values and skip this section.

**Spacing on a 4px grid:**

```
4px   (p-1)   Tight: inline elements
8px   (p-2)   Compact: related items
16px  (p-4)   Standard: default spacing
24px  (p-6)   Comfortable: between groups
32px  (p-8)   Spacious: section padding
48px  (p-12)  Generous: between sections
64px  (p-16)  Dramatic: major divisions
```

**Colour system:**

```css
Primary:   brand colour (calls to action, links, key actions)
Secondary: supporting brand colour
Success:   green (confirmations, positive states)
Warning:   yellow or orange (alerts, cautions)
Error:     red (errors, destructive actions)
Neutral:   tinted grey scale (text, backgrounds, borders)
/* Use OKLCH for perceptually even palettes; see color-theory.md */
/* Apply a 60-30-10 distribution: dominant 60%, secondary 30%, accent 10% */
```

Depth: [color-theory.md](../design-ui/color-theory.md). Starter palettes and token sets:
[design_system_starters.md](../design-ui/design_system_starters.md).

**Type.** Use the project's type scale. Type foundations (hierarchy, pairing, measure):
[design-foundations.md](../design-ui/design-foundations.md).

**Responsive breakpoints:**

```
default   phones (below 768px)
md:       tablets (768px and up)
lg:       desktop (1024px and up)
xl:       wide (1280px and up)
2xl:      extra wide (1536px and up)
```

---

## 1. Mobile-first responsive

Design for phones first, then enhance for larger screens. The phone layout is not a shrunk
desktop: decide what each section means on a phone (what reorders, collapses or gets promoted)
([make.md](../../make.md#shapes-before-polish)).

```html
<!-- One column on phones, two on tablets, three on desktop -->
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
```

## 2. Component architecture

Use the CVA (class-variance-authority) pattern for variants:

```typescript
import { cva } from "class-variance-authority";

const buttonVariants = cva(
  "inline-flex items-center justify-center rounded-lg font-semibold transition-colors " +
  "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 " +
  "disabled:pointer-events-none disabled:opacity-50",
  {
    variants: {
      variant: {
        primary:     "bg-blue-600 text-white hover:bg-blue-700 focus-visible:ring-blue-600",
        secondary:   "bg-gray-100 text-gray-900 hover:bg-gray-200 focus-visible:ring-gray-400",
        outline:     "border-2 border-gray-300 hover:border-gray-400 focus-visible:ring-gray-400",
        ghost:       "hover:bg-gray-100 focus-visible:ring-gray-400",
        destructive: "bg-red-600 text-white hover:bg-red-700 focus-visible:ring-red-600",
      },
      size: {
        sm: "px-3 py-1.5 text-sm",
        md: "px-6 py-3",
        lg: "px-8 py-4 text-lg",
      },
    },
    defaultVariants: { variant: "primary", size: "md" },
  }
);
```

Catalogue of components with code: [component-library.md](../design-ui/component-library.md).
Where components come from (the project's own, unstyled primitives, a kit) and how to restyle them:
[component-sourcing-policy.md](../design-ui/component-sourcing-policy.md).

## 3. Accessibility first

Requirements at WCAG 2.2 AA:

- **Contrast:** 4.5:1 for normal text; 3:1 for large text (18pt / 24px regular, or 14pt / about
  18.7px bold); 3:1 for UI components and focus indicators.
- **Keyboard:** every interactive element reachable and operable.
- **Focus indicators:** visible, for example `focus-visible:ring-2`.
- **Screen readers:** semantic HTML plus ARIA labels.
- **Touch targets:** at least 24×24px; aim for 44×44px on touch screens.
- **Reduced motion:** respect `prefers-reduced-motion`.

Depth: [accessibility-guide.md](../design-ui/accessibility-guide.md) and
[the Vercel guidelines](../../vendor/vercel-web-interface-guidelines/AGENTS.md).

## 4. Dark mode system

**Utility variants (Tailwind `dark:`):**

```html
<div class="bg-white text-gray-900 dark:bg-gray-900 dark:text-white">
  <button class="bg-blue-600 hover:bg-blue-700 dark:bg-blue-500 dark:hover:bg-blue-400">
    Action
  </button>
</div>
```

**CSS variables:**

```css
:root {
  --background: #ffffff;
  --foreground: #111827;
  --primary:    #2563eb;
}

.dark {
  --background: #0f172a;
  --foreground: #f8fafc;
  --primary:    #3b82f6;
}
```

## 5. State patterns

**Loading (button):**

```html
<button disabled aria-busy="true" class="inline-flex items-center gap-2 opacity-75 cursor-wait">
  <svg class="h-5 w-5 animate-spin motion-reduce:animate-none" viewBox="0 0 24 24"
       aria-hidden="true">...</svg>
  Saving…
</button>
```

**Error:**

```html
<div role="alert" class="rounded-lg border border-red-200 bg-red-50 p-4">
  <p class="font-medium text-red-800">Couldn't save your changes</p>
  <p class="mt-1 text-sm text-red-700">Check your connection and try again.</p>
</div>
```

**Empty:**

```html
<div class="py-12 text-center">
  <svg class="mx-auto h-12 w-12 text-gray-400" aria-hidden="true">...</svg>
  <h3 class="mt-4 text-lg font-medium text-gray-900">No results</h3>
  <p class="mt-2 text-sm text-gray-600">Try adjusting your search.</p>
</div>
```

**Skeleton:**

```html
<div class="animate-pulse motion-reduce:animate-none space-y-4" aria-hidden="true">
  <div class="h-4 w-3/4 rounded bg-gray-200"></div>
  <div class="h-4 rounded bg-gray-200"></div>
  <div class="h-4 w-5/6 rounded bg-gray-200"></div>
</div>
<span class="sr-only" role="status">Loading results…</span>
```

Resilience patterns for overflow, long content and right-to-left:
[hardening-patterns.md](../design-ui/hardening-patterns.md).

## 6. Animation guidelines

- Animate only `transform` and `opacity` (they are GPU-accelerated).
- Keep micro-interactions short (around 150 to 300ms when the project has no timing tokens).
- Ease-out for entrances, ease-in for exits.
- Always provide a reduced-motion alternative.

```html
<!-- Motion-safe animation -->
<div class="motion-safe:animate-fade-in motion-reduce:opacity-100">
  Content
</div>
```

Timing bands and patterns: [animation-patterns.md](../design-ui/animation-patterns.md) and
[micro-interactions.md](../design-ui/micro-interactions.md).

## 7. Modern layout patterns

**Container queries** (Tailwind v4 syntax):

```html
<div class="@container">
  <div class="flex flex-col @md:flex-row @lg:grid @lg:grid-cols-3">
    <!-- Responds to its container, not the viewport -->
  </div>
</div>
```

**Bento grid:**

```html
<div class="grid grid-cols-2 md:grid-cols-4 gap-4">
  <div class="col-span-2 row-span-2">Featured</div>
  <div>Cell</div>
  <div>Cell</div>
</div>
```

More: [modern-layouts.md](../design-ui/modern-layouts.md). Section structures:
[section-patterns.md](../design-ui/section-patterns.md). Whole pages:
[page-templates.md](../design-ui/page-templates.md). Common page types:
[design_archetypes.md](../design-ui/design_archetypes.md).

## Quick reference: components and common patterns

A compact reminder for when you need a structure fast. These are structures to restyle, not a
look: the classes are stand-ins, so swap in the project's own tokens and components. The full
versions, with every state and variant, are in
[component-library.md](../design-ui/component-library.md) (components) and
[section-patterns.md](../design-ui/section-patterns.md) (page sections).

### Component library at a glance

| Group | Components |
|---|---|
| Forms | Input, Textarea, Select, Checkbox, Radio, Toggle |
| Buttons | Primary, Secondary, Outline, Ghost, Destructive, Loading |
| Feedback | Alert, Toast, Badge, Progress |
| Navigation | Tabs, Breadcrumbs, Pagination |
| Overlays | Modal, Dropdown, Tooltip |
| Data | Table, Avatar, Skeleton, Empty State |

### Hero section

```html
<section class="relative py-20 lg:py-32">
  <div class="container mx-auto px-4">
    <div class="max-w-3xl">
      <h1 class="text-5xl lg:text-6xl font-bold text-gray-900 mb-6 leading-tight">
        Fresh bread, baked before you wake up
      </h1>
      <p class="text-xl text-gray-600 mb-8">
        One or two sentences that say who it is for and what they get.
      </p>
      <div class="flex flex-col sm:flex-row gap-4">
        <a href="/order" class="px-8 py-4 bg-blue-600 text-white rounded-lg font-semibold text-center
                  hover:bg-blue-700 transition-colors
                  focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600 focus-visible:ring-offset-2">
          Order for tomorrow
        </a>
        <a href="/menu" class="px-8 py-4 bg-white text-gray-900 rounded-lg font-semibold text-center
                  border-2 border-gray-300 hover:border-gray-400 transition-colors
                  focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-gray-600 focus-visible:ring-offset-2">
          See the menu
        </a>
      </div>
    </div>
  </div>
</section>
```

### Navigation

```html
<nav aria-label="Main" class="border-b border-gray-200">
  <div class="container mx-auto px-4">
    <div class="flex items-center justify-between h-16">
      <a href="/" class="text-xl font-bold">Logo</a>

      <!-- Wide screens -->
      <div class="hidden md:flex items-center gap-8">
        <a href="/about" class="text-gray-600 hover:text-gray-900 transition-colors">About</a>
        <a href="/blog" class="text-gray-600 hover:text-gray-900 transition-colors">Blog</a>
      </div>

      <!-- Phones: toggles the menu panel; update aria-expanded when it opens -->
      <button type="button" class="md:hidden p-2.5" aria-label="Open menu"
              aria-expanded="false" aria-controls="mobile-menu">
        <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
        </svg>
      </button>
    </div>
    <div id="mobile-menu" class="md:hidden" hidden>
      <a href="/about" class="block py-3 text-gray-700">About</a>
      <a href="/blog" class="block py-3 text-gray-700">Blog</a>
    </div>
  </div>
</nav>
```

### Content card

```html
<article class="bg-white rounded-xl border border-gray-200 overflow-hidden
                hover:shadow-lg transition-shadow">
  <img src="image.jpg" alt="" class="w-full h-48 object-cover">
  <div class="p-6">
    <span class="text-sm text-blue-600 font-medium">Recipes</span>
    <h3 class="text-xl font-bold text-gray-900 mt-2">A starter that survives a holiday</h3>
    <p class="text-gray-600 mt-2">How to feed, pause and revive a sourdough starter.</p>
    <a href="/guides/starter" class="text-blue-700 hover:text-blue-800 font-semibold mt-4 inline-block">
      Read the starter guide →
    </a>
  </div>
</article>
```

---

## Specifying a component

For each component designed, give whoever builds it:

1. **Visual description:** layout, hierarchy and the reason for them.
2. **Implementation:** markup with the project's classes or tokens, ready to paste.
3. **States:** default, hover, focus, active, disabled, loading, error.
4. **Responsive behaviour:** phone, tablet and desktop.
5. **Accessibility:** ARIA attributes, keyboard navigation.

### Component handoff format

```markdown
## <Component name>

### Overview
<Short design rationale.>

### Implementation
<Markup in the project's stack, with its classes or tokens.>

### Customisation points
- Colours: <which classes to change>
- Spacing: <which values to adjust>
- Type: <font customisation>

### States
- Default: <shown above>
- Hover: <code>
- Loading: <code>
- Error: <code>

### Accessibility
- <ARIA requirements>
- <Keyboard interactions>

### Responsive behaviour
- Phone: <description>
- Tablet: <description>
- Desktop: <description>
```

Other deliverable shapes: [output_formats.md](../design-ui/output_formats.md).

## Notes for whoever builds it

A design spec is not the build. When handing over, or when reviewing built output for
implementation quality, these concerns belong to the build:

| Concern | What it covers |
|---|---|
| Performance | Request waterfalls, bundle size, re-renders, rendering, server work |
| Component structure | Explicit variants instead of boolean props; compound components; where provider state lives |
| Accessibility in code | Deep, code-level accessibility implementation |
| Rendering | Hydration |

The framework-agnostic rules for these are in
[the Vercel guidelines](../../vendor/vercel-web-interface-guidelines/AGENTS.md); follow the
project's own frontend conventions where it has them.

---

## Pre-design checklist

Before starting a design:

- [ ] **Diagrams:** if relationships between parts carry the meaning (a diagram, infographic or
      data story), the meaning is settled first ([diagrams.md](../../diagrams.md)).
- [ ] **Direction:** the look comes from the project's rules or, with none, from the subject.
- [ ] **Defaults checked:** no machine-made tells nobody chose
      ([checks.md](../../checks.md#machine-made-tells)).
- [ ] **Phone first:** starting with the phone layout.
- [ ] **Accessibility planned:** contrast, keyboard, ARIA.
- [ ] **Dark mode:** considered, if it applies.
- [ ] **States:** loading, error and empty covered.

## Output quality checklist

After a build, each item is pass or fail. A builder's own check is not approval; it is a list of
what was checked.

**Must hold (fail any and fix it before handing over):**

- [ ] Text contrast meets 4.5:1 (3:1 for large text); UI components and focus rings meet 3:1.
- [ ] Touch targets at least 24×24px, 44×44px on touch where possible.
- [ ] Focus states defined.
- [ ] Loading, error and empty states defined.
- [ ] A phone layout exists.
- [ ] No unchosen machine-made tells ([ai-slop-test.md](../design-ui/ai-slop-test.md)).
- [ ] Interface text is specific and actionable ([ux-writing.md](../design-ui/ux-writing.md)).

Auto-fail criteria with before and after examples: [fatal_flaws.md](../design-ui/fatal_flaws.md).

**Quality (pass or fail per item, with a note):**

- [ ] **Hierarchy:** the visual hierarchy is clear.
- [ ] **Accessibility:** ARIA attributes and keyboard paths are present.
- [ ] **Consistency:** values come from the project's tokens.
- [ ] **Responsiveness:** every breakpoint is specified.
- [ ] **Ready to build:** markup works as pasted; customisation points are named; design
      decisions are explained; all interaction states are shown.

The fuller review loop: [validation_protocol.md](../design-ui/validation_protocol.md).

---

## Further reading

- [Tailwind CSS documentation](https://tailwindcss.com/docs)
- [Headless UI](https://headlessui.com) (unstyled accessible primitives)
- [Tailwind UI](https://tailwindui.com) (paid examples)
- Icons: [Heroicons](https://heroicons.com), [Lucide](https://lucide.dev),
  [Phosphor](https://phosphoricons.com)
- [Refactoring UI](https://www.refactoringui.com/) (Schoger and Wathan)
- [Laws of UX](https://lawsofux.com/) (Yablonski)
- [design-foundations.md](../design-ui/design-foundations.md) (Gestalt, hierarchy, type, colour)
