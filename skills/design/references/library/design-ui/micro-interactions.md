---
description: Micro-interaction patterns (hover, scroll reveal, loading, feedback, modal, accordion) in Tailwind and CSS, each with a reduced-motion alternative.
---
# Micro-Interactions

A library of starting structures and worked examples. Nothing here is a rule. Restyle everything to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject.

Modern animation and interaction patterns that bring designs to life. All patterns include reduced motion alternatives for accessibility.

---

## Principles

### Performance Rules
- Only animate `transform` and `opacity` (GPU-accelerated)
- Avoid animating `width`, `height`, `top`, `left`, `margin`, `padding`
- Keep durations short: 150-300ms for micro-interactions
- Use `ease-out` for entrances, `ease-in` for exits

### Accessibility Rules
- Always provide `motion-reduce` alternatives
- Test with `prefers-reduced-motion: reduce`
- Animation should enhance, never be required for understanding

### When to Animate
- **DO:** State changes, feedback, navigation transitions, loading indicators
- **DON'T:** Decorative animations, continuous loops, distracting effects

---

## Hover States

### Card Lift + Shadow

```html
<div class="bg-white rounded-xl p-6 border border-gray-200
            transition-[box-shadow,transform] duration-200 ease-out
            hover:shadow-lg hover:-translate-y-1
            motion-reduce:hover:translate-y-0 motion-reduce:hover:shadow-md">
  Card content
</div>
```

### Image Zoom (Within Container)

```html
<div class="group overflow-hidden rounded-xl">
  <img src="/image.jpg" alt=""
       class="w-full h-full object-cover transition-transform duration-300 ease-out
              group-hover:scale-105
              motion-reduce:group-hover:scale-100" />
</div>
```

### Button Color Shift + Icon Animate

```html
<button class="group flex items-center gap-2 px-6 py-3 bg-gray-900 text-white rounded-lg
               transition-colors duration-200 hover:bg-gray-800">
  Get Started
  <svg class="w-4 h-4 transition-transform duration-200 ease-out
              group-hover:translate-x-1 motion-reduce:group-hover:translate-x-0">
    <!-- Arrow right icon -->
  </svg>
</button>
```

### Link Underline Draw

```html
<a href="#" class="group relative inline-block text-gray-900 hover:text-blue-700 transition-colors">
  Link text
  <span aria-hidden="true"
        class="absolute bottom-0 left-0 w-full h-0.5 bg-blue-600 origin-left scale-x-0
               transition-transform duration-200 ease-out
               group-hover:scale-x-100 group-focus-visible:scale-x-100
               motion-reduce:transition-none"></span>
</a>

<!-- Alternative using pseudo-elements in CSS -->
<style>
  .link-underline::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 100%;
    height: 2px;
    background-color: currentColor;
    transform: scaleX(0);
    transform-origin: left;
    transition: transform 200ms ease-out;
  }
  .link-underline:hover::after,
  .link-underline:focus-visible::after {
    transform: scaleX(1);
  }
  @media (prefers-reduced-motion: reduce) {
    .link-underline::after {
      transition: none;
    }
  }
</style>
```

### Border Glow Effect

```html
<div class="relative rounded-xl bg-white p-6 border border-gray-200
            transition-shadow duration-300
            hover:shadow-[0_0_20px_rgba(59,130,246,0.3)]
            motion-reduce:hover:shadow-md">
  Content with glow
</div>
```

### Icon Rotate on Hover

```html
<button class="group p-2 rounded-lg hover:bg-gray-100 transition-colors">
  <svg class="w-5 h-5 transition-transform duration-200 ease-out
              group-hover:rotate-90 motion-reduce:group-hover:rotate-0">
    <!-- Settings gear icon -->
  </svg>
</button>
```

---

## Scroll Animations

### Fade Up on Scroll (Intersection Observer + CSS)

```html
<!-- Using Intersection Observer with CSS classes -->
<div data-animate
     class="opacity-0 translate-y-8 transition-[opacity,transform] duration-500 ease-out
            [&.visible]:opacity-100 [&.visible]:translate-y-0
            motion-reduce:opacity-100 motion-reduce:translate-y-0 motion-reduce:transition-none">
  Content that fades in
</div>

<script>
  // Minimal JS for intersection observer
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
      }
    });
  }, { threshold: 0.1 });

  document.querySelectorAll('[data-animate]').forEach(el => observer.observe(el));
</script>
```

### Staggered Fade (Child Elements)

