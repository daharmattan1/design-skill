---
description: "Modern layout techniques with code: container queries, bento grids, asymmetric, scroll-snap, sticky, masonry and full-bleed layouts, and responsive patterns."
---
# Modern Layout Patterns

A library of starting structures and worked examples. Nothing here is a rule. Restyle everything to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject.

Advanced layout techniques for 2024-2026 web design: bento grids, container queries, asymmetric layouts, and responsive patterns.

---

## Container Queries (Tailwind v4)

Container queries allow components to respond to their container's size, not the viewport. This enables truly portable, reusable components.

### Basic Usage

```html
<!-- Define container -->
<div class="@container">
  <!-- Child responds to container size -->
  <div class="flex flex-col @md:flex-row @lg:grid @lg:grid-cols-3 gap-4">
    <!-- Content -->
  </div>
</div>
```

### Container Breakpoints

| Prefix | Min Width |
|--------|-----------|
| `@xs` | 20rem (320px) |
| `@sm` | 24rem (384px) |
| `@md` | 28rem (448px) |
| `@lg` | 32rem (512px) |
| `@xl` | 36rem (576px) |
| `@2xl` | 42rem (672px) |

### Named Containers

```html
<!-- Named container for specificity -->
<div class="@container/card">
  <div class="@md/card:flex @md/card:gap-6">
    <img src="product.jpg" alt="Product photo" class="@md/card:w-1/3" />
    <div class="@md/card:w-2/3">Content</div>
  </div>
</div>

<!-- Multiple containers in same tree -->
<div class="@container/sidebar">
  <nav class="@md/sidebar:w-64 @lg/sidebar:w-80">
    Navigation
  </nav>
</div>
```

### Responsive Card Example

```html
<article class="@container">
  <div class="p-4 @sm:p-6
              flex flex-col @md:flex-row @md:gap-6">
    <!-- Image: full width on small, fixed width on medium -->
    <img
      src="image.jpg"
      alt=""
      class="w-full @md:w-48 @lg:w-64 h-48 object-cover rounded-lg"
    />

    <!-- Content: stacks on small, beside image on medium -->
    <div class="mt-4 @md:mt-0 flex-1">
      <span class="text-sm text-blue-600 @lg:text-base">Category</span>
      <h3 class="text-lg @md:text-xl @lg:text-2xl font-bold mt-1">
        Article Title
      </h3>
      <p class="text-gray-600 mt-2 @lg:text-lg">
        Description text that's longer on larger containers.
      </p>
    </div>
  </div>
</article>
```

---

## Bento Grid Layouts

Bento grids use asymmetric cell sizes to create visual interest while maintaining structure. Named after the Japanese lunch box with varied compartments.

### Basic Bento Grid

```html
<div class="grid grid-cols-2 md:grid-cols-4 gap-4">
  <!-- Large feature (2x2) -->
  <div class="col-span-2 row-span-2 bg-blue-600 rounded-2xl p-8">
    <h2 class="text-white text-3xl font-bold">Featured</h2>
  </div>

  <!-- Standard cells -->
  <div class="bg-gray-100 rounded-2xl p-6">Cell 1</div>
  <div class="bg-gray-100 rounded-2xl p-6">Cell 2</div>
  <div class="bg-gray-100 rounded-2xl p-6">Cell 3</div>
  <div class="bg-gray-100 rounded-2xl p-6">Cell 4</div>
</div>
```

### Complex Bento Pattern

```html
<!-- One column on phones; the bento arrangement from md up -->
<div class="grid grid-cols-1 md:grid-cols-4 md:grid-rows-3 gap-4 md:min-h-[600px]">
  <!-- Hero (3 cols, 2 rows) -->
  <div class="md:col-span-3 md:row-span-2 bg-gray-900 rounded-3xl p-8 flex flex-col justify-end">
    <h1 class="text-white text-4xl font-bold">Main Feature</h1>
    <p class="text-white/80 mt-2">Supporting description</p>
  </div>

  <!-- Side stack (1 col, 2 rows) -->
  <div class="md:row-span-2 bg-orange-700 rounded-3xl p-6">
    <span class="text-white font-medium">Highlight</span>
  </div>

  <!-- Bottom row (4 equal cells) -->
  <div class="bg-gray-100 rounded-3xl p-6">Item 1</div>
  <div class="bg-gray-100 rounded-3xl p-6">Item 2</div>
  <div class="bg-gray-100 rounded-3xl p-6">Item 3</div>
  <div class="bg-gray-100 rounded-3xl p-6">Item 4</div>
</div>
```

### Feature Grid (Marketing)

