---
description: Full-page section patterns (heroes, social proof, features, pricing, CTAs, FAQs, footers and more) with several variants each, in HTML and Tailwind.
---
# Section Patterns

A library of starting structures and worked examples. Nothing here is a rule. Restyle everything to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject.

Full-page section patterns with multiple variants. Each section includes complete HTML/Tailwind code ready for customization.

---

## Hero Sections

### Hero: Centered (Conversion-Focused)

Classic, high-converting hero with centered text and dual CTAs.

```html
<section class="py-24 lg:py-32">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
    <!-- Optional eyebrow -->
    <span class="inline-block px-4 py-1.5 bg-primary-50 text-primary-700 rounded-full text-sm font-medium">
      New: Feature announcement
    </span>

    <h1 class="text-5xl lg:text-7xl font-bold text-gray-900 mt-6 leading-tight">
      Clear value proposition<br class="hidden lg:block" />
      <span class="text-primary-600">with emphasis</span>
    </h1>

    <p class="text-xl text-gray-600 mt-6 max-w-2xl mx-auto leading-relaxed">
      Supporting description that expands on the headline.
      Keep it to 1-2 sentences maximum.
    </p>

    <div class="flex flex-col sm:flex-row justify-center gap-4 mt-10">
      <a href="#" class="px-8 py-4 bg-gray-900 text-white rounded-lg font-semibold
                        hover:bg-gray-800 transition-colors">
        Primary CTA
      </a>
      <a href="#" class="px-8 py-4 bg-white text-gray-900 rounded-lg font-semibold
                        border-2 border-gray-300 hover:border-gray-400 transition-colors">
        Secondary CTA
      </a>
    </div>

    <!-- Optional social proof -->
    <div class="mt-12 flex flex-col items-center gap-4">
      <div class="flex -space-x-2">
        <img src="/avatar-1.jpg" alt="" class="w-10 h-10 rounded-full border-2 border-white" />
        <img src="/avatar-2.jpg" alt="" class="w-10 h-10 rounded-full border-2 border-white" />
        <img src="/avatar-3.jpg" alt="" class="w-10 h-10 rounded-full border-2 border-white" />
      </div>
      <p class="text-sm text-gray-500">
        Trusted by <span class="font-semibold text-gray-700">10,000+</span> customers
      </p>
    </div>
  </div>
</section>
```

---

### Hero: Split (Image Right)

Text on left, visual on right. Great for product screenshots.

```html
<section class="py-16 lg:py-24">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
      <!-- Text content -->
      <div>
        <span class="text-sm font-medium text-primary-600 uppercase tracking-wider">
          Category
        </span>
        <h1 class="text-4xl lg:text-5xl font-bold text-gray-900 mt-4 leading-tight">
          Headline that speaks to the reader
        </h1>
        <p class="text-lg text-gray-600 mt-6 leading-relaxed">
          A longer description works well here since you have the space.
          Explain the key benefit and what makes you different.
        </p>

        <ul class="mt-8 space-y-3">
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check icon --></svg>
            Benefit or feature one
          </li>
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check icon --></svg>
            Benefit or feature two
          </li>
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check icon --></svg>
            Benefit or feature three
          </li>
        </ul>

        <div class="flex flex-col sm:flex-row gap-4 mt-10">
          <a href="#" class="px-6 py-3 bg-primary-600 text-white rounded-lg font-semibold
                            hover:bg-primary-700 transition-colors text-center">
            Get Started
          </a>
          <a href="#" class="px-6 py-3 text-gray-900 font-semibold
                            hover:text-primary-600 transition-colors flex items-center justify-center gap-2">
            Watch Demo
            <svg class="w-5 h-5"><!-- Play icon --></svg>
          </a>
        </div>
      </div>

      <!-- Visual -->
      <div class="relative">
        <div class="aspect-[4/3] bg-gradient-to-br from-gray-100 to-gray-200 rounded-2xl overflow-hidden shadow-2xl">
          <img src="/product-screenshot.png" alt="Product interface"
               class="w-full h-full object-cover" />
        </div>
        <!-- Optional decorative element -->
        <div class="absolute -z-10 -bottom-4 -right-4 w-full h-full bg-primary-100 rounded-2xl"></div>
      </div>
    </div>
  </div>
</section>
```