```html
<div class="grid grid-cols-3 gap-6">
  <!-- Each child delays slightly more -->
  <div class="opacity-0 translate-y-4 animate-[fadeUp_0.5s_ease-out_0ms_forwards]
              motion-reduce:opacity-100 motion-reduce:translate-y-0 motion-reduce:animate-none">
    Card 1
  </div>
  <div class="opacity-0 translate-y-4 animate-[fadeUp_0.5s_ease-out_100ms_forwards]
              motion-reduce:opacity-100 motion-reduce:translate-y-0 motion-reduce:animate-none">
    Card 2
  </div>
  <div class="opacity-0 translate-y-4 animate-[fadeUp_0.5s_ease-out_200ms_forwards]
              motion-reduce:opacity-100 motion-reduce:translate-y-0 motion-reduce:animate-none">
    Card 3
  </div>
</div>

<style>
  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
  }
</style>
```

### Sticky Section Header

```html
<header class="sticky top-0 z-40 bg-white/95 backdrop-blur-sm
               border-b border-gray-100 transition-shadow duration-200
               [&.scrolled]:shadow-md">
  <div class="max-w-7xl mx-auto px-4 py-4">
    Header content
  </div>
</header>

<script>
  const header = document.querySelector('header');
  window.addEventListener('scroll', () => {
    header.classList.toggle('scrolled', window.scrollY > 10);
  });
</script>
```

### Scroll Progress Indicator

```html
<div class="fixed top-0 left-0 w-full h-1 bg-gray-200 z-50">
  <div id="progress" class="h-full bg-blue-600 origin-left transition-transform duration-100"
       style="transform: scaleX(0)"></div>
</div>

<script>
  const progress = document.getElementById('progress');
  // A progress bar is feedback, so it stays under reduced motion; only its easing is dropped
  window.addEventListener('scroll', () => {
    const scrollPercent = window.scrollY / (document.body.scrollHeight - window.innerHeight);
    progress.style.transform = `scaleX(${scrollPercent})`;
  });
</script>
```

### Parallax Background (Subtle)

```html
<section class="relative overflow-hidden">
  <div class="absolute inset-0 bg-gradient-to-b from-blue-50 to-white
              motion-safe:transform-gpu"
       style="transform: translateY(calc(var(--scroll-y, 0) * -0.2));">
  </div>
  <div class="relative z-10">
    Content
  </div>
</section>

<script>
  // Parallax is decoration: skip it entirely when the visitor asks for reduced motion
  if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.addEventListener('scroll', () => {
      document.documentElement.style.setProperty('--scroll-y', window.scrollY + 'px');
    }, { passive: true });
  }
</script>
```

---

## Loading States

### Spinner

```html
<svg class="animate-spin h-5 w-5 text-blue-600 motion-reduce:animate-none"
     viewBox="0 0 24 24" fill="none">
  <circle class="opacity-25" cx="12" cy="12" r="10"
          stroke="currentColor" stroke-width="4"></circle>
  <path class="opacity-75" fill="currentColor"
        d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
</svg>
```

### Skeleton Loader (Card)

```html
<div class="animate-pulse motion-reduce:animate-none">
  <div class="bg-gray-200 rounded-xl aspect-video mb-4"></div>
  <div class="space-y-3">
    <div class="h-4 bg-gray-200 rounded w-1/4"></div>
    <div class="h-6 bg-gray-200 rounded w-3/4"></div>
    <div class="h-4 bg-gray-200 rounded"></div>
    <div class="h-4 bg-gray-200 rounded w-5/6"></div>
  </div>
</div>
```

### Skeleton Loader (List Item)

```html
<div class="animate-pulse flex items-center gap-4 motion-reduce:animate-none">
  <div class="w-12 h-12 bg-gray-200 rounded-full"></div>
  <div class="flex-1 space-y-2">
    <div class="h-4 bg-gray-200 rounded w-1/3"></div>
    <div class="h-3 bg-gray-200 rounded w-1/2"></div>
  </div>
</div>
```

### Shimmer Effect

```html
<div class="relative overflow-hidden bg-gray-200 rounded-lg">
  <div class="absolute inset-0 -translate-x-full animate-[shimmer_2s_infinite]
              bg-gradient-to-r from-transparent via-white/40 to-transparent
              motion-reduce:animate-none"></div>
</div>

<style>
  @keyframes shimmer {
    100% { transform: translateX(100%); }
  }
</style>
```

### Progress Bar (Determinate)

```html
<div class="w-full bg-gray-200 rounded-full h-2 overflow-hidden"
     role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="65"
     aria-label="Upload progress">
  <!-- Scale instead of width so the change animates on transform only;
       the rounded outer track clips the ends -->
  <div class="bg-blue-600 h-full w-full origin-left transition-transform duration-300 ease-out
              motion-reduce:transition-none"
       style="transform: scaleX(0.65)"></div>
</div>
```