```html
<section class="py-24">
  <div class="container mx-auto px-4">
    <h2 class="text-4xl font-bold text-center mb-16">Features</h2>

    <div class="grid grid-cols-1 md:grid-cols-6 gap-6">
      <!-- Wide feature (4 cols) -->
      <div class="md:col-span-4 bg-gradient-to-br from-blue-50 to-white border border-blue-100 rounded-3xl p-8">
        <div class="flex items-start gap-6">
          <div class="p-4 bg-blue-600 rounded-2xl">
            <svg class="h-8 w-8 text-white">...</svg>
          </div>
          <div>
            <h3 class="text-2xl font-bold">Primary Feature</h3>
            <p class="text-gray-600 mt-2 max-w-md">
              Detailed description of the most important feature.
            </p>
          </div>
        </div>
      </div>

      <!-- Tall feature (2 cols, 2 rows) -->
      <div class="md:col-span-2 md:row-span-2 bg-gray-900 text-white rounded-3xl p-8 flex flex-col justify-between">
        <div>
          <div class="p-4 bg-white/10 rounded-2xl w-fit">
            <svg class="h-8 w-8">...</svg>
          </div>
          <h3 class="text-2xl font-bold mt-6">Standout Feature</h3>
          <p class="text-gray-400 mt-2">Description here</p>
        </div>
        <a href="#" class="text-blue-400 font-medium">Learn more →</a>
      </div>

      <!-- Two equal cells -->
      <div class="md:col-span-2 bg-gray-50 rounded-3xl p-8">
        <h3 class="font-bold">Feature 3</h3>
        <p class="text-gray-600 mt-2">Description</p>
      </div>
      <div class="md:col-span-2 bg-gray-50 rounded-3xl p-8">
        <h3 class="font-bold">Feature 4</h3>
        <p class="text-gray-600 mt-2">Description</p>
      </div>
    </div>
  </div>
</section>
```

### Responsive Bento

```html
<!-- Mobile: stack, Tablet: 2 cols, Desktop: bento -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
  <!-- Hero: full width mobile, 2 cols tablet, 2x2 desktop -->
  <div class="sm:col-span-2 lg:col-span-2 lg:row-span-2 bg-blue-600 rounded-2xl p-8">
    Hero content
  </div>

  <!-- Other cells adapt naturally -->
  <div class="bg-gray-100 rounded-2xl p-6">Cell</div>
  <div class="bg-gray-100 rounded-2xl p-6">Cell</div>
  <div class="bg-gray-100 rounded-2xl p-6">Cell</div>
  <div class="bg-gray-100 rounded-2xl p-6">Cell</div>
</div>
```

---

## Asymmetric Layouts

Break the grid intentionally to create visual interest and guide the eye.

### Offset Grid

```html
<div class="grid grid-cols-12 gap-8">
  <!-- Content: 7 cols, starts at 1 -->
  <div class="col-span-12 lg:col-span-7 lg:col-start-1">
    <h1 class="text-5xl font-bold">Headline</h1>
    <p class="text-xl text-gray-600 mt-4">
      Main content area with more visual weight.
    </p>
  </div>

  <!-- Sidebar: 4 cols, starts at 9 (leaves gap) -->
  <div class="col-span-12 lg:col-span-4 lg:col-start-9">
    <div class="bg-gray-100 rounded-2xl p-6">
      Sidebar content
    </div>
  </div>
</div>
```

### Overlapping Elements

```html
<div class="relative">
  <!-- Background card -->
  <div class="bg-blue-600 rounded-3xl p-12 pr-32">
    <h2 class="text-white text-3xl font-bold">Main Content</h2>
    <p class="text-blue-100 mt-4 max-w-md">
      Content that extends behind the overlapping element.
    </p>
  </div>

  <!-- Overlapping image -->
  <img
    src="feature.jpg"
    alt=""
    class="absolute right-8 top-1/2 -translate-y-1/2 w-64 h-80 object-cover rounded-2xl shadow-2xl"
  />
</div>
```

### Diagonal Flow

```html
<!-- Alternating content placement -->
<div class="space-y-24">
  <!-- Row 1: Image left -->
  <div class="grid grid-cols-12 gap-8 items-center">
    <div class="col-span-12 lg:col-span-6">
      <img src="image1.jpg" alt="Describe what the picture shows" class="rounded-2xl" />
    </div>
    <div class="col-span-12 lg:col-span-5 lg:col-start-8">
      <h3 class="text-3xl font-bold">Feature One</h3>
      <p class="text-gray-600 mt-4">Description</p>
    </div>
  </div>

  <!-- Row 2: Image right -->
  <div class="grid grid-cols-12 gap-8 items-center">
    <div class="col-span-12 lg:col-span-5 order-2 lg:order-1">
      <h3 class="text-3xl font-bold">Feature Two</h3>
      <p class="text-gray-600 mt-4">Description</p>
    </div>
    <div class="col-span-12 lg:col-span-6 lg:col-start-7 order-1 lg:order-2">
      <img src="image2.jpg" alt="Describe what the picture shows" class="rounded-2xl" />
    </div>
  </div>
</div>
```