---

### Hero: Video Background

Full-screen video with overlay text. High impact but use sparingly.

```html
<section class="relative min-h-screen flex items-center justify-center overflow-hidden">
  <!-- Video background -->
  <video autoplay muted loop playsinline
         class="absolute inset-0 w-full h-full object-cover">
    <source src="/hero-video.mp4" type="video/mp4" />
  </video>

  <!-- Overlay -->
  <div class="absolute inset-0 bg-black/60"></div>

  <!-- Content -->
  <div class="relative z-10 text-center px-4 max-w-4xl">
    <h1 class="text-5xl lg:text-7xl font-bold text-white leading-tight">
      Bold statement that<br class="hidden lg:block" />
      demands attention
    </h1>
    <p class="text-xl text-white/80 mt-6 max-w-2xl mx-auto">
      Supporting text with enough contrast to read.
    </p>
    <div class="flex flex-col sm:flex-row justify-center gap-4 mt-10">
      <a href="#" class="px-8 py-4 bg-white text-gray-900 rounded-lg font-semibold
                        hover:bg-gray-100 transition-colors">
        Primary Action
      </a>
      <a href="#" class="px-8 py-4 border-2 border-white text-white rounded-lg font-semibold
                        hover:bg-white/10 transition-colors">
        Learn More
      </a>
    </div>
  </div>

  <!-- Scroll indicator -->
  <div class="absolute bottom-8 left-1/2 -translate-x-1/2 animate-bounce">
    <svg class="w-6 h-6 text-white"><!-- Down arrow --></svg>
  </div>
</section>
```

---

### Hero: Animated (Fade-up on Load)

Staggered entrance animation for polish.

```html
<section class="py-24 lg:py-32">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
    <span class="inline-block animate-[fadeUp_0.6s_ease-out_forwards] opacity-0
                 px-4 py-1.5 bg-primary-50 text-primary-700 rounded-full text-sm font-medium">
      Announcement
    </span>

    <h1 class="text-5xl lg:text-7xl font-bold text-gray-900 mt-6 leading-tight
               animate-[fadeUp_0.6s_ease-out_0.1s_forwards] opacity-0">
      Headline with impact
    </h1>

    <p class="text-xl text-gray-600 mt-6 max-w-2xl mx-auto
              animate-[fadeUp_0.6s_ease-out_0.2s_forwards] opacity-0">
      Description that builds on the headline.
    </p>

    <div class="flex justify-center gap-4 mt-10
                animate-[fadeUp_0.6s_ease-out_0.3s_forwards] opacity-0">
      <!-- CTAs -->
    </div>
  </div>
</section>

<style>
  @keyframes fadeUp {
    from {
      opacity: 0;
      transform: translateY(20px);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }
</style>
```

---

## Social Proof Sections

Illustrative structure only. Use real testimonials the project supplies; with none, leave the section out. Never invent a customer, a quote or a figure.

### Logo Bar (Grayscale to Color)

Client logos with hover effect.