### Progress Bar (Indeterminate)

```html
<div class="w-full bg-gray-200 rounded-full h-2 overflow-hidden">
  <div class="h-full bg-blue-600 rounded-full
              animate-[indeterminate_1.5s_ease-in-out_infinite]
              motion-reduce:animate-none"
       style="width: 40%"></div>
</div>

<style>
  @keyframes indeterminate {
    0% { transform: translateX(-100%); }
    100% { transform: translateX(250%); }
  }
</style>
```

### Dots Loading

```html
<div class="flex gap-1">
  <div class="w-2 h-2 bg-blue-600 rounded-full animate-bounce
              [animation-delay:-0.3s] motion-reduce:animate-none"></div>
  <div class="w-2 h-2 bg-blue-600 rounded-full animate-bounce
              [animation-delay:-0.15s] motion-reduce:animate-none"></div>
  <div class="w-2 h-2 bg-blue-600 rounded-full animate-bounce
              motion-reduce:animate-none"></div>
</div>
```

---

## Feedback Patterns

### Toast Notification (Slide In)

```html
<div role="status"
     class="fixed bottom-4 right-4 flex items-center gap-3 px-4 py-3
            bg-gray-900 text-white rounded-lg shadow-lg
            animate-[slideInRight_0.3s_ease-out]
            motion-reduce:animate-none">
  <svg class="w-5 h-5 text-green-400" aria-hidden="true"><!-- Check icon --></svg>
  <span>Changes saved</span>
  <button type="button" aria-label="Dismiss notification"
          class="p-2 text-gray-300 hover:text-white">×</button>
</div>

<style>
  @keyframes slideInRight {
    from { transform: translateX(100%); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
  }
</style>
```

### Form Validation (Shake)

```html
<input type="text"
       class="border-red-500 animate-[shake_0.3s_ease-out]
              motion-reduce:animate-none" />

<style>
  @keyframes shake {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-8px); }
    75% { transform: translateX(8px); }
  }
</style>
```

### Button Loading State

```html
<!-- Default -->
<button class="px-6 py-3 bg-blue-600 text-white rounded-lg font-medium
               hover:bg-blue-700 transition-colors">
  Save Changes
</button>

<!-- Loading -->
<button disabled
        class="px-6 py-3 bg-blue-600/75 text-white rounded-lg font-medium
               cursor-wait flex items-center justify-center gap-2">
  <svg class="animate-spin h-5 w-5 motion-reduce:animate-none" viewBox="0 0 24 24">
    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" fill="none"/>
    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"/>
  </svg>
  Saving...
</button>
```

### Success Checkmark (Animated)

```html
<div class="flex items-center justify-center w-16 h-16 bg-green-100 rounded-full">
  <svg class="w-8 h-8 text-green-600" viewBox="0 0 24 24" fill="none" stroke="currentColor">
    <path class="animate-[checkDraw_0.3s_ease-out_forwards] motion-reduce:animate-none
                 motion-reduce:[stroke-dashoffset:0]"
          stroke-linecap="round" stroke-linejoin="round" stroke-width="3"
          stroke-dasharray="20" stroke-dashoffset="20"
          d="M5 13l4 4L19 7"/>
  </svg>
</div>

<style>
  @keyframes checkDraw {
    to { stroke-dashoffset: 0; }
  }
</style>
```

---

## Modal & Overlay Animations

### Modal Entrance (Scale + Fade)

```html
<!-- Backdrop -->
<div class="fixed inset-0 bg-black/50
            animate-[fadeIn_0.2s_ease-out] motion-reduce:animate-none"></div>

<!-- Modal -->
<div class="fixed inset-0 flex items-center justify-center p-4">
  <div class="bg-white rounded-2xl p-8 max-w-md w-full shadow-xl
              animate-[modalIn_0.2s_ease-out] motion-reduce:animate-none">
    Modal content
  </div>
</div>

<style>
  @keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
  }
  @keyframes modalIn {
    from { opacity: 0; transform: scale(0.95); }
    to { opacity: 1; transform: scale(1); }
  }
</style>
```

### Slide-Over Panel

```html
<div class="fixed inset-y-0 right-0 w-full max-w-md bg-white shadow-xl
            animate-[slideInRight_0.3s_ease-out] motion-reduce:animate-none">
  Panel content
</div>
```

### Dropdown Menu

