---
description: Complete page templates (SaaS homepage, product landing, article, dashboard shell, portfolio) assembled from sections, with HTML and Tailwind code.
---
# Page Templates

A library of starting structures and worked examples. Nothing here is a rule. Restyle everything to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject.

Complete page layouts combining sections into ready-to-customize templates. Each template includes mobile and desktop views with full HTML/Tailwind code.

---

## Template Selection Guide

| Template | Best For | Archetype |
|----------|----------|-----------|
| [SaaS Homepage](#template-1-saas-homepage) | B2B software, conversion-focused | SaaS Landing |
| [Product Landing](#template-2-product-landing) | Single product, feature-focused | SaaS Landing |
| [Blog/Article](#template-3-blogarticle) | Content sites, long-form reading | Content/Blog |
| [Dashboard Shell](#template-4-dashboard-shell) | Admin interfaces, apps | Dashboard/App |
| [Portfolio](#template-5-portfolio) | Personal brand, creative showcase | Portfolio/Creative |

---

## Template 1: SaaS Homepage

**Sections:** Hero → Logo Bar → Problem/Solution → Features Bento → Testimonials → Pricing → FAQ → CTA → Footer

### Wireframe

```
Mobile (375px)              Desktop (1440px)
┌─────────────┐            ┌─────────────────────────────┐
│   [Logo]    │            │ [Logo]    Nav    Nav  [CTA] │
│─────────────│            ├─────────────────────────────┤
│             │            │                             │
│  Headline   │            │      Headline               │
│  Subhead    │            │      Subhead                │
│   [CTA]     │            │      [CTA] [CTA]            │
│   [CTA]     │            │                             │
│─────────────│            ├─────────────────────────────┤
│ Logo Logo   │            │ Logo  Logo  Logo  Logo  Logo│
│─────────────│            ├─────────────────────────────┤
│  Problem    │            │ Problem ┃ Visual            │
│  Visual     │            │         ┃                   │
│─────────────│            ├─────────────────────────────┤
│ ┌─────────┐ │            │ ┌───────┐ ┌───┐ ┌───┐      │
│ │Feature 1│ │            │ │  Big  │ │ 2 │ │ 3 │      │
│ └─────────┘ │            │ │   1   │ ├───┤ ├───┤      │
│ ┌─────────┐ │            │ │       │ │ 4 │ │ 5 │      │
│ │Feature 2│ │            │ └───────┘ └───┘ └───┘      │
│ └─────────┘ │            ├─────────────────────────────┤
│─────────────│            │ Quote         Quote         │
│  Quote      │            │ Author        Author        │
│  Author     │            ├─────────────────────────────┤
│─────────────│            │ [Starter] [Pro✓] [Enterprise│
│ [Starter]   │            ├─────────────────────────────┤
│ [Pro ✓]     │            │ FAQ Accordion               │
│ [Enterprise]│            ├─────────────────────────────┤
│─────────────│            │        Final CTA            │
│ FAQ Q&A     │            ├─────────────────────────────┤
│─────────────│            │ Col   Col   Col   Col       │
│ Final CTA   │            │         © 2026              │
│─────────────│            └─────────────────────────────┘
│ Link Link   │
│ © 2026      │
└─────────────┘
```

### Full Code

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SaaS Product - Tagline</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-white">
  <!-- Navigation -->
  <header class="sticky top-0 z-50 bg-white/95 backdrop-blur border-b border-gray-100">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16">
        <a href="/" class="text-xl font-bold text-gray-900">Logo</a>

        <!-- Desktop nav -->
        <nav class="hidden md:flex items-center gap-8">
          <a href="#features" class="text-gray-600 hover:text-gray-900 transition-colors">Features</a>
          <a href="#pricing" class="text-gray-600 hover:text-gray-900 transition-colors">Pricing</a>
          <a href="#" class="text-gray-600 hover:text-gray-900 transition-colors">Docs</a>
        </nav>

        <div class="hidden md:flex items-center gap-4">
          <a href="#" class="text-gray-600 hover:text-gray-900 transition-colors">Sign in</a>
          <a href="#" class="px-4 py-2 bg-gray-900 text-white rounded-lg font-medium hover:bg-gray-800 transition-colors">
            Start Free
          </a>
        </div>

        <!-- Mobile menu button -->
        <button class="md:hidden p-2" aria-label="Menu">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>
      </div>
    </div>
  </header>

  <main>
    <!-- Hero -->
    <section class="py-20 lg:py-28">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <span class="inline-block px-4 py-1.5 bg-blue-50 text-blue-700 rounded-full text-sm font-medium">
          Now in public beta
        </span>
        <h1 class="text-4xl sm:text-5xl lg:text-6xl font-bold text-gray-900 mt-6 leading-tight">
          The headline that explains<br class="hidden sm:block"/>
          <span class="text-blue-600">your value prop</span>
        </h1>
        <p class="text-xl text-gray-600 mt-6 max-w-2xl mx-auto">
          Supporting text that elaborates on the headline. Keep it to one or two
          sentences that explain what you do and who it's for.
        </p>
        <div class="flex flex-col sm:flex-row justify-center gap-4 mt-10">
          <a href="#" class="px-8 py-4 bg-gray-900 text-white rounded-lg font-semibold hover:bg-gray-800 transition-colors">
            Start Free Trial
          </a>
          <a href="#" class="px-8 py-4 bg-white text-gray-900 rounded-lg font-semibold border-2 border-gray-200 hover:border-gray-300 transition-colors">
            Watch Demo
          </a>
        </div>
      </div>
    </section>

    <!-- Logo Bar -->
    <section class="py-8 border-y border-gray-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <p class="text-center text-sm text-gray-500 mb-6">Trusted by teams at</p>
        <div class="flex flex-wrap justify-center items-center gap-x-12 gap-y-6">
          <div class="h-8 w-24 bg-gray-200 rounded"></div>
          <div class="h-8 w-24 bg-gray-200 rounded"></div>
          <div class="h-8 w-24 bg-gray-200 rounded"></div>
          <div class="h-8 w-24 bg-gray-200 rounded"></div>
          <div class="h-8 w-24 bg-gray-200 rounded"></div>
        </div>
      </div>
    </section>

    <!-- Problem/Solution -->
    <section class="py-16 lg:py-24">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
          <div>
            <span class="text-sm font-medium text-blue-600 uppercase tracking-wider">The Problem</span>
            <h2 class="text-3xl lg:text-4xl font-bold text-gray-900 mt-4">
              Your customers struggle with [pain point]
            </h2>
            <p class="text-lg text-gray-600 mt-4 leading-relaxed">
              Describe the problem your audience faces. Make them feel understood.
              Then transition to how you solve it differently.
            </p>
            <ul class="mt-8 space-y-3">
              <li class="flex items-center gap-3 text-gray-600">
                <svg class="w-5 h-5 text-blue-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                </svg>
                Benefit or solution point one
              </li>
              <li class="flex items-center gap-3 text-gray-600">
                <svg class="w-5 h-5 text-blue-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                </svg>
                Benefit or solution point two
              </li>
              <li class="flex items-center gap-3 text-gray-600">
                <svg class="w-5 h-5 text-blue-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                </svg>
                Benefit or solution point three
              </li>
            </ul>
          </div>
          <div class="bg-gray-100 rounded-2xl aspect-[4/3]">
            <!-- Product screenshot or illustration -->
          </div>
        </div>
      </div>
    </section>

    <!-- Features Bento -->
    <section id="features" class="py-16 lg:py-24 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-12">
          <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">Everything you need</h2>
          <p class="text-lg text-gray-600 mt-4 max-w-2xl mx-auto">
            Features designed to work together seamlessly.
          </p>
        </div>
        <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-4 lg:gap-6">
          <div class="lg:col-span-2 bg-blue-600 rounded-2xl p-8 text-white">
            <h3 class="text-2xl font-bold">Primary Feature</h3>
            <p class="text-blue-100 mt-2">Your most important feature explained clearly.</p>
          </div>
          <div class="bg-white rounded-2xl p-8 border border-gray-200">
            <h3 class="text-xl font-bold text-gray-900">Feature Two</h3>
            <p class="text-gray-600 mt-2">Brief description.</p>
          </div>
          <div class="bg-white rounded-2xl p-8 border border-gray-200">
            <h3 class="text-xl font-bold text-gray-900">Feature Three</h3>
            <p class="text-gray-600 mt-2">Brief description.</p>
          </div>
          <div class="bg-white rounded-2xl p-8 border border-gray-200">
            <h3 class="text-xl font-bold text-gray-900">Feature Four</h3>
            <p class="text-gray-600 mt-2">Brief description.</p>
          </div>
          <div class="bg-white rounded-2xl p-8 border border-gray-200">
            <h3 class="text-xl font-bold text-gray-900">Feature Five</h3>
            <p class="text-gray-600 mt-2">Brief description.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Testimonials -->
    <section class="py-16 lg:py-24">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-12">
          <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">Loved by teams</h2>
        </div>
        <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <div class="bg-white p-8 rounded-2xl border border-gray-200">
            <div class="flex gap-1 text-yellow-400 mb-4">★★★★★</div>
            <blockquote class="text-gray-700">"Quote from customer about specific results they achieved."</blockquote>
            <div class="flex items-center gap-4 mt-6">
              <div class="w-10 h-10 bg-gray-200 rounded-full"></div>
              <div>
                <p class="font-semibold text-gray-900">Name</p>
                <p class="text-sm text-gray-500">Title at Company</p>
              </div>
            </div>
          </div>
          <div class="bg-white p-8 rounded-2xl border border-gray-200">
            <div class="flex gap-1 text-yellow-400 mb-4">★★★★★</div>
            <blockquote class="text-gray-700">"Another testimonial with concrete details."</blockquote>
            <div class="flex items-center gap-4 mt-6">
              <div class="w-10 h-10 bg-gray-200 rounded-full"></div>
              <div>
                <p class="font-semibold text-gray-900">Name</p>
                <p class="text-sm text-gray-500">Title at Company</p>
              </div>
            </div>
          </div>
          <div class="bg-white p-8 rounded-2xl border border-gray-200">
            <div class="flex gap-1 text-yellow-400 mb-4">★★★★★</div>
            <blockquote class="text-gray-700">"Third testimonial for social proof."</blockquote>
            <div class="flex items-center gap-4 mt-6">
              <div class="w-10 h-10 bg-gray-200 rounded-full"></div>
              <div>
                <p class="font-semibold text-gray-900">Name</p>
                <p class="text-sm text-gray-500">Title at Company</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Pricing -->
    <section id="pricing" class="py-16 lg:py-24 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-12">
          <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">Simple pricing</h2>
          <p class="text-lg text-gray-600 mt-4">No hidden fees. Cancel anytime.</p>
        </div>
        <div class="grid lg:grid-cols-3 gap-8 max-w-5xl mx-auto">
          <!-- Starter -->
          <div class="bg-white border border-gray-200 rounded-2xl p-8">
            <h3 class="text-lg font-semibold text-gray-900">Starter</h3>
            <div class="mt-4"><span class="text-4xl font-bold">$9</span><span class="text-gray-600">/mo</span></div>
            <ul class="mt-6 space-y-3 text-gray-600">
              <li class="flex items-center gap-2">✓ Feature</li>
              <li class="flex items-center gap-2">✓ Feature</li>
            </ul>
            <button class="w-full mt-8 py-3 border-2 border-gray-200 rounded-lg font-semibold hover:border-gray-300 transition-colors">
              Get Started
            </button>
          </div>
          <!-- Pro (highlighted) -->
          <div class="bg-gray-900 text-white rounded-2xl p-8 relative">
            <span class="absolute -top-3 left-1/2 -translate-x-1/2 px-3 py-1 bg-blue-600 text-sm font-medium rounded-full">Popular</span>
            <h3 class="text-lg font-semibold">Pro</h3>
            <div class="mt-4"><span class="text-4xl font-bold">$29</span><span class="text-gray-400">/mo</span></div>
            <ul class="mt-6 space-y-3">
              <li class="flex items-center gap-2">✓ Everything in Starter</li>
              <li class="flex items-center gap-2">✓ More features</li>
            </ul>
            <button class="w-full mt-8 py-3 bg-white text-gray-900 rounded-lg font-semibold hover:bg-gray-100 transition-colors">
              Start Free Trial
            </button>
          </div>
          <!-- Enterprise -->
          <div class="bg-white border border-gray-200 rounded-2xl p-8">
            <h3 class="text-lg font-semibold text-gray-900">Enterprise</h3>
            <div class="mt-4"><span class="text-4xl font-bold">Custom</span></div>
            <ul class="mt-6 space-y-3 text-gray-600">
              <li class="flex items-center gap-2">✓ Everything in Pro</li>
              <li class="flex items-center gap-2">✓ Custom integrations</li>
            </ul>
            <button class="w-full mt-8 py-3 border-2 border-gray-200 rounded-lg font-semibold hover:border-gray-300 transition-colors">
              Contact Sales
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- FAQ -->
    <section class="py-16 lg:py-24">
      <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-12">
          <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">FAQ</h2>
        </div>
        <div class="divide-y divide-gray-200">
          <details class="py-4 group">
            <summary class="flex justify-between items-center cursor-pointer list-none font-semibold text-gray-900">
              Question one?
              <span class="ml-4">+</span>
            </summary>
            <p class="mt-4 text-gray-600">Answer to question one.</p>
          </details>
          <details class="py-4 group">
            <summary class="flex justify-between items-center cursor-pointer list-none font-semibold text-gray-900">
              Question two?
              <span class="ml-4">+</span>
            </summary>
            <p class="mt-4 text-gray-600">Answer to question two.</p>
          </details>
          <details class="py-4 group">
            <summary class="flex justify-between items-center cursor-pointer list-none font-semibold text-gray-900">
              Question three?
              <span class="ml-4">+</span>
            </summary>
            <p class="mt-4 text-gray-600">Answer to question three.</p>
          </details>
        </div>
      </div>
    </section>

    <!-- Final CTA -->
    <section class="py-16 lg:py-24 bg-gray-900">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-3xl lg:text-4xl font-bold text-white">Ready to get started?</h2>
        <p class="text-lg text-gray-400 mt-4">Join thousands of teams already using our platform.</p>
        <div class="flex flex-col sm:flex-row justify-center gap-4 mt-8">
          <a href="#" class="px-8 py-4 bg-white text-gray-900 rounded-lg font-semibold hover:bg-gray-100 transition-colors">
            Start Free Trial
          </a>
          <a href="#" class="px-8 py-4 border-2 border-white/30 text-white rounded-lg font-semibold hover:border-white/50 transition-colors">
            Talk to Sales
          </a>
        </div>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="bg-gray-900 text-gray-400 py-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="grid grid-cols-2 md:grid-cols-4 gap-8">
        <div class="col-span-2 md:col-span-1">
          <span class="text-white text-xl font-bold">Logo</span>
          <p class="mt-4 text-sm">Brief tagline or description.</p>
        </div>
        <div>
          <h3 class="text-white font-semibold mb-4">Product</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="#" class="hover:text-white transition-colors">Features</a></li>
            <li><a href="#" class="hover:text-white transition-colors">Pricing</a></li>
            <li><a href="#" class="hover:text-white transition-colors">Changelog</a></li>
          </ul>
        </div>
        <div>
          <h3 class="text-white font-semibold mb-4">Company</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="#" class="hover:text-white transition-colors">About</a></li>
            <li><a href="#" class="hover:text-white transition-colors">Blog</a></li>
            <li><a href="#" class="hover:text-white transition-colors">Careers</a></li>
          </ul>
        </div>
        <div>
          <h3 class="text-white font-semibold mb-4">Legal</h3>
          <ul class="space-y-2 text-sm">
            <li><a href="#" class="hover:text-white transition-colors">Privacy</a></li>
            <li><a href="#" class="hover:text-white transition-colors">Terms</a></li>
          </ul>
        </div>
      </div>
      <div class="mt-12 pt-8 border-t border-gray-800 text-sm text-center">
        © 2026 Company Name. All rights reserved.
      </div>
    </div>
  </footer>
</body>
</html>
```

### Customization Points

| Element | Classes to Change | Purpose |
|---------|-------------------|---------|
| Primary color | `bg-blue-600`, `text-blue-600` | Brand accent |
| Hero headline | `text-4xl sm:text-5xl lg:text-6xl` | Size adjustment |
| Section padding | `py-16 lg:py-24` | Vertical rhythm |
| Card corners | `rounded-2xl` | Border radius |
| Font | Add to `<html>` class | Typography |

---

## Template 2: Product Landing

**Sections:** Hero Split → Video Demo → Benefits → How It Works → Testimonial → Pricing Single → CTA

### Full Code

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Product Name - Tagline</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-white">
  <!-- Announcement Bar -->
  <div class="bg-gray-900 text-white text-center py-2 text-sm">
    🎉 Launch special: 50% off for the first 100 customers
    <a href="#" class="underline ml-2">Claim offer →</a>
  </div>

  <!-- Nav -->
  <header class="py-4">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between">
      <a href="/" class="text-xl font-bold text-gray-900">Product</a>
      <a href="#" class="px-6 py-2 bg-gray-900 text-white rounded-lg font-medium hover:bg-gray-800 transition-colors">
        Buy Now — $49
      </a>
    </div>
  </header>

  <main>
    <!-- Hero Split -->
    <section class="py-16 lg:py-24">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid lg:grid-cols-2 gap-12 items-center">
          <div>
            <span class="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-medium">
              Now available
            </span>
            <h1 class="text-4xl lg:text-5xl font-bold text-gray-900 mt-6 leading-tight">
              Product name that solves a specific problem
            </h1>
            <p class="text-xl text-gray-600 mt-6">
              One sentence describing the transformation. What does the customer
              get and how does their life improve?
            </p>
            <ul class="mt-8 space-y-3">
              <li class="flex items-center gap-3 text-gray-700">
                <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                </svg>
                Key benefit one
              </li>
              <li class="flex items-center gap-3 text-gray-700">
                <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                </svg>
                Key benefit two
              </li>
              <li class="flex items-center gap-3 text-gray-700">
                <svg class="w-5 h-5 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
                </svg>
                Key benefit three
              </li>
            </ul>
            <div class="flex flex-col sm:flex-row gap-4 mt-10">
              <a href="#" class="px-8 py-4 bg-gray-900 text-white rounded-lg font-semibold hover:bg-gray-800 transition-colors text-center">
                Buy Now — $49
              </a>
              <a href="#demo" class="px-8 py-4 text-gray-900 font-semibold hover:text-gray-600 transition-colors flex items-center justify-center gap-2">
                <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                  <path d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z"/>
                </svg>
                Watch Demo
              </a>
            </div>
          </div>
          <div class="bg-gray-100 rounded-2xl aspect-square">
            <!-- Product image or mockup -->
          </div>
        </div>
      </div>
    </section>

    <!-- Social proof mini -->
    <section class="py-8 border-y border-gray-100">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col sm:flex-row items-center justify-center gap-8">
          <div class="flex items-center gap-2">
            <div class="flex -space-x-2">
              <div class="w-8 h-8 bg-gray-300 rounded-full border-2 border-white"></div>
              <div class="w-8 h-8 bg-gray-300 rounded-full border-2 border-white"></div>
              <div class="w-8 h-8 bg-gray-300 rounded-full border-2 border-white"></div>
            </div>
            <span class="text-sm text-gray-600">500+ happy customers</span>
          </div>
          <div class="flex items-center gap-1">
            <span class="text-yellow-400">★★★★★</span>
            <span class="text-sm text-gray-600">4.9/5 rating</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Video Demo -->
    <section id="demo" class="py-16 lg:py-24 bg-gray-50">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-8">
          <h2 class="text-2xl lg:text-3xl font-bold text-gray-900">See it in action</h2>
        </div>
        <div class="aspect-video bg-gray-900 rounded-2xl flex items-center justify-center">
          <!-- Video embed or thumbnail with play button -->
          <button class="w-20 h-20 bg-white rounded-full flex items-center justify-center shadow-lg hover:scale-105 transition-transform">
            <svg class="w-8 h-8 text-gray-900 ml-1" fill="currentColor" viewBox="0 0 20 20">
              <path d="M6.3 2.841A1.5 1.5 0 004 4.11V15.89a1.5 1.5 0 002.3 1.269l9.344-5.89a1.5 1.5 0 000-2.538L6.3 2.84z"/>
            </svg>
          </button>
        </div>
      </div>
    </section>

    <!-- Benefits/How It Works -->
    <section class="py-16 lg:py-24">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-12">
          <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">How it works</h2>
        </div>
        <div class="grid md:grid-cols-3 gap-8 lg:gap-12">
          <div class="text-center">
            <div class="w-16 h-16 bg-gray-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
              <span class="text-2xl font-bold text-gray-900">1</span>
            </div>
            <h3 class="text-xl font-bold text-gray-900">Step One</h3>
            <p class="text-gray-600 mt-2">Brief explanation of the first step.</p>
          </div>
          <div class="text-center">
            <div class="w-16 h-16 bg-gray-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
              <span class="text-2xl font-bold text-gray-900">2</span>
            </div>
            <h3 class="text-xl font-bold text-gray-900">Step Two</h3>
            <p class="text-gray-600 mt-2">Brief explanation of the second step.</p>
          </div>
          <div class="text-center">
            <div class="w-16 h-16 bg-gray-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
              <span class="text-2xl font-bold text-gray-900">3</span>
            </div>
            <h3 class="text-xl font-bold text-gray-900">Step Three</h3>
            <p class="text-gray-600 mt-2">Brief explanation of the outcome.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Featured Testimonial -->
    <section class="py-16 lg:py-24 bg-gray-50">
      <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <div class="flex justify-center gap-1 text-yellow-400 text-2xl mb-6">★★★★★</div>
        <blockquote class="text-2xl lg:text-3xl text-gray-900 font-medium leading-relaxed">
          "This product completely changed how I work. I've saved hours every week
          and the results speak for themselves."
        </blockquote>
        <div class="flex items-center justify-center gap-4 mt-8">
          <div class="w-12 h-12 bg-gray-300 rounded-full"></div>
          <div class="text-left">
            <p class="font-semibold text-gray-900">Customer Name</p>
            <p class="text-gray-500">Title at Company</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Final CTA / Pricing -->
    <section class="py-16 lg:py-24">
      <div class="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">Get instant access</h2>
        <p class="text-lg text-gray-600 mt-4">
          One-time purchase. Lifetime updates. No subscription.
        </p>

        <div class="bg-white border-2 border-gray-900 rounded-2xl p-8 mt-8">
          <p class="text-5xl font-bold text-gray-900">$49</p>
          <p class="text-gray-600 mt-2 line-through">$99</p>
          <ul class="mt-8 space-y-3 text-left max-w-sm mx-auto">
            <li class="flex items-center gap-3">✓ Complete product access</li>
            <li class="flex items-center gap-3">✓ Lifetime updates</li>
            <li class="flex items-center gap-3">✓ 30-day money back guarantee</li>
            <li class="flex items-center gap-3">✓ Email support</li>
          </ul>
          <a href="#" class="block w-full mt-8 py-4 bg-gray-900 text-white rounded-lg font-semibold hover:bg-gray-800 transition-colors">
            Buy Now — $49
          </a>
          <p class="text-sm text-gray-500 mt-4">Secure checkout. Instant delivery.</p>
        </div>
      </div>
    </section>
  </main>

  <!-- Minimal Footer -->
  <footer class="py-8 border-t border-gray-200">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row justify-between items-center gap-4">
      <span class="text-gray-500 text-sm">© 2026 Product Name</span>
      <nav class="flex gap-6 text-sm text-gray-600">
        <a href="#" class="hover:text-gray-900">Privacy</a>
        <a href="#" class="hover:text-gray-900">Terms</a>
        <a href="#" class="hover:text-gray-900">Contact</a>
      </nav>
    </div>
  </footer>
</body>
</html>
```

---

## Template 3: Blog/Article

**Sections:** Header → Article Header → Article Body → Author Bio → Related Posts → Newsletter → Footer

### Full Code

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Article Title - Blog Name</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          typography: { DEFAULT: { css: { maxWidth: 'none' } } }
        }
      }
    }
  </script>
  <script src="https://cdn.tailwindcss.com?plugins=typography"></script>
</head>
<body class="bg-white">
  <!-- Header -->
  <header class="py-4 border-b border-gray-100">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between">
      <a href="/" class="text-xl font-bold text-gray-900">Blog Name</a>
      <nav class="hidden md:flex items-center gap-8">
        <a href="#" class="text-gray-600 hover:text-gray-900">Articles</a>
        <a href="#" class="text-gray-600 hover:text-gray-900">Topics</a>
        <a href="#" class="text-gray-600 hover:text-gray-900">About</a>
      </nav>
      <a href="#" class="px-4 py-2 bg-gray-900 text-white rounded-lg text-sm font-medium">Subscribe</a>
    </div>
  </header>

  <main>
    <!-- Article Header -->
    <header class="py-16 lg:py-20">
      <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center gap-2 text-sm text-gray-500 mb-4">
          <a href="#" class="text-blue-600 hover:underline">Category</a>
          <span>·</span>
          <time datetime="2026-01-20">January 20, 2026</time>
          <span>·</span>
          <span>8 min read</span>
        </div>

        <h1 class="text-4xl lg:text-5xl font-bold text-gray-900 leading-tight">
          Article Title That Captures Attention and Promises Value
        </h1>

        <p class="text-xl text-gray-600 mt-6 leading-relaxed">
          A compelling subheadline that expands on the title, hooks the reader,
          and gives them a reason to keep scrolling.
        </p>

        <div class="flex items-center gap-4 mt-8 pt-8 border-t border-gray-100">
          <img src="/author.jpg" alt="Author Name" class="w-12 h-12 rounded-full bg-gray-200" />
          <div>
            <p class="font-semibold text-gray-900">Author Name</p>
            <p class="text-sm text-gray-500">Brief bio or role</p>
          </div>
        </div>
      </div>
    </header>

    <!-- Featured Image -->
    <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 mb-12">
      <div class="aspect-[16/9] bg-gray-100 rounded-xl overflow-hidden">
        <img src="/featured.jpg" alt="Featured image" class="w-full h-full object-cover" />
      </div>
    </div>

    <!-- Article Body -->
    <article class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 prose prose-lg prose-gray">
      <p>
        Opening paragraph that draws the reader in. Use a hook, statistic,
        or compelling statement. Lorem ipsum dolor sit amet, consectetur
        adipiscing elit.
      </p>

      <h2>Section Heading</h2>

      <p>
        Content for this section. Vestibulum ante ipsum primis in faucibus
        orci luctus et ultrices posuere cubilia curae. Explain concepts
        clearly with examples.
      </p>

      <blockquote>
        "A highlighted quote or key insight that readers might share.
        Keep it memorable and quotable."
      </blockquote>

      <h2>Another Section</h2>

      <p>
        More content here. Include specific examples, data, or stories
        to support your points.
      </p>

      <ul>
        <li>Bullet point one with useful information</li>
        <li>Bullet point two with additional details</li>
        <li>Bullet point three wrapping up the list</li>
      </ul>

      <h2>Conclusion</h2>

      <p>
        Wrap up with a summary and call to action. What should the reader
        do next? How can they apply what they learned?
      </p>
    </article>

    <!-- Author Bio -->
    <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 mt-16 py-8 border-t border-b border-gray-100">
      <div class="flex gap-6">
        <img src="/author.jpg" alt="Author" class="w-16 h-16 rounded-full bg-gray-200 flex-shrink-0" />
        <div>
          <p class="font-semibold text-gray-900">Author Name</p>
          <p class="text-gray-600 mt-1">
            Bio paragraph about the author. What they do, what they write about,
            why readers should trust them.
          </p>
          <div class="flex gap-4 mt-4">
            <a href="#" class="text-gray-500 hover:text-gray-700">Twitter</a>
            <a href="#" class="text-gray-500 hover:text-gray-700">LinkedIn</a>
          </div>
        </div>
      </div>
    </div>

    <!-- Related Posts -->
    <section class="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <h2 class="text-2xl font-bold text-gray-900 mb-8">Related articles</h2>
      <div class="grid md:grid-cols-3 gap-8">
        <article class="group">
          <div class="aspect-[4/3] bg-gray-100 rounded-lg overflow-hidden mb-4">
            <img src="/related-1.jpg" alt="" class="w-full h-full object-cover group-hover:scale-105 transition-transform" />
          </div>
          <p class="text-sm text-gray-500">Category</p>
          <h3 class="font-semibold text-gray-900 mt-1 group-hover:text-blue-600 transition-colors">
            <a href="#">Related article title one</a>
          </h3>
        </article>
        <article class="group">
          <div class="aspect-[4/3] bg-gray-100 rounded-lg overflow-hidden mb-4">
            <img src="/related-2.jpg" alt="" class="w-full h-full object-cover group-hover:scale-105 transition-transform" />
          </div>
          <p class="text-sm text-gray-500">Category</p>
          <h3 class="font-semibold text-gray-900 mt-1 group-hover:text-blue-600 transition-colors">
            <a href="#">Related article title two</a>
          </h3>
        </article>
        <article class="group">
          <div class="aspect-[4/3] bg-gray-100 rounded-lg overflow-hidden mb-4">
            <img src="/related-3.jpg" alt="" class="w-full h-full object-cover group-hover:scale-105 transition-transform" />
          </div>
          <p class="text-sm text-gray-500">Category</p>
          <h3 class="font-semibold text-gray-900 mt-1 group-hover:text-blue-600 transition-colors">
            <a href="#">Related article title three</a>
          </h3>
        </article>
      </div>
    </section>

    <!-- Newsletter -->
    <section class="py-16 bg-gray-50">
      <div class="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-2xl font-bold text-gray-900">Subscribe to the newsletter</h2>
        <p class="text-gray-600 mt-2">Get new articles delivered to your inbox weekly.</p>
        <form class="mt-6 flex flex-col sm:flex-row gap-3 max-w-md mx-auto">
          <input type="email" placeholder="you@example.com"
                 class="flex-1 px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-blue-500" />
          <button class="px-6 py-3 bg-gray-900 text-white rounded-lg font-medium hover:bg-gray-800 transition-colors">
            Subscribe
          </button>
        </form>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="py-8 border-t border-gray-200">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row justify-between items-center gap-4">
      <span class="text-gray-500 text-sm">© 2026 Blog Name</span>
      <nav class="flex gap-6 text-sm text-gray-600">
        <a href="#">Privacy</a>
        <a href="#">RSS</a>
        <a href="#">Twitter</a>
      </nav>
    </div>
  </footer>
</body>
</html>
```

---

## Template 4: Dashboard Shell

**Sections:** Sidebar → Top Bar → Page Header → Content Area with Cards

### Full Code

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Dashboard - App Name</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-50">
  <div class="min-h-screen flex">
    <!-- Sidebar -->
    <aside class="hidden lg:flex lg:flex-col lg:w-64 lg:fixed lg:inset-y-0 bg-gray-900">
      <!-- Logo -->
      <div class="h-16 flex items-center px-6 border-b border-gray-800">
        <span class="text-white text-xl font-bold">App</span>
      </div>

      <!-- Navigation -->
      <nav class="flex-1 px-4 py-6 space-y-1 overflow-y-auto">
        <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg bg-gray-800 text-white">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"/>
          </svg>
          Dashboard
        </a>
        <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg text-gray-400 hover:bg-gray-800 hover:text-white transition-colors">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 7v10a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-6l-2-2H5a2 2 0 00-2 2z"/>
          </svg>
          Projects
        </a>
        <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg text-gray-400 hover:bg-gray-800 hover:text-white transition-colors">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197m13.5-9a2.5 2.5 0 11-5 0 2.5 2.5 0 015 0z"/>
          </svg>
          Team
        </a>
        <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg text-gray-400 hover:bg-gray-800 hover:text-white transition-colors">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/>
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
          </svg>
          Settings
        </a>
      </nav>

      <!-- User -->
      <div class="p-4 border-t border-gray-800">
        <div class="flex items-center gap-3">
          <div class="w-8 h-8 bg-gray-700 rounded-full"></div>
          <div class="flex-1 min-w-0">
            <p class="text-sm font-medium text-white truncate">User Name</p>
            <p class="text-xs text-gray-400 truncate">user@example.com</p>
          </div>
        </div>
      </div>
    </aside>

    <!-- Main content -->
    <div class="flex-1 lg:pl-64">
      <!-- Top bar -->
      <header class="h-16 bg-white border-b border-gray-200 flex items-center justify-between px-4 lg:px-8">
        <!-- Mobile menu button -->
        <button class="lg:hidden p-2">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>

        <!-- Search -->
        <div class="flex-1 max-w-lg mx-4">
          <div class="relative">
            <svg class="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
            </svg>
            <input type="search" placeholder="Search..."
                   class="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500" />
          </div>
        </div>

        <!-- User menu -->
        <div class="flex items-center gap-4">
          <button class="relative p-2 text-gray-500 hover:text-gray-700">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"/>
            </svg>
            <span class="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
          </button>
          <div class="w-8 h-8 bg-gray-200 rounded-full"></div>
        </div>
      </header>

      <!-- Page content -->
      <main class="p-4 lg:p-8">
        <!-- Page header -->
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-8">
          <div>
            <h1 class="text-2xl font-bold text-gray-900">Dashboard</h1>
            <p class="text-gray-500 mt-1">Welcome back, here's what's happening.</p>
          </div>
          <button class="px-4 py-2 bg-gray-900 text-white rounded-lg font-medium hover:bg-gray-800 transition-colors">
            New Project
          </button>
        </div>

        <!-- Stats cards -->
        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          <div class="bg-white p-6 rounded-xl border border-gray-200">
            <p class="text-sm text-gray-500">Total Revenue</p>
            <p class="text-2xl font-bold text-gray-900 mt-1">$45,231</p>
            <p class="text-sm text-green-600 mt-2">↑ 12% from last month</p>
          </div>
          <div class="bg-white p-6 rounded-xl border border-gray-200">
            <p class="text-sm text-gray-500">Active Users</p>
            <p class="text-2xl font-bold text-gray-900 mt-1">2,350</p>
            <p class="text-sm text-green-600 mt-2">↑ 8% from last month</p>
          </div>
          <div class="bg-white p-6 rounded-xl border border-gray-200">
            <p class="text-sm text-gray-500">Projects</p>
            <p class="text-2xl font-bold text-gray-900 mt-1">12</p>
            <p class="text-sm text-gray-500 mt-2">4 active</p>
          </div>
          <div class="bg-white p-6 rounded-xl border border-gray-200">
            <p class="text-sm text-gray-500">Tasks Completed</p>
            <p class="text-2xl font-bold text-gray-900 mt-1">89%</p>
            <p class="text-sm text-green-600 mt-2">↑ 5% from last week</p>
          </div>
        </div>

        <!-- Data table -->
        <div class="bg-white rounded-xl border border-gray-200 overflow-hidden">
          <div class="px-6 py-4 border-b border-gray-200">
            <h2 class="font-semibold text-gray-900">Recent Projects</h2>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full">
              <thead class="bg-gray-50 border-b border-gray-200">
                <tr>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Name</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Status</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Progress</th>
                  <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Due Date</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200">
                <tr class="hover:bg-gray-50">
                  <td class="px-6 py-4 text-sm text-gray-900">Website Redesign</td>
                  <td class="px-6 py-4">
                    <span class="px-2 py-1 text-xs font-medium rounded-full bg-green-100 text-green-800">Active</span>
                  </td>
                  <td class="px-6 py-4">
                    <div class="w-full bg-gray-200 rounded-full h-2">
                      <div class="bg-green-600 h-2 rounded-full" style="width: 75%"></div>
                    </div>
                  </td>
                  <td class="px-6 py-4 text-sm text-gray-500">Jan 31, 2026</td>
                </tr>
                <tr class="hover:bg-gray-50">
                  <td class="px-6 py-4 text-sm text-gray-900">Mobile App</td>
                  <td class="px-6 py-4">
                    <span class="px-2 py-1 text-xs font-medium rounded-full bg-yellow-100 text-yellow-800">In Review</span>
                  </td>
                  <td class="px-6 py-4">
                    <div class="w-full bg-gray-200 rounded-full h-2">
                      <div class="bg-yellow-500 h-2 rounded-full" style="width: 90%"></div>
                    </div>
                  </td>
                  <td class="px-6 py-4 text-sm text-gray-500">Feb 15, 2026</td>
                </tr>
                <tr class="hover:bg-gray-50">
                  <td class="px-6 py-4 text-sm text-gray-900">API Integration</td>
                  <td class="px-6 py-4">
                    <span class="px-2 py-1 text-xs font-medium rounded-full bg-gray-100 text-gray-800">Planning</span>
                  </td>
                  <td class="px-6 py-4">
                    <div class="w-full bg-gray-200 rounded-full h-2">
                      <div class="bg-gray-400 h-2 rounded-full" style="width: 15%"></div>
                    </div>
                  </td>
                  <td class="px-6 py-4 text-sm text-gray-500">Mar 1, 2026</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </main>
    </div>
  </div>
</body>
</html>
```

---

## Template 5: Portfolio

**Sections:** Hero → Project Grid → About → Contact → Footer

### Full Code

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Name - Designer</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-white">
  <!-- Minimal nav -->
  <header class="py-6">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex items-center justify-between">
      <a href="/" class="text-lg font-bold text-gray-900">Name</a>
      <nav class="flex items-center gap-8">
        <a href="#work" class="text-gray-600 hover:text-gray-900 transition-colors">Work</a>
        <a href="#about" class="text-gray-600 hover:text-gray-900 transition-colors">About</a>
        <a href="#contact" class="text-gray-600 hover:text-gray-900 transition-colors">Contact</a>
      </nav>
    </div>
  </header>

  <main>
    <!-- Hero -->
    <section class="min-h-[80vh] flex items-center py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 class="text-5xl sm:text-6xl lg:text-8xl font-bold text-gray-900 leading-tight">
          Hi, I'm <span class="text-gray-400">Name</span>
        </h1>
        <p class="text-2xl lg:text-3xl text-gray-600 mt-6 max-w-2xl">
          A designer crafting digital experiences that feel inevitable.
          Currently available for projects.
        </p>
        <div class="flex gap-6 mt-10">
          <a href="#work" class="text-gray-900 font-medium hover:text-gray-600 transition-colors">
            View Work ↓
          </a>
          <a href="mailto:hello@example.com" class="text-gray-900 font-medium hover:text-gray-600 transition-colors">
            Get in touch →
          </a>
        </div>
      </div>
    </section>

    <!-- Work -->
    <section id="work" class="py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h2 class="text-3xl font-bold text-gray-900 mb-12">Selected Work</h2>

        <div class="space-y-16">
          <!-- Project 1 -->
          <article class="group">
            <a href="#" class="block">
              <div class="aspect-[16/9] bg-gray-100 rounded-2xl overflow-hidden">
                <img src="/project-1.jpg" alt="Project name"
                     class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />
              </div>
              <div class="mt-6 flex flex-col lg:flex-row lg:items-end lg:justify-between">
                <div>
                  <h3 class="text-2xl font-bold text-gray-900 group-hover:text-gray-600 transition-colors">
                    Project Name
                  </h3>
                  <p class="text-gray-600 mt-1">Brand Identity, Web Design</p>
                </div>
                <span class="text-gray-500 mt-2 lg:mt-0">2025</span>
              </div>
            </a>
          </article>

          <!-- Project 2 -->
          <article class="group">
            <a href="#" class="block">
              <div class="aspect-[16/9] bg-gray-100 rounded-2xl overflow-hidden">
                <img src="/project-2.jpg" alt="Project name"
                     class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />
              </div>
              <div class="mt-6 flex flex-col lg:flex-row lg:items-end lg:justify-between">
                <div>
                  <h3 class="text-2xl font-bold text-gray-900 group-hover:text-gray-600 transition-colors">
                    Another Project
                  </h3>
                  <p class="text-gray-600 mt-1">App Design, UX Strategy</p>
                </div>
                <span class="text-gray-500 mt-2 lg:mt-0">2024</span>
              </div>
            </a>
          </article>

          <!-- Project 3 -->
          <article class="group">
            <a href="#" class="block">
              <div class="aspect-[16/9] bg-gray-100 rounded-2xl overflow-hidden">
                <img src="/project-3.jpg" alt="Project name"
                     class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />
              </div>
              <div class="mt-6 flex flex-col lg:flex-row lg:items-end lg:justify-between">
                <div>
                  <h3 class="text-2xl font-bold text-gray-900 group-hover:text-gray-600 transition-colors">
                    Third Project
                  </h3>
                  <p class="text-gray-600 mt-1">Website Design</p>
                </div>
                <span class="text-gray-500 mt-2 lg:mt-0">2024</span>
              </div>
            </a>
          </article>
        </div>
      </div>
    </section>

    <!-- About -->
    <section id="about" class="py-20 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid lg:grid-cols-2 gap-12 items-center">
          <div class="aspect-square bg-gray-200 rounded-2xl overflow-hidden">
            <img src="/portrait.jpg" alt="Portrait" class="w-full h-full object-cover" />
          </div>
          <div>
            <h2 class="text-3xl font-bold text-gray-900">About me</h2>
            <p class="text-lg text-gray-600 mt-6 leading-relaxed">
              I'm a designer with 8 years of experience creating digital products
              that people love to use. I specialize in brand identity, web design,
              and user experience.
            </p>
            <p class="text-lg text-gray-600 mt-4 leading-relaxed">
              When I'm not designing, you'll find me hiking, reading, or
              experimenting with new tools and techniques.
            </p>
            <div class="flex gap-6 mt-8">
              <a href="#" class="text-gray-900 font-medium hover:text-gray-600">Twitter</a>
              <a href="#" class="text-gray-900 font-medium hover:text-gray-600">LinkedIn</a>
              <a href="#" class="text-gray-900 font-medium hover:text-gray-600">Dribbble</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Contact -->
    <section id="contact" class="py-24">
      <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-4xl lg:text-5xl font-bold text-gray-900">
          Let's work together
        </h2>
        <p class="text-xl text-gray-600 mt-6">
          Have a project in mind? I'd love to hear about it.
        </p>
        <a href="mailto:hello@example.com"
           class="inline-block mt-10 px-10 py-5 bg-gray-900 text-white rounded-lg text-lg font-semibold hover:bg-gray-800 transition-colors">
          hello@example.com
        </a>
      </div>
    </section>
  </main>

  <!-- Footer -->
  <footer class="py-8 border-t border-gray-100">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row justify-between items-center gap-4">
      <span class="text-gray-500 text-sm">© 2026 Name. All rights reserved.</span>
      <nav class="flex gap-6 text-sm text-gray-600">
        <a href="#">Twitter</a>
        <a href="#">LinkedIn</a>
        <a href="#">Dribbble</a>
      </nav>
    </div>
  </footer>
</body>
</html>
```

---

## Related Documents

- [Section Patterns](section-patterns.md) - Individual section variations
- [Design Archetypes](design_archetypes.md) - Project type guidance
- [Component Library](component-library.md) - Smaller components
- [Micro-Interactions](micro-interactions.md) - Animation patterns