```html
<section class="py-12 border-y border-gray-100">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <p class="text-center text-sm text-gray-500 mb-8">
      Trusted by teams at world-class companies
    </p>
    <div class="flex flex-wrap justify-center items-center gap-x-12 gap-y-8">
      <img src="/logos/company-1.svg" alt="Company 1"
           class="h-8 lg:h-10 grayscale opacity-60 hover:grayscale-0 hover:opacity-100 transition-all" />
      <img src="/logos/company-2.svg" alt="Company 2"
           class="h-8 lg:h-10 grayscale opacity-60 hover:grayscale-0 hover:opacity-100 transition-all" />
      <img src="/logos/company-3.svg" alt="Company 3"
           class="h-8 lg:h-10 grayscale opacity-60 hover:grayscale-0 hover:opacity-100 transition-all" />
      <img src="/logos/company-4.svg" alt="Company 4"
           class="h-8 lg:h-10 grayscale opacity-60 hover:grayscale-0 hover:opacity-100 transition-all" />
      <img src="/logos/company-5.svg" alt="Company 5"
           class="h-8 lg:h-10 grayscale opacity-60 hover:grayscale-0 hover:opacity-100 transition-all" />
    </div>
  </div>
</section>
```

---

### Stats Bar

Big numbers that impress.

```html
<section class="py-16 bg-gray-900">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid grid-cols-2 lg:grid-cols-4 gap-8 text-center">
      <div>
        <p class="text-4xl lg:text-5xl font-bold text-white">10K+</p>
        <p class="text-gray-400 mt-2">Active users</p>
      </div>
      <div>
        <p class="text-4xl lg:text-5xl font-bold text-white">99.9%</p>
        <p class="text-gray-400 mt-2">Uptime SLA</p>
      </div>
      <div>
        <p class="text-4xl lg:text-5xl font-bold text-white">50M+</p>
        <p class="text-gray-400 mt-2">API requests/day</p>
      </div>
      <div>
        <p class="text-4xl lg:text-5xl font-bold text-white">4.9</p>
        <p class="text-gray-400 mt-2">Customer rating</p>
      </div>
    </div>
  </div>
</section>
```

---

### Testimonial Cards (Grid)

Multiple testimonials in a grid.

```html
<section class="py-16 lg:py-24">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="text-center mb-12">
      <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">
        What our customers say
      </h2>
    </div>

    <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-6 lg:gap-8">
      <!-- Testimonial card -->
      <div class="bg-white p-6 lg:p-8 rounded-2xl border border-gray-200">
        <!-- Stars -->
        <div class="flex gap-1 text-yellow-400">
          <svg class="w-5 h-5 fill-current"><!-- Star --></svg>
          <svg class="w-5 h-5 fill-current"><!-- Star --></svg>
          <svg class="w-5 h-5 fill-current"><!-- Star --></svg>
          <svg class="w-5 h-5 fill-current"><!-- Star --></svg>
          <svg class="w-5 h-5 fill-current"><!-- Star --></svg>
        </div>

        <blockquote class="text-gray-700 mt-4 leading-relaxed">
          "Testimonial text that feels authentic and specific. Mention concrete
          results when possible."
        </blockquote>

        <div class="flex items-center gap-4 mt-6">
          <img src="/avatar.jpg" alt="Customer name" class="w-12 h-12 rounded-full" />
          <div>
            <p class="font-semibold text-gray-900">[Customer name]</p>
            <p class="text-sm text-gray-500">[Role, company]</p>
          </div>
        </div>
      </div>

      <!-- Repeat for more testimonials -->
    </div>
  </div>
</section>
```

---

### Testimonial: Featured Quote

Single prominent testimonial.

```html
<section class="py-16 lg:py-24 bg-gray-50">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
    <img src="/company-logo.svg" alt="Company" class="h-8 mx-auto mb-8 grayscale" />

    <blockquote class="text-2xl lg:text-3xl text-gray-900 leading-relaxed font-medium">
      "[A real customer quote, used with permission. Include a number only when the customer supplied it.]"
    </blockquote>

    <div class="flex items-center justify-center gap-4 mt-8">
      <img src="/avatar.jpg" alt="Customer" class="w-14 h-14 rounded-full" />
      <div class="text-left">
        <p class="font-semibold text-gray-900">[Customer name]</p>
        <p class="text-gray-500">[Role, company]</p>
      </div>
    </div>
  </div>
</section>
```

---

## Feature Sections

### Features: Bento Grid