```html
<div class="absolute top-full left-0 mt-2 w-56 bg-white rounded-lg shadow-lg border
            origin-top-left
            animate-[dropdownIn_0.15s_ease-out] motion-reduce:animate-none">
  <div class="py-1">
    <a href="#" class="block px-4 py-2 hover:bg-gray-100">Option 1</a>
    <a href="#" class="block px-4 py-2 hover:bg-gray-100">Option 2</a>
  </div>
</div>

<style>
  @keyframes dropdownIn {
    from { opacity: 0; transform: scale(0.95); }
    to { opacity: 1; transform: scale(1); }
  }
</style>
```

### Tooltip

```html
<div class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2
            px-3 py-1.5 bg-gray-900 text-white text-sm rounded
            animate-[tooltipIn_0.15s_ease-out] motion-reduce:animate-none">
  Tooltip text
  <div class="absolute top-full left-1/2 -translate-x-1/2 border-4 border-transparent border-t-gray-900"></div>
</div>

<style>
  @keyframes tooltipIn {
    from { opacity: 0; transform: translateX(-50%) translateY(4px); }
    to { opacity: 1; transform: translateX(-50%) translateY(0); }
  }
</style>
```

---

## Accordion/Collapse

### Accordion with Arrow Rotation

```html
<details class="group border border-gray-200 rounded-lg">
  <summary class="flex items-center justify-between p-4 cursor-pointer list-none">
    <span class="font-medium">Accordion title</span>
    <svg class="w-5 h-5 text-gray-500 transition-transform duration-200
                group-open:rotate-180 motion-reduce:transition-none"
         fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/>
    </svg>
  </summary>
  <div class="px-4 pb-4 text-gray-600">
    Accordion content goes here.
  </div>
</details>
```

### Smooth Height Transition (CSS Grid Trick)

```html
<div class="grid transition-[grid-template-rows] duration-200 ease-out
            grid-rows-[0fr] [&.open]:grid-rows-[1fr]
            motion-reduce:transition-none">
  <div class="overflow-hidden">
    <div class="p-4">
      Content that expands smoothly
    </div>
  </div>
</div>
```

---

## Tailwind Animation Utilities Reference

### Built-in Animations
```css
animate-spin     /* 1s linear infinite */
animate-ping     /* 1s cubic-bezier(0, 0, 0.2, 1) infinite */
animate-pulse    /* 2s cubic-bezier(0.4, 0, 0.6, 1) infinite */
animate-bounce   /* 1s infinite */
```

### Transition Utilities
```css
transition-none
transition-all        /* avoid in production: name the properties */
transition-colors
transition-opacity
transition-shadow
transition-transform
```

### Duration
```css
duration-75   /* 75ms */
duration-100  /* 100ms */
duration-150  /* 150ms */
duration-200  /* 200ms */
duration-300  /* 300ms */
duration-500  /* 500ms */
duration-700  /* 700ms */
duration-1000 /* 1000ms */
```

### Timing Functions
```css
ease-linear
ease-in
ease-out
ease-in-out
```

### Motion Preferences
```css
motion-safe:animate-spin    /* Only animate if motion OK */
motion-reduce:animate-none  /* Remove animation if reduced motion */
```

---

## Custom Keyframes for Tailwind Config

Add to `tailwind.config.js`:

```javascript
module.exports = {
  theme: {
    extend: {
      keyframes: {
        fadeUp: {
          '0%': { opacity: '0', transform: 'translateY(16px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideInRight: {
          '0%': { transform: 'translateX(100%)', opacity: '0' },
          '100%': { transform: 'translateX(0)', opacity: '1' },
        },
        slideInUp: {
          '0%': { transform: 'translateY(100%)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        scaleIn: {
          '0%': { transform: 'scale(0.95)', opacity: '0' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
        shake: {
          '0%, 100%': { transform: 'translateX(0)' },
          '25%': { transform: 'translateX(-8px)' },
          '75%': { transform: 'translateX(8px)' },
        },
        shimmer: {
          '100%': { transform: 'translateX(100%)' },
        },
      },
      animation: {
        'fade-up': 'fadeUp 0.5s ease-out forwards',
        'fade-in': 'fadeIn 0.2s ease-out forwards',
        'slide-in-right': 'slideInRight 0.3s ease-out forwards',
        'slide-in-up': 'slideInUp 0.3s ease-out forwards',
        'scale-in': 'scaleIn 0.2s ease-out forwards',
        'shake': 'shake 0.3s ease-out',
        'shimmer': 'shimmer 2s infinite',
      },
    },
  },
};
```

---

## Related Documents

- [Animation Patterns](animation-patterns.md) - Additional CSS animation techniques
- [Component Library](component-library.md) - Components with state variations
- [Accessibility Guide](accessibility-guide.md) - Reduced motion requirements