---

## Scroll Snap

Create smooth, controlled scrolling for carousels and galleries.

### Horizontal Scroll

```html
<div class="flex gap-4 overflow-x-auto snap-x snap-mandatory
            scroll-smooth pb-4 -mb-4">
  <!-- Each item snaps to start -->
  <div class="snap-start shrink-0 w-80">
    <div class="bg-gray-100 rounded-2xl p-6 h-48">Card 1</div>
  </div>
  <div class="snap-start shrink-0 w-80">
    <div class="bg-gray-100 rounded-2xl p-6 h-48">Card 2</div>
  </div>
  <div class="snap-start shrink-0 w-80">
    <div class="bg-gray-100 rounded-2xl p-6 h-48">Card 3</div>
  </div>
</div>
```

### Full-Screen Sections

```html
<div class="h-screen overflow-y-auto snap-y snap-mandatory">
  <section class="snap-start h-screen flex items-center justify-center bg-blue-600">
    <h1 class="text-white text-5xl font-bold">Section 1</h1>
  </section>
  <section class="snap-start h-screen flex items-center justify-center bg-purple-600">
    <h1 class="text-white text-5xl font-bold">Section 2</h1>
  </section>
  <section class="snap-start h-screen flex items-center justify-center bg-green-600">
    <h1 class="text-white text-5xl font-bold">Section 3</h1>
  </section>
</div>
```

### Snap Alignment Options

```html
<!-- Snap to start (default) -->
<div class="snap-start">Aligns to start of scroll container</div>

<!-- Snap to center -->
<div class="snap-center">Aligns to center of scroll container</div>

<!-- Snap to end -->
<div class="snap-end">Aligns to end of scroll container</div>
```

---

## Sticky Headers and Sidebars

### Sticky Navigation

```html
<header class="sticky top-0 z-50 bg-white/80 backdrop-blur-md border-b border-gray-200">
  <nav class="container mx-auto px-4 h-16 flex items-center justify-between">
    <a href="/" class="font-bold text-xl">Logo</a>
    <div class="flex gap-8">
      <a href="/about">About</a>
      <a href="/contact">Contact</a>
    </div>
  </nav>
</header>
```

### Sticky Sidebar

```html
<!-- Stacks on phones; the sidebar sticks only where it sits beside the content -->
<div class="flex flex-col lg:flex-row gap-8">
  <!-- Scrollable content -->
  <main class="flex-1">
    Long scrolling content...
  </main>

  <!-- Sticky sidebar -->
  <aside class="lg:w-80 lg:shrink-0">
    <div class="lg:sticky lg:top-24">
      <div class="bg-gray-100 rounded-2xl p-6">
        Sidebar that sticks while scrolling
      </div>
    </div>
  </aside>
</div>
```

### Sticky Section Headers

```html
<div class="space-y-8">
  <section>
    <h2 class="sticky top-16 bg-white py-4 text-2xl font-bold border-b z-10">
      Section A
    </h2>
    <div class="space-y-4 pt-4">
      <!-- Content items -->
    </div>
  </section>

  <section>
    <h2 class="sticky top-16 bg-white py-4 text-2xl font-bold border-b z-10">
      Section B
    </h2>
    <div class="space-y-4 pt-4">
      <!-- Content items -->
    </div>
  </section>
</div>
```

---

## Masonry-Style Layouts

### CSS Columns Approach

```html
<!-- Simple masonry with columns -->
<div class="columns-1 sm:columns-2 lg:columns-3 gap-4 space-y-4">
  <div class="break-inside-avoid bg-gray-100 rounded-2xl p-6">
    Short content
  </div>
  <div class="break-inside-avoid bg-gray-100 rounded-2xl p-6">
    Longer content that takes up more vertical space in the layout
  </div>
  <div class="break-inside-avoid bg-gray-100 rounded-2xl p-6">
    Medium content
  </div>
  <!-- More items... -->
</div>
```

### Grid with Auto-Rows