Asymmetric layout for visual interest.

```html
<section class="py-16 lg:py-24">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="text-center mb-12">
      <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">
        Everything you need
      </h2>
      <p class="text-lg text-gray-600 mt-4 max-w-2xl mx-auto">
        A complete platform with features that work together.
      </p>
    </div>

    <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-4 lg:gap-6">
      <!-- Large feature (spans 2 cols) -->
      <div class="lg:col-span-2 bg-gradient-to-br from-primary-500 to-primary-600
                  rounded-3xl p-8 lg:p-10 text-white">
        <div class="max-w-lg">
          <div class="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center mb-6">
            <svg class="w-6 h-6"><!-- Icon --></svg>
          </div>
          <h3 class="text-2xl font-bold">Primary Feature</h3>
          <p class="text-white/80 mt-3 leading-relaxed">
            Detailed description of your most important feature.
            Explain the benefit, not just what it does.
          </p>
        </div>
      </div>

      <!-- Regular feature -->
      <div class="bg-gray-100 rounded-3xl p-8">
        <div class="w-12 h-12 bg-white rounded-xl flex items-center justify-center mb-6 shadow-sm">
          <svg class="w-6 h-6 text-gray-700"><!-- Icon --></svg>
        </div>
        <h3 class="text-xl font-bold text-gray-900">Feature Two</h3>
        <p class="text-gray-600 mt-2">
          Brief description of this feature.
        </p>
      </div>

      <!-- More features -->
      <div class="bg-gray-100 rounded-3xl p-8">
        <div class="w-12 h-12 bg-white rounded-xl flex items-center justify-center mb-6 shadow-sm">
          <svg class="w-6 h-6 text-gray-700"><!-- Icon --></svg>
        </div>
        <h3 class="text-xl font-bold text-gray-900">Feature Three</h3>
        <p class="text-gray-600 mt-2">
          Brief description of this feature.
        </p>
      </div>

      <div class="bg-gray-100 rounded-3xl p-8">
        <div class="w-12 h-12 bg-white rounded-xl flex items-center justify-center mb-6 shadow-sm">
          <svg class="w-6 h-6 text-gray-700"><!-- Icon --></svg>
        </div>
        <h3 class="text-xl font-bold text-gray-900">Feature Four</h3>
        <p class="text-gray-600 mt-2">
          Brief description of this feature.
        </p>
      </div>

      <div class="bg-gray-100 rounded-3xl p-8">
        <div class="w-12 h-12 bg-white rounded-xl flex items-center justify-center mb-6 shadow-sm">
          <svg class="w-6 h-6 text-gray-700"><!-- Icon --></svg>
        </div>
        <h3 class="text-xl font-bold text-gray-900">Feature Five</h3>
        <p class="text-gray-600 mt-2">
          Brief description of this feature.
        </p>
      </div>
    </div>
  </div>
</section>
```

---

### Features: Alternating (Zigzag)

Image + text alternating sides.

