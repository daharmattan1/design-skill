---
description: Six project-type archetypes (SaaS landing, dashboard, content, e-commerce, portfolio, interactive evidence product) with typical sections, presets, code and anti-patterns.
---
# Design Archetypes

A library of starting structures and worked examples. Nothing here is a rule. Restyle everything to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject. The archetypes describe what pages of each kind usually contain, not what they must contain.

Reference inventories of what six common page types usually contain. Start from the project's own rules or the subject itself; open an archetype only to check section budgets and anti-patterns.

---

## Archetype Selection Guide

| Project Type | Archetype | Key Question |
|--------------|-----------|--------------|
| Marketing site, conversion-focused | [SaaS Landing](#archetype-1-saas-landing-page) | "Will they sign up?" |
| Admin interface, data management | [Dashboard/App](#archetype-2-dashboardapp) | "Can they complete tasks?" |
| Blog, documentation, long-form | [Content/Blog](#archetype-3-contentblog) | "Will they read and share?" |
| Product catalog, transactions | [E-Commerce](#archetype-4-e-commerce) | "Will they buy?" |
| Personal brand, creative work | [Portfolio/Creative](#archetype-5-portfoliocreative) | "Will they remember me?" |
| Research hub, tracker, interactive report | [Interactive Evidence Product](#archetype-6-interactive-evidence-product) | "Can they grasp the claim and test it?" |

---

## Archetype 1: SaaS Landing Page

**Primary Goal:** Convert visitors to signups/trials
**Design Personality:** Sophistication or Boldness
**User Mindset:** Evaluating, comparing, skeptical

### Typical Sections

| Section | Purpose | Position |
|---------|---------|----------|
| **Hero** | Value prop + primary CTA | Top (above fold) |
| **Social Proof** | Build trust quickly | Immediately below hero |
| **Problem/Solution** | Articulate pain point | Early, hooks reader |
| **Features** | What they get | Middle |
| **How It Works** | Reduce complexity | Middle |
| **Testimonials** | Prove results | Mid-to-late |
| **Pricing** | Enable decision | Late (after value established) |
| **FAQ** | Handle objections | After pricing |
| **Final CTA** | Capture undecided | Bottom |

### Design System Presets

**Typography:**
```
Hero headline: text-5xl lg:text-7xl (48-72px)
Section heads: text-3xl lg:text-4xl (30-36px)
Body text: text-lg (18px)
Supporting: text-base (16px)
```

**Spacing:**
```
Section padding: py-16 lg:py-24 (64-96px)
Between elements: gap-8 lg:gap-12 (32-48px)
Container: max-w-7xl px-4 sm:px-6 lg:px-8
```

**Color Strategy:**
- Primary: CTA buttons, key links, active states
- Neutral dominant: Backgrounds, body text
- Accent sparingly: Badges, highlights, icons

### Component Patterns

**Hero Pattern:**
```html
<section class="py-20 lg:py-32">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="max-w-3xl">
      <span class="text-sm font-medium text-primary-600 uppercase tracking-wider">
        Category or tagline
      </span>
      <h1 class="text-5xl lg:text-7xl font-bold text-gray-900 mt-4 leading-tight">
        Clear value proposition
      </h1>
      <p class="text-xl text-gray-600 mt-6 leading-relaxed max-w-2xl">
        One sentence expanding on the headline. What do they get?
      </p>
      <div class="flex flex-col sm:flex-row gap-4 mt-8">
        <a href="#" class="px-8 py-4 bg-primary-600 text-white rounded-lg font-semibold
                          hover:bg-primary-700 transition-colors text-center">
          Primary CTA
        </a>
        <a href="#" class="px-8 py-4 bg-white text-gray-900 rounded-lg font-semibold
                          border-2 border-gray-300 hover:border-gray-400 transition-colors text-center">
          Secondary CTA
        </a>
      </div>
    </div>
  </div>
</section>
```

**Social Proof Bar:**
```html
<div class="border-y border-gray-100 py-8">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <p class="text-sm text-gray-500 text-center mb-6">
      Trusted by teams at
    </p>
    <div class="flex flex-wrap justify-center items-center gap-8 lg:gap-16">
      <img src="/logos/company-1.svg" alt="Company 1" class="h-8 grayscale hover:grayscale-0 transition-all" />
      <!-- Repeat for 4-6 logos -->
    </div>
  </div>
</div>
```

### Archetype-Specific Anti-Patterns

| Anti-Pattern | Why It Fails | Fix |
|--------------|--------------|-----|
| Hero without CTA | No conversion path | Always include button above fold |
| Features before problem | No context for value | Hook with pain point first |
| Pricing without value | Sticker shock | Build value before showing price |
| Generic "Learn More" CTAs | Low intent | Use specific verbs: "Start free trial" |
| Wall of text features | Unreadable | Use icons, short descriptions |

---

## Archetype 2: Dashboard/App

**Primary Goal:** Enable task completion efficiently
**Design Personality:** Precision or Function
**User Mindset:** Working, focused, time-constrained

### Typical Sections

| Section | Purpose | Position |
|---------|---------|----------|
| **Top Navigation** | Global actions, user menu | Fixed top |
| **Sidebar** | Primary navigation | Fixed left |
| **Page Header** | Context, breadcrumbs | Top of content area |
| **Action Bar** | Primary actions for page | Below header |
| **Content Area** | Main workspace | Center |
| **Empty States** | Guidance when no data | Replaces content |
| **Loading States** | Feedback during ops | Inline/overlay |

### Design System Presets

**Typography:**
```
Page title: text-2xl (24px)
Section title: text-lg (18px)
Body/data: text-sm (14px)
Labels: text-xs (12px)
Monospace for data: font-mono
```

**Spacing:**
```
Sidebar width: w-64 (256px) or w-16 (64px collapsed)
Content padding: p-6 lg:p-8 (24-32px)
Card gaps: gap-4 lg:gap-6 (16-24px)
Dense tables: py-2 px-4 (8px × 16px)
```

**Color Strategy:**
- Neutral dominant: Backgrounds, borders, text
- Primary minimal: Active nav items, primary buttons
- Semantic colors: Success (green), warning (yellow), error (red), info (blue)
- High contrast data: Important metrics stand out

### Component Patterns

**Sidebar Navigation:**
```html
<aside class="fixed left-0 top-0 h-full w-64 bg-gray-900 text-gray-100">
  <div class="p-4 border-b border-gray-800">
    <img src="/logo.svg" alt="App" class="h-8" />
  </div>

  <nav class="p-4 space-y-1">
    <!-- Active item -->
    <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg bg-gray-800 text-white">
      <svg class="w-5 h-5"><!-- Icon --></svg>
      Dashboard
    </a>

    <!-- Inactive item -->
    <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg text-gray-400
                       hover:bg-gray-800 hover:text-white transition-colors">
      <svg class="w-5 h-5"><!-- Icon --></svg>
      Projects
    </a>
  </nav>
</aside>
```

**Data Table:**
```html
<div class="bg-white border border-gray-200 rounded-lg overflow-hidden">
  <table class="w-full">
    <thead class="bg-gray-50 border-b border-gray-200">
      <tr>
        <th class="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
          Name
        </th>
        <th class="px-4 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
          Status
        </th>
      </tr>
    </thead>
    <tbody class="divide-y divide-gray-200">
      <tr class="hover:bg-gray-50">
        <td class="px-4 py-3 text-sm text-gray-900">Item name</td>
        <td class="px-4 py-3">
          <span class="px-2 py-1 text-xs font-medium rounded-full bg-green-100 text-green-800">
            Active
          </span>
        </td>
      </tr>
    </tbody>
  </table>
</div>
```

**Empty State:**
```html
<div class="text-center py-16">
  <svg class="mx-auto h-16 w-16 text-gray-400"><!-- Illustration --></svg>
  <h3 class="mt-4 text-lg font-medium text-gray-900">No projects yet</h3>
  <p class="mt-2 text-sm text-gray-500 max-w-sm mx-auto">
    Get started by creating your first project.
  </p>
  <button class="mt-6 px-4 py-2 bg-primary-600 text-white rounded-lg text-sm font-medium
                 hover:bg-primary-700 transition-colors">
    Create Project
  </button>
</div>
```

### Archetype-Specific Anti-Patterns

| Anti-Pattern | Why It Fails | Fix |
|--------------|--------------|-----|
| Marketing-style spacing | Wastes screen real estate | Use compact spacing (a 4px step is one common choice) |
| Decorative elements | Distracts from data | Minimal, functional styling |
| Hidden navigation | Users can't find features | Visible sidebar/nav always |
| No loading feedback | Users think it's broken | Skeleton loaders, spinners |
| Modal overuse | Interrupts workflow | Inline editing, slide-overs |

---

## Archetype 3: Content/Blog

**Primary Goal:** Maximize readability and engagement
**Design Personality:** Warmth or Sophistication
**User Mindset:** Learning, exploring, might share

### Typical Sections

| Section | Purpose | Position |
|---------|---------|----------|
| **Header/Nav** | Site navigation, search | Fixed or static top |
| **Article Header** | Title, meta, author | Top of article |
| **Article Body** | Main content | Center, narrow width |
| **Author Bio** | Build connection | After article |
| **Related Content** | Increase engagement | After bio |
| **Newsletter CTA** | Capture readers | Inline or end |
| **Comments** | Community (optional) | End |

### Design System Presets

**Typography (optimized for reading):**
```
Article title: text-4xl lg:text-5xl (36-48px)
Section heads: text-2xl (24px)
Body: text-lg lg:text-xl (18-20px)
Body line-height: leading-relaxed (1.75)
Caption: text-sm text-gray-500
```

**Spacing:**
```
Article max-width: max-w-2xl or max-w-3xl (672-768px)
Paragraph spacing: space-y-6 (24px)
Section spacing: mt-12 (48px)
Image margins: my-8 (32px)
```

**Color Strategy:**
- High contrast text: Near-black on white/cream
- Minimal color: Links, code blocks, highlights
- Warm neutrals: Easier on eyes for long reading

### Component Patterns

**Article Header:**
```html
<header class="max-w-3xl mx-auto px-4 py-16 lg:py-24">
  <div class="flex items-center gap-2 text-sm text-gray-500 mb-4">
    <a href="#" class="text-primary-600 hover:underline">Category</a>
    <span>·</span>
    <time datetime="2026-01-20">January 20, 2026</time>
    <span>·</span>
    <span>8 min read</span>
  </div>

  <h1 class="text-4xl lg:text-5xl font-bold text-gray-900 leading-tight">
    Article Title That Captures Attention
  </h1>

  <p class="text-xl text-gray-600 mt-6 leading-relaxed">
    A compelling subheadline that expands on the title and hooks the reader.
  </p>

  <div class="flex items-center gap-4 mt-8 pt-8 border-t border-gray-100">
    <img src="/author.jpg" alt="Author" class="w-12 h-12 rounded-full" />
    <div>
      <p class="font-medium text-gray-900">Author Name</p>
      <p class="text-sm text-gray-500">Role or bio snippet</p>
    </div>
  </div>
</header>
```

**Article Body (Prose):**
```html
<article class="max-w-3xl mx-auto px-4 prose prose-lg prose-gray
                prose-headings:font-bold prose-a:text-primary-600
                prose-img:rounded-xl prose-code:text-primary-600">
  <!-- Content renders with Tailwind Typography plugin -->
  <p>First paragraph of the article...</p>

  <h2>Section Heading</h2>
  <p>Content continues...</p>

  <blockquote>
    Highlighted quote or key insight.
  </blockquote>
</article>
```

**Newsletter Inline CTA:**
```html
<aside class="max-w-3xl mx-auto px-4 my-12">
  <div class="bg-gray-50 rounded-2xl p-8 text-center">
    <h3 class="text-xl font-bold text-gray-900">
      Enjoying this article?
    </h3>
    <p class="text-gray-600 mt-2">
      Get more like this delivered to your inbox weekly.
    </p>
    <form class="mt-6 flex flex-col sm:flex-row gap-3 max-w-md mx-auto">
      <label for="newsletter-email" class="sr-only">Email address</label>
      <input id="newsletter-email" type="email" autocomplete="email" required
             placeholder="you@example.com"
             class="flex-1 px-4 py-3 rounded-lg border border-gray-300
                    focus:ring-2 focus:ring-primary-500 focus:border-primary-500" />
      <button type="submit" class="px-6 py-3 bg-primary-600 text-white rounded-lg font-medium
                     hover:bg-primary-700 transition-colors">
        Subscribe
      </button>
    </form>
  </div>
</aside>
```

### Archetype-Specific Anti-Patterns

| Anti-Pattern | Why It Fails | Fix |
|--------------|--------------|-----|
| Full-width text | Too wide to read | max-w-2xl or max-w-3xl |
| Tight line spacing | Eye strain | leading-relaxed (1.75) |
| Small body text | Reader fatigue | Around text-lg (18px) for long reading, unless the project sets its own size |
| Sidebar distractions | Breaks focus | Minimal or no sidebar |
| Auto-playing media | Annoying, data usage | User-initiated playback |

---

## Archetype 4: E-Commerce

**Primary Goal:** Drive purchases with trust and urgency
**Design Personality:** Warmth (lifestyle) or Function (utility)
**User Mindset:** Shopping, comparing, ready to buy

### Typical Sections

| Section | Purpose | Position |
|---------|---------|----------|
| **Header** | Search, cart, account | Fixed top |
| **Category Navigation** | Browse products | Below header |
| **Hero/Promo** | Featured items, sales | Top of homepage |
| **Product Grid** | Browse inventory | Main content |
| **Product Detail** | Make purchase decision | Single product page |
| **Cart** | Review before checkout | Slide-over or page |
| **Trust Signals** | Reduce purchase anxiety | Footer, product pages |

### Design System Presets

**Typography:**
```
Product title: text-xl lg:text-2xl (20-24px)
Price: text-2xl font-bold (24px)
Sale price: text-red-600
Original price: text-gray-500 line-through
Body: text-sm lg:text-base (14-16px)
```

**Spacing:**
```
Product card gap: gap-4 lg:gap-6 (16-24px)
Product grid: grid-cols-2 lg:grid-cols-4
Image aspect: aspect-square or aspect-[4/5]
```

**Color Strategy:**
- Neutral backgrounds: Let products shine
- Sale/urgency: Red or orange for discounts
- CTAs: High contrast, unmissable "Add to Cart"
- Trust: Green for security, blue for info

### Component Patterns

**Product Card:**
```html
<article class="group relative">
  <!-- The button sits beside the link, never inside it: a button inside a link is invalid HTML -->
  <a href="#" class="block">
    <div class="relative aspect-square bg-gray-100 rounded-lg overflow-hidden">
      <img src="/product.jpg" alt="Product name"
           class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300
                  motion-reduce:transition-none motion-reduce:group-hover:scale-100" />

      <!-- Sale badge -->
      <span class="absolute top-3 left-3 px-2 py-1 bg-red-600 text-white text-xs font-bold rounded">
        -20%
      </span>
    </div>

    <div class="mt-4">
      <p class="text-sm text-gray-500">Category</p>
      <h3 class="font-medium text-gray-900 mt-1 group-hover:text-primary-600 transition-colors">
        Product Name
      </h3>
      <div class="flex items-center gap-2 mt-2">
        <span class="text-lg font-bold text-gray-900">$79</span>
        <span class="text-sm text-gray-500 line-through">$99</span>
      </div>
    </div>
  </a>

  <!-- Quick add: shown on hover and keyboard focus with a pointer that hovers; always visible on
       touch screens, where there is no hover -->
  <!-- Positioned against the article; the image is its first child, so top-3 right-3 lands on
       the image's top-right corner, opposite the sale badge -->
  <button type="button"
          class="absolute top-3 right-3 px-3 py-2 bg-white text-gray-900 rounded-lg
                 font-medium text-sm shadow-lg
                 [@media(hover:hover)]:opacity-0
                 [@media(hover:hover)]:group-hover:opacity-100
                 [@media(hover:hover)]:focus-visible:opacity-100
                 transition-opacity">
    Quick add to cart
  </button>
</article>
```

**Add to Cart Button:**
```html
<button class="w-full py-4 bg-gray-900 text-white rounded-lg font-semibold
               hover:bg-gray-800 transition-colors flex items-center justify-center gap-2">
  <svg class="w-5 h-5"><!-- Cart icon --></svg>
  Add to Cart — $79
</button>

<!-- Loading state -->
<button disabled class="w-full py-4 bg-gray-900/75 text-white rounded-lg font-semibold
                        cursor-wait flex items-center justify-center gap-2">
  <svg class="w-5 h-5 animate-spin"><!-- Spinner --></svg>
  Adding...
</button>
```

**Trust Signals:**
```html
<div class="grid grid-cols-2 lg:grid-cols-4 gap-4 py-8 border-t border-gray-200">
  <div class="flex items-center gap-3">
    <svg class="w-8 h-8 text-gray-600"><!-- Shipping icon --></svg>
    <div>
      <p class="font-medium text-gray-900 text-sm">Free Shipping</p>
      <p class="text-xs text-gray-500">On orders over $50</p>
    </div>
  </div>

  <div class="flex items-center gap-3">
    <svg class="w-8 h-8 text-gray-600"><!-- Return icon --></svg>
    <div>
      <p class="font-medium text-gray-900 text-sm">Easy Returns</p>
      <p class="text-xs text-gray-500">30-day return policy</p>
    </div>
  </div>
  <!-- Repeat for secure checkout, customer support -->
</div>
```

### Archetype-Specific Anti-Patterns

| Anti-Pattern | Why It Fails | Fix |
|--------------|--------------|-----|
| Small product images | Can't see detail | Large, zoomable images |
| Hidden price | Frustrates shoppers | Price always visible |
| Complex checkout | Cart abandonment | Minimal steps, guest checkout |
| No urgency signals | Low conversion | Stock levels, sale timers |
| Missing trust badges | Purchase anxiety | Security seals, reviews, guarantees |

---

## Archetype 5: Portfolio/Creative

**Primary Goal:** Make memorable impression, showcase work
**Design Personality:** Expression or Boldness
**User Mindset:** Evaluating talent, looking for fit

### Typical Sections

| Section | Purpose | Position |
|---------|---------|----------|
| **Hero/Intro** | Strong first impression | Top |
| **Selected Work** | Best projects | Main focus |
| **About** | Personal story, skills | Mid or dedicated page |
| **Services** | What you offer (if applicable) | After work |
| **Testimonials** | Social proof from clients | Optional |
| **Contact** | Make it easy to reach out | Footer or dedicated page |

### Design System Presets

**Typography (expressive):**
```
Name/hero: text-6xl lg:text-8xl (60-96px)
Project titles: text-3xl lg:text-4xl (30-36px)
Body: text-base lg:text-lg (16-18px)
Accent font: Display or serif for headings
```

**Spacing:**
```
Hero padding: py-24 lg:py-40 (generous)
Project gaps: gap-8 lg:gap-16 (dramatic)
Full-bleed images: -mx-4 lg:mx-0
```

**Color Strategy:**
- Bold choice: Strong primary or dramatic dark/light
- Let work speak: Neutral backgrounds for project images
- Signature element: One memorable color or texture

### Component Patterns

**Hero (Name-focused):**
```html
<section class="min-h-screen flex items-center justify-center px-4">
  <div class="text-center">
    <h1 class="text-6xl lg:text-8xl font-bold text-gray-900 tracking-tight">
      Jane<br/>
      <span class="text-gray-600">Designer</span>
    </h1>
    <p class="text-xl text-gray-600 mt-8 max-w-md mx-auto">
      Creating digital experiences that feel inevitable.
    </p>
    <div class="flex justify-center gap-6 mt-12">
      <a href="#work" class="text-gray-900 hover:text-gray-600 transition-colors">
        View Work ↓
      </a>
    </div>
  </div>
</section>
```

**Project Card (Full-width):**
```html
<article class="group">
  <a href="#" class="block">
    <div class="relative aspect-[16/9] overflow-hidden rounded-xl">
      <img src="/project.jpg" alt="Project name"
           class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />

      <!-- Overlay on hover -->
      <div class="absolute inset-0 bg-black/50 opacity-0 group-hover:opacity-100
                  transition-opacity flex items-center justify-center">
        <span class="text-white font-medium">View Case Study →</span>
      </div>
    </div>

    <div class="mt-6 flex items-start justify-between">
      <div>
        <h3 class="text-2xl font-bold text-gray-900">Project Name</h3>
        <p class="text-gray-600 mt-1">Brand Identity, Web Design</p>
      </div>
      <span class="text-sm text-gray-500">2025</span>
    </div>
  </a>
</article>
```

**Minimal Contact:**
```html
<section class="py-24 text-center">
  <h2 class="text-4xl font-bold text-gray-900">Let's work together</h2>
  <p class="text-xl text-gray-600 mt-4">
    Have a project in mind? I'd love to hear about it.
  </p>
  <a href="mailto:hello@example.com"
     class="inline-block mt-8 px-8 py-4 bg-gray-900 text-white rounded-lg font-semibold
            hover:bg-gray-800 transition-colors">
    hello@example.com
  </a>
</section>
```

### Archetype-Specific Anti-Patterns

| Anti-Pattern | Why It Fails | Fix |
|--------------|--------------|-----|
| Busy backgrounds | Competes with work | Neutral, let work shine |
| Small project images | Doesn't showcase detail | Large, full-width images |
| Too much text | Portfolio is visual | Show work, minimal copy |
| Generic template | Doesn't show creativity | Custom, memorable element |
| No contact info | Missed opportunities | Multiple contact points |

---

## Archetype 6: Interactive Evidence Product

**Primary Goal:** Make a contestable thesis immediately legible and let readers inspect, segment, and test the evidence.
**Design Personality:** Boldness + Sophistication
**User Mindset:** Skimming first, then comparing, challenging, or looking up a relevant entity.

This archetype is the hybrid of an editorial argument and a stateful explorer. Do not flatten it into either a long article with embedded charts or a generic analytics dashboard.

### Typical Regions

| Region | Purpose | Position |
|---|---|---|
| **Thesis + visual reveal** | State the claim and make the first evidence memorable | Above the fold |
| **Question-led navigation** | Route by the reader's question, not internal artifact type | Immediately after reveal |
| **Guided evidence trail** | Move through the strongest findings and mechanisms | Early |
| **Open explorer workspace** | Filter, compare, and change views without losing state | Core workspace |
| **Entity evidence drawer/profile** | Inspect one record, source trail, and interpreted takeaway | From every relevant view |
| **Peer/market return path** | Reconnect the entity to its cohort and the whole | Persistent |
| **Method/evidence rail** | Show source, date, unit, denominator, confidence, and download | Beside active evidence |

### Interaction Grammar

```text
thesis -> overview -> segment -> entity -> peers -> return to whole
                 \-> chart | distribution | table (same selected state)
```

- Preserve cohort, date, unit, metric, and entity selection across views.
- Put filter state in the URL when practical so analysis can be shared.
- Write the finding into every chart header; use the subtitle for the evidence boundary.
- Use interactions only when they buy insight: predict, localize, compare, change lens, or descend to evidence.
- Keep the main visual evidence visible; do not collapse the charts by default.

### Archetype-Specific Anti-Patterns

| Anti-Pattern | Why It Fails | Fix |
|---|---|---|
| Opens on a wall of filters | No reason to explore | Lead with a claim and one proof-bearing view |
| Separate report and explorer states | Reader loses the argument or context | Let guided beats hand state into the workspace |
| Isolated charts | Comparisons reset and insights fragment | Coordinate views around one query state |
| Generic chart titles | Reader must infer the point | Use takeaway headline + scoped subtitle |
| Entity cul-de-sacs | Profiles do not teach the market | Add cohort, peer, and market return paths |
| Hidden method or missingness | Evidence looks more certain than it is | Show method, unknown, date, unit, and source near the view |
| Cosmetic interaction | Adds latency without insight | Require every interaction to answer a question |

### Reference Corpus

See [Interactive Evidence Products](../ux/interactive-evidence-products.md) for the full pattern, and [External Inspiration](external-inspiration.md) for reference sites.

---

## Archetype Selection Workflow

When starting a new design:

1. **Identify primary goal:** What must the design accomplish?
2. **Check the nearest archetype (optional):** compare your subject's needs against the table above to catch missing regions or anti-patterns, without adopting its look.
3. **Borrow what fits:** take only the typical sections and patterns your subject actually needs
4. **Customize:**
   - Apply brand colors and typography
   - Adjust spacing for content density
   - Add/remove optional sections
5. **Validate:** Check against archetype-specific anti-patterns

---

## Related Documents

- [Section Patterns](section-patterns.md) - Detailed section variations
- [Page Templates](page-templates.md) - Complete page layouts
- [Fatal Flaws](fatal_flaws.md) - Serious faults to check for in any archetype
- [Component Library](component-library.md) - Building block components