```html
<!-- Grid approach with varying heights -->
<div class="grid grid-cols-2 md:grid-cols-3 gap-4 auto-rows-[200px]">
  <div class="row-span-2 bg-blue-100 rounded-2xl p-6">Tall</div>
  <div class="bg-gray-100 rounded-2xl p-6">Normal</div>
  <div class="bg-gray-100 rounded-2xl p-6">Normal</div>
  <div class="row-span-2 bg-green-100 rounded-2xl p-6">Tall</div>
  <div class="bg-gray-100 rounded-2xl p-6">Normal</div>
</div>
```

---

## Full-Bleed Layouts

### Break Out of Container

```html
<div class="container mx-auto px-4">
  <p>Normal contained content</p>

  <!-- Full-bleed image. 100vw includes the scrollbar on Windows and some other setups, so this
       can cause a sideways scrollbar: add overflow-x: clip on the page (body) or prefer the
       grid-based approach below, which avoids 100vw entirely. -->
  <div class="relative left-1/2 right-1/2 -mx-[50vw] w-screen my-8">
    <img src="hero.jpg" alt="" class="w-full h-96 object-cover" />
  </div>

  <p>More contained content</p>
</div>
```

### Grid-Based Full-Bleed

```html
<div class="grid grid-cols-[1fr_minmax(0,1200px)_1fr]">
  <!-- Contained content -->
  <div class="col-start-2 px-4">
    <p>Normal content</p>
  </div>

  <!-- Full-bleed spans all columns -->
  <div class="col-span-3 bg-blue-600 py-16">
    <div class="max-w-[1200px] mx-auto px-4">
      Full-bleed background with contained content
    </div>
  </div>

  <!-- Back to contained -->
  <div class="col-start-2 px-4">
    <p>More content</p>
  </div>
</div>
```

---

## Responsive Patterns

### Mobile-First Grid

```html
<!-- 1 → 2 → 3 → 4 columns -->
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
  <div class="bg-gray-100 rounded-xl p-6">Item</div>
  <div class="bg-gray-100 rounded-xl p-6">Item</div>
  <div class="bg-gray-100 rounded-xl p-6">Item</div>
  <div class="bg-gray-100 rounded-xl p-6">Item</div>
</div>
```

### Sidebar Collapse

```html
<!-- Desktop: sidebar + main, Mobile: stacked -->
<div class="flex flex-col lg:flex-row gap-8">
  <!-- Sidebar: full width on mobile, fixed on desktop -->
  <aside class="w-full lg:w-64 shrink-0">
    <nav class="bg-gray-100 rounded-xl p-4">
      Sidebar navigation
    </nav>
  </aside>

  <!-- Main content -->
  <main class="flex-1">
    Main content area
  </main>
</div>
```

### Card Grid with Featured

```html
<!-- First item featured on tablet+ -->
<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
  <!-- Featured: spans 2 cols on tablet, 2 cols + 2 rows on desktop -->
  <article class="md:col-span-2 lg:row-span-2 bg-blue-600 rounded-2xl p-8">
    <h2 class="text-white text-3xl font-bold">Featured Article</h2>
  </article>

  <!-- Regular cards -->
  <article class="bg-gray-100 rounded-xl p-6">Card</article>
  <article class="bg-gray-100 rounded-xl p-6">Card</article>
  <article class="bg-gray-100 rounded-xl p-6">Card</article>
  <article class="bg-gray-100 rounded-xl p-6">Card</article>
</div>
```

---

## Layout Quick Reference

### Grid Column Shortcuts

| Class | Result |
|-------|--------|
| `grid-cols-1` | 1 equal column |
| `grid-cols-2` | 2 equal columns |
| `grid-cols-3` | 3 equal columns |
| `grid-cols-4` | 4 equal columns |
| `grid-cols-12` | 12-column grid |
| `grid-cols-[200px_1fr]` | Fixed + flexible |
| `grid-cols-[repeat(auto-fit,minmax(300px,1fr))]` | Auto-fit responsive |

### Span Shortcuts

| Class | Result |
|-------|--------|
| `col-span-2` | Span 2 columns |
| `col-span-full` | Span all columns |
| `row-span-2` | Span 2 rows |
| `col-start-2` | Start at column 2 |

### Gap Scale

| Class | Size |
|-------|------|
| `gap-1` | 4px |
| `gap-2` | 8px |
| `gap-4` | 16px |
| `gap-6` | 24px |
| `gap-8` | 32px |
| `gap-12` | 48px |
| `gap-16` | 64px |

### Container Query Prefixes (Tailwind v4)

| Prefix | Min Container Width |
|--------|-------------------|
| `@xs:` | 320px |
| `@sm:` | 384px |
| `@md:` | 448px |
| `@lg:` | 512px |
| `@xl:` | 576px |
| `@2xl:` | 672px |