```html
<section class="py-16 lg:py-24">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <!-- Feature 1: Image right -->
    <div class="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center">
      <div>
        <span class="text-sm font-medium text-primary-600 uppercase tracking-wider">
          Feature category
        </span>
        <h2 class="text-3xl lg:text-4xl font-bold text-gray-900 mt-4">
          Feature headline that explains the benefit
        </h2>
        <p class="text-lg text-gray-600 mt-4 leading-relaxed">
          Detailed description of this feature. Focus on what the user
          gains, not just what the feature does technically.
        </p>
        <a href="#" class="inline-flex items-center gap-2 text-primary-600 font-semibold mt-6
                          hover:text-primary-700 transition-colors">
          Learn more
          <svg class="w-4 h-4"><!-- Arrow --></svg>
        </a>
      </div>
      <div class="bg-gray-100 rounded-2xl aspect-[4/3] overflow-hidden">
        <img src="/feature-1.png" alt="Feature illustration" class="w-full h-full object-cover" />
      </div>
    </div>

    <!-- Feature 2: Image left (reversed) -->
    <div class="grid lg:grid-cols-2 gap-12 lg:gap-16 items-center mt-24">
      <div class="lg:order-2">
        <span class="text-sm font-medium text-primary-600 uppercase tracking-wider">
          Feature category
        </span>
        <h2 class="text-3xl lg:text-4xl font-bold text-gray-900 mt-4">
          Another feature with a clear benefit
        </h2>
        <p class="text-lg text-gray-600 mt-4 leading-relaxed">
          Description of this feature with focus on user outcomes.
        </p>
        <a href="#" class="inline-flex items-center gap-2 text-primary-600 font-semibold mt-6
                          hover:text-primary-700 transition-colors">
          Learn more
          <svg class="w-4 h-4"><!-- Arrow --></svg>
        </a>
      </div>
      <div class="lg:order-1 bg-gray-100 rounded-2xl aspect-[4/3] overflow-hidden">
        <img src="/feature-2.png" alt="Feature illustration" class="w-full h-full object-cover" />
      </div>
    </div>
  </div>
</section>
```

---

### Features: Icon Grid (3x2 or 4x2)

Compact feature list with icons.

```html
<section class="py-16 lg:py-24 bg-gray-50">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="text-center mb-12">
      <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">
        Features that make a difference
      </h2>
    </div>

    <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-8 lg:gap-12">
      <!-- Feature item -->
      <div class="flex gap-4">
        <div class="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center flex-shrink-0">
          <svg class="w-6 h-6 text-primary-600"><!-- Icon --></svg>
        </div>
        <div>
          <h3 class="text-lg font-semibold text-gray-900">Feature Name</h3>
          <p class="text-gray-600 mt-1">
            Brief description that explains the value.
          </p>
        </div>
      </div>

      <!-- Repeat for 5 more features -->
    </div>
  </div>
</section>
```

---

### Comparison Table (Us vs. Them)

Side-by-side feature comparison.

```html
<section class="py-16 lg:py-24">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="text-center mb-12">
      <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">
        Why choose us?
      </h2>
    </div>

    <div class="overflow-x-auto">
      <table class="w-full">
        <thead>
          <tr>
            <th class="text-left py-4 pr-4"></th>
            <th class="text-center py-4 px-4">
              <div class="bg-primary-600 text-white rounded-t-lg py-3 px-4 font-semibold">
                Our Product
              </div>
            </th>
            <th class="text-center py-4 px-4">
              <div class="bg-gray-100 rounded-t-lg py-3 px-4 font-semibold text-gray-600">
                Others
              </div>
            </th>
          </tr>
        </thead>
        <tbody class="divide-y divide-gray-200">
          <tr>
            <td class="py-4 pr-4 text-gray-900">Feature one</td>
            <td class="py-4 px-4 text-center bg-primary-50">
              <svg class="w-6 h-6 text-primary-600 mx-auto"><!-- Check icon --></svg>
            </td>
            <td class="py-4 px-4 text-center bg-gray-50">
              <svg class="w-6 h-6 text-gray-400 mx-auto"><!-- X icon --></svg>
            </td>
          </tr>
          <tr>
            <td class="py-4 pr-4 text-gray-900">Feature two</td>
            <td class="py-4 px-4 text-center bg-primary-50">
              <svg class="w-6 h-6 text-primary-600 mx-auto"><!-- Check --></svg>
            </td>
            <td class="py-4 px-4 text-center bg-gray-50">
              <span class="text-gray-500">Limited</span>
            </td>
          </tr>
          <!-- More rows -->
        </tbody>
      </table>
    </div>
  </div>
</section>
```

---

## Pricing Sections

### Pricing: Three-Tier Cards

Standard pricing layout with recommended tier.

**Use when:** there are three clearly ranked plans and most buyers should land on the middle one.

```html
<section class="py-16 lg:py-24">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="text-center mb-12">
      <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">
        Simple, transparent pricing
      </h2>
      <p class="text-lg text-gray-600 mt-4">
        No hidden fees. Cancel anytime.
      </p>
    </div>

    <div class="grid lg:grid-cols-3 gap-8 max-w-5xl mx-auto">
      <!-- Tier 1: Starter -->
      <div class="bg-white border border-gray-200 rounded-2xl p-8">
        <h3 class="text-lg font-semibold text-gray-900">Starter</h3>
        <p class="text-gray-600 mt-2">For individuals and small projects.</p>

        <div class="mt-6">
          <span class="text-4xl font-bold text-gray-900">$9</span>
          <span class="text-gray-600">/month</span>
        </div>

        <ul class="mt-8 space-y-3">
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check --></svg>
            Feature one
          </li>
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check --></svg>
            Feature two
          </li>
          <li class="flex items-center gap-3 text-gray-500">
            <svg class="w-5 h-5 flex-shrink-0" aria-hidden="true"><!-- X --></svg>
            Feature three (not included)
          </li>
        </ul>

        <button class="w-full mt-8 py-3 border-2 border-gray-300 rounded-lg font-semibold
                       hover:border-gray-400 transition-colors">
          Get Started
        </button>
      </div>

      <!-- Tier 2: Pro (Recommended) -->
      <div class="bg-gray-900 text-white rounded-2xl p-8 relative lg:-mt-4 lg:mb-4">
        <span class="absolute top-0 left-1/2 -translate-x-1/2 -translate-y-1/2
                     px-4 py-1 bg-primary-600 text-white text-sm font-medium rounded-full">
          Most Popular
        </span>

        <h3 class="text-lg font-semibold">Pro</h3>
        <p class="text-gray-400 mt-2">For growing teams and businesses.</p>

        <div class="mt-6">
          <span class="text-4xl font-bold">$29</span>
          <span class="text-gray-400">/month</span>
        </div>

        <ul class="mt-8 space-y-3">
          <li class="flex items-center gap-3">
            <svg class="w-5 h-5 text-primary-400 flex-shrink-0"><!-- Check --></svg>
            Everything in Starter
          </li>
          <li class="flex items-center gap-3">
            <svg class="w-5 h-5 text-primary-400 flex-shrink-0"><!-- Check --></svg>
            Feature three
          </li>
          <li class="flex items-center gap-3">
            <svg class="w-5 h-5 text-primary-400 flex-shrink-0"><!-- Check --></svg>
            Feature four
          </li>
        </ul>

        <button class="w-full mt-8 py-3 bg-white text-gray-900 rounded-lg font-semibold
                       hover:bg-gray-100 transition-colors">
          Start Free Trial
        </button>
      </div>

      <!-- Tier 3: Enterprise -->
      <div class="bg-white border border-gray-200 rounded-2xl p-8">
        <h3 class="text-lg font-semibold text-gray-900">Enterprise</h3>
        <p class="text-gray-600 mt-2">For large organizations.</p>

        <div class="mt-6">
          <span class="text-4xl font-bold text-gray-900">Custom</span>
        </div>

        <ul class="mt-8 space-y-3">
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check --></svg>
            Everything in Pro
          </li>
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check --></svg>
            Dedicated support
          </li>
          <li class="flex items-center gap-3 text-gray-600">
            <svg class="w-5 h-5 text-primary-600 flex-shrink-0"><!-- Check --></svg>
            Custom integrations
          </li>
        </ul>

        <button class="w-full mt-8 py-3 border-2 border-gray-300 rounded-lg font-semibold
                       hover:border-gray-400 transition-colors">
          Contact Sales
        </button>
      </div>
    </div>
  </div>
</section>
```

## CTA Sections

### CTA: Full-Width Banner

Strong final push for conversion.

```html
<section class="py-16 lg:py-24 bg-gray-900">
  <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
    <h2 class="text-3xl lg:text-4xl font-bold text-white">
      Ready to get started?
    </h2>
    <p class="text-lg text-gray-400 mt-4 max-w-2xl mx-auto">
      Join thousands of teams already using our platform.
      Start your free trial today.
    </p>
    <div class="flex flex-col sm:flex-row justify-center gap-4 mt-8">
      <a href="#" class="px-8 py-4 bg-white text-gray-900 rounded-lg font-semibold
                        hover:bg-gray-100 transition-colors">
        Start Free Trial
      </a>
      <a href="#" class="px-8 py-4 border-2 border-white/30 text-white rounded-lg font-semibold
                        hover:border-white/50 transition-colors">
        Talk to Sales
      </a>
    </div>
  </div>
</section>
```

---

### CTA: Floating Sticky (Mobile)

Fixed button on mobile for constant conversion opportunity.

```html
<!-- Only visible on mobile -->
<div class="fixed bottom-0 left-0 right-0 p-4 bg-white border-t border-gray-200 lg:hidden z-50">
  <a href="#" class="block w-full py-3 bg-primary-600 text-white rounded-lg font-semibold
                    text-center hover:bg-primary-700 transition-colors">
    Start Free Trial
  </a>
</div>

<!-- Add padding to body to prevent content being hidden -->
<style>
  @media (max-width: 1023px) {
    body { padding-bottom: 80px; }
  }
</style>
```

---

## Footer Sections

### Footer: Multi-Column

Standard footer with navigation columns.

```html
<footer class="bg-gray-900 text-gray-400 py-16">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-5 gap-8">
      <!-- Brand column -->
      <div class="col-span-2 lg:col-span-1">
        <img src="/logo-white.svg" alt="Company" class="h-8" />
        <p class="mt-4 text-sm">
          Brief company description or tagline goes here.
        </p>
      </div>

      <!-- Link columns -->
      <div>
        <h3 class="text-white font-semibold mb-4">Product</h3>
        <ul class="space-y-3 text-sm">
          <li><a href="#" class="hover:text-white transition-colors">Features</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Pricing</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Integrations</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Changelog</a></li>
        </ul>
      </div>

      <div>
        <h3 class="text-white font-semibold mb-4">Company</h3>
        <ul class="space-y-3 text-sm">
          <li><a href="#" class="hover:text-white transition-colors">About</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Blog</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Careers</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Contact</a></li>
        </ul>
      </div>

      <div>
        <h3 class="text-white font-semibold mb-4">Resources</h3>
        <ul class="space-y-3 text-sm">
          <li><a href="#" class="hover:text-white transition-colors">Documentation</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Help Center</a></li>
          <li><a href="#" class="hover:text-white transition-colors">API Reference</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Status</a></li>
        </ul>
      </div>

      <div>
        <h3 class="text-white font-semibold mb-4">Legal</h3>
        <ul class="space-y-3 text-sm">
          <li><a href="#" class="hover:text-white transition-colors">Privacy</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Terms</a></li>
          <li><a href="#" class="hover:text-white transition-colors">Security</a></li>
        </ul>
      </div>
    </div>

    <!-- Bottom bar -->
    <div class="mt-12 pt-8 border-t border-gray-800 flex flex-col md:flex-row justify-between items-center gap-4">
      <p class="text-sm">© 2026 Company Name. All rights reserved.</p>
      <div class="flex gap-6">
        <a href="#" class="hover:text-white transition-colors">
          <svg class="w-5 h-5"><!-- Twitter icon --></svg>
        </a>
        <a href="#" class="hover:text-white transition-colors">
          <svg class="w-5 h-5"><!-- LinkedIn icon --></svg>
        </a>
        <a href="#" class="hover:text-white transition-colors">
          <svg class="w-5 h-5"><!-- GitHub icon --></svg>
        </a>
      </div>
    </div>
  </div>
</footer>
```

---

### Footer: Minimal

Simple footer for cleaner pages.

```html
<footer class="py-8 border-t border-gray-200">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="flex flex-col md:flex-row justify-between items-center gap-4">
      <div class="flex items-center gap-6">
        <img src="/logo.svg" alt="Company" class="h-6" />
        <span class="text-sm text-gray-500">© 2026 Company Name</span>
      </div>
      <nav class="flex gap-6 text-sm text-gray-600">
        <a href="#" class="hover:text-gray-900 transition-colors">Privacy</a>
        <a href="#" class="hover:text-gray-900 transition-colors">Terms</a>
        <a href="#" class="hover:text-gray-900 transition-colors">Contact</a>
      </nav>
    </div>
  </div>
</footer>
```

---

## FAQ Section

### FAQ: Accordion

Collapsible questions.

```html
<section class="py-16 lg:py-24">
  <div class="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="text-center mb-12">
      <h2 class="text-3xl lg:text-4xl font-bold text-gray-900">
        Frequently asked questions
      </h2>
    </div>

    <div class="divide-y divide-gray-200">
      <!-- FAQ item (use details/summary for native accordion) -->
      <details class="group py-4">
        <summary class="flex justify-between items-center cursor-pointer list-none">
          <h3 class="font-semibold text-gray-900">
            What happens after my trial ends?
          </h3>
          <svg class="w-5 h-5 text-gray-500 group-open:rotate-180 transition-transform">
            <!-- Chevron down icon -->
          </svg>
        </summary>
        <p class="mt-4 text-gray-600 leading-relaxed">
          After your 14-day trial ends, you'll be prompted to choose a plan.
          If you don't select a plan, your account will be downgraded to our
          free tier with limited features. You won't lose any data.
        </p>
      </details>

      <details class="group py-4">
        <summary class="flex justify-between items-center cursor-pointer list-none">
          <h3 class="font-semibold text-gray-900">
            Can I change plans later?
          </h3>
          <svg class="w-5 h-5 text-gray-500 group-open:rotate-180 transition-transform">
            <!-- Chevron down -->
          </svg>
        </summary>
        <p class="mt-4 text-gray-600 leading-relaxed">
          Yes, you can upgrade or downgrade your plan at any time.
          Changes take effect immediately and we'll prorate your billing.
        </p>
      </details>

      <!-- More FAQ items -->
    </div>
  </div>
</section>
```

---

## Newsletter Section

### Newsletter: Inline with Image

Full-width newsletter signup.

```html
<section class="py-16 lg:py-24 bg-primary-600">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
    <div class="grid lg:grid-cols-2 gap-12 items-center">
      <div>
        <h2 class="text-3xl lg:text-4xl font-bold text-white">
          Stay in the loop
        </h2>
        <p class="text-primary-100 mt-4 text-lg">
          Get product updates, company news, and insights delivered
          to your inbox every week. No spam, unsubscribe anytime.
        </p>

        <form class="mt-8 flex flex-col sm:flex-row gap-3">
          <input type="email" placeholder="Enter your email"
                 class="flex-1 px-4 py-3 rounded-lg border-0
                        focus:ring-2 focus:ring-white text-gray-900" />
          <button type="submit"
                  class="px-6 py-3 bg-gray-900 text-white rounded-lg font-semibold
                         hover:bg-gray-800 transition-colors">
            Subscribe
          </button>
        </form>

        <p class="text-primary-200 text-sm mt-4">
          By subscribing, you agree to our Privacy Policy.
        </p>
      </div>

      <div class="hidden lg:block">
        <img src="/newsletter-illustration.svg" alt="" class="w-full max-w-md mx-auto" />
      </div>
    </div>
  </div>
</section>
```

---

## Related Documents

- [Design Archetypes](design_archetypes.md) - Project-type templates
- [Page Templates](page-templates.md) - Complete page layouts
- [Micro-Interactions](micro-interactions.md) - Animation patterns
- [Component Library](component-library.md) - Smaller components
