---
description: Three starter token systems (generic, placeholder brand, metaphor-named semantic) showing how to build semantic, scalable design tokens.
---
# Design System Starters

A library of starting structures and worked examples. Nothing here is a rule. Restyle everything to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject. When a project already has a token config, extend it rather than replacing it with one of these.

Design system starters showing how to create semantic, scalable token systems, from a neutral default to a fully metaphor-named system. All names and hex values below are invented examples.

---

## Starter Selection Guide

| Starter | Best For | Complexity |
|---------|----------|------------|
| [Generic Modern](#starter-1-generic-modern) | Neutral starting point, any brand | Low |
| [Brand Template](#starter-2-brand-template) | Variable placeholders for easy customization | Medium |
| [Semantic System](#starter-3-semantic-system) | Production-ready, metaphor-driven (invented garden example) | High |

---

## Starter 1: Generic Modern

**Use when:**
- Starting from scratch with no brand
- Need quick prototype
- Want minimal opinionated choices

### Color System

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        // Primary brand color
        primary: {
          50: '#eff6ff',
          100: '#dbeafe',
          200: '#bfdbfe',
          300: '#93c5fd',
          400: '#60a5fa',
          500: '#3b82f6',  // Main
          600: '#2563eb',  // Hover
          700: '#1d4ed8',
          800: '#1e40af',
          900: '#1e3a8a',
        },
        // Neutral grays
        neutral: {
          50: '#f9fafb',
          100: '#f3f4f6',
          200: '#e5e7eb',
          300: '#d1d5db',
          400: '#9ca3af',
          500: '#6b7280',
          600: '#4b5563',
          700: '#374151',
          800: '#1f2937',
          900: '#111827',
        },
      },
    },
  },
};
```

### Typography

```javascript
fontFamily: {
  sans: ['Inter', 'system-ui', 'sans-serif'],
  serif: ['Georgia', 'serif'],
  mono: ['Menlo', 'monospace'],
},
fontSize: {
  'xs': ['0.75rem', { lineHeight: '1rem' }],
  'sm': ['0.875rem', { lineHeight: '1.25rem' }],
  'base': ['1rem', { lineHeight: '1.5rem' }],
  'lg': ['1.125rem', { lineHeight: '1.75rem' }],
  'xl': ['1.25rem', { lineHeight: '1.75rem' }],
  '2xl': ['1.5rem', { lineHeight: '2rem' }],
  '3xl': ['1.875rem', { lineHeight: '2.25rem' }],
  '4xl': ['2.25rem', { lineHeight: '2.5rem' }],
  '5xl': ['3rem', { lineHeight: '1' }],
  '6xl': ['3.75rem', { lineHeight: '1' }],
},
```

### Spacing (4px step, one common choice)

```javascript
spacing: {
  px: '1px',
  0: '0',
  0.5: '0.125rem',  // 2px
  1: '0.25rem',     // 4px
  2: '0.5rem',      // 8px
  3: '0.75rem',     // 12px
  4: '1rem',        // 16px
  5: '1.25rem',     // 20px
  6: '1.5rem',      // 24px
  8: '2rem',        // 32px
  10: '2.5rem',     // 40px
  12: '3rem',       // 48px
  16: '4rem',       // 64px
  20: '5rem',       // 80px
  24: '6rem',       // 96px
},
```

### Shadows

```javascript
boxShadow: {
  sm: '0 1px 2px 0 rgba(0, 0, 0, 0.05)',
  DEFAULT: '0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1)',
  md: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -2px rgba(0, 0, 0, 0.1)',
  lg: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1)',
  xl: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1)',
},
```

---

## Starter 2: Brand Template

**Use when:**
- Have brand colors but need system structure
- Want placeholders for easy replacement
- Building design system from brand guidelines

### Color System (Template)

```javascript
// Replace {{PRIMARY}}, {{SECONDARY}}, {{ACCENT}} with brand hex values
colors: {
  brand: {
    primary: {
      50: '{{PRIMARY_50}}',   // Lightest tint
      100: '{{PRIMARY_100}}',
      500: '{{PRIMARY_500}}', // Main brand color
      600: '{{PRIMARY_600}}', // Hover state
      900: '{{PRIMARY_900}}', // Darkest shade
    },
    secondary: {
      500: '{{SECONDARY_500}}',
      600: '{{SECONDARY_600}}',
    },
    accent: {
      500: '{{ACCENT_500}}',
      600: '{{ACCENT_600}}',
    },
  },
  // Semantic colors (map to brand)
  primary: 'var(--color-brand-primary-500)',
  'primary-hover': 'var(--color-brand-primary-600)',
},
```

### Semantic Naming Pattern

```javascript
// Map semantic names to brand colors
colors: {
  // Actions
  action: {
    primary: '{{PRIMARY}}',      // Primary CTAs
    secondary: '{{SECONDARY}}',  // Secondary actions
    danger: '#ef4444',           // Destructive actions
  },
  // Surfaces
  surface: {
    base: '#ffffff',
    elevated: '#f9fafb',
    overlay: 'rgba(0, 0, 0, 0.5)',
  },
  // Borders
  border: {
    default: '#e5e7eb',
    hover: '#d1d5db',
    focus: '{{PRIMARY}}',
  },
  // Text
  text: {
    primary: '#111827',
    secondary: '#6b7280',
    tertiary: '#9ca3af',
    inverse: '#ffffff',
  },
},
```

### Typography Template

```javascript
// Replace {{HEADLINE_FONT}}, {{BODY_FONT}} with brand fonts
fontFamily: {
  headline: ['{{HEADLINE_FONT}}', 'system-ui', 'sans-serif'],
  body: ['{{BODY_FONT}}', 'system-ui', 'sans-serif'],
  mono: ['{{MONO_FONT}}', 'Menlo', 'monospace'],
},
```

### Usage Example

```html
<!-- Before customization -->
<button class="bg-[{{PRIMARY}}] text-white">Button</button>

<!-- After replacing {{PRIMARY}} with #2563eb (5.2:1 with white text) -->
<button class="bg-[#2563eb] text-white">Button</button>

<!-- Or using semantic name -->
<button class="bg-action-primary text-white">Button</button>
```

---

## Starter 3: Semantic System

**Use when:**
- Building production design system
- Want metaphor-driven naming
- Need comprehensive, scalable structure

**Worked example with an invented garden metaphor. Swap in a metaphor that belongs to the subject, or plain purpose names if no metaphor fits.**

### Principle 1: Metaphor-Driven Color Names

Instead of generic `primary`, `secondary`, use names tied to brand metaphor.

**Example metaphor: Garden**
```javascript
colors: {
  // Brand colors with metaphor
  bloom: '#B4436C',       // Flower/highlight (primary)
  stem: '#3F6E58',        // Growth/structure (secondary)
  mist: '#EEF1EC',        // Air/space (background)
  soil: '#9A7452',        // Ground/warmth (tertiary)
  night: '#1F2430',       // Depth/contrast (dark)

  // Secondary palette (lighter variations)
  'bloom-light': '#D47A9A',
  'stem-light': '#7FA592',
  'mist-light': '#F7F8F5',

  // Darker variations (hover states under white text; both pass 4.5:1 with #FFFFFF)
  'bloom-dark': '#963459',  // 7.2:1 with white
  'stem-dark': '#2F5543',   // 8.4:1 with white
},
```

**Why this works:**
- Memorable: "bloom button" vs "primary button"
- Brand-aligned: Reinforces brand story
- Scalable: Easy to add metaphor-related colors

### Principle 2: Phase-Based Animation Timing

Animation durations tied to brand narrative phases.

**Example: A plant's growth**
```javascript
transitionDuration: {
  'sprout': '150ms',     // Quick start, initial interaction (button and hover feedback)
  'settle': '500ms',    // Completion, final state
  'grow': '700ms',      // Progressive change, meaningful transition
  'cycle': '1000ms',    // Return to default, loop
  'mature': '1500ms',     // Patient transformation, major changes
},
```

**Usage:**
```html
<!-- Quick feedback -->
<button class="transition-transform duration-sprout hover:scale-105 motion-reduce:transform-none">Quick</button>

<!-- Meaningful transition -->
<div class="transition-transform duration-grow">Content</div>

<!-- Patient animation -->
<div class="transition-opacity duration-mature">Loading...</div>
```

### Principle 3: Semantic Shadow System

Shadows named by purpose, not size.

```javascript
boxShadow: {
  // Purpose-based names
  'card': '0 4px 24px rgba(0, 0, 0, 0.08)',           // Standard cards
  'card-hover': '0 8px 32px rgba(0, 0, 0, 0.12)',     // Card on hover
  'elevated': '0 12px 40px rgba(0, 0, 0, 0.15)',      // Modals, popovers
  'feature': '0 20px 60px rgba(0, 0, 0, 0.15)',       // Hero images
  'button': '0 2px 8px rgba(0, 0, 0, 0.1)',           // Buttons

  // Brand-colored shadows (using primary color)
  'brand-sm': '0 8px 24px rgba(180, 67, 108, 0.3)',
  'brand': '0 12px 32px rgba(180, 67, 108, 0.4)',
  'brand-lg': '0 16px 48px rgba(180, 67, 108, 0.5)',
},
```

**Why this works:**
- Intent-clear: "card shadow" is obvious
- Consistent: All cards use same shadow
- Brand-integrated: Colored shadows for emphasis

### Principle 4: Z-Index Stack

Named layers instead of arbitrary numbers.

```javascript
zIndex: {
  'behind': -1,
  'base': 0,
  'content': 10,
  'card': 20,
  'overlay': 30,
  'sticky': 40,
  'nav': 50,
  'modal': 60,
  'tooltip': 70,
  'notification': 80,
},
```

**Usage:**
```html
<div class="z-card">Card content</div>
<div class="z-overlay">Modal backdrop</div>
<div class="z-modal">Modal content</div>
```

### Principle 5: Component Utilities

Pre-defined component patterns as utilities.

```javascript
// In global CSS
@layer utilities {
  .btn-base {
    @apply inline-flex items-center justify-center rounded-lg font-semibold;
    @apply transition-[background-color,box-shadow,transform];
  }

  .btn-primary {
    @apply btn-base bg-bloom text-white shadow-button;
    @apply hover:bg-bloom-dark hover:shadow-brand-sm hover:-translate-y-0.5;
    @apply duration-sprout;
  }

  .btn-secondary {
    @apply btn-base bg-stem text-white shadow-button;
    @apply hover:bg-stem-dark hover:shadow-md hover:-translate-y-0.5;
    @apply duration-sprout;
  }

  .card {
    @apply bg-white rounded-2xl p-6 border border-mist shadow-card;
    @apply hover:shadow-card-hover transition-shadow duration-grow;
  }
}
```

**Usage:**
```html
<button class="btn-primary">Primary Action</button>
<button class="btn-secondary">Secondary Action</button>
<div class="card">Card content</div>
```

### Complete Semantic System Example

```javascript
// tailwind.config.ts (invented garden example)
module.exports = {
  theme: {
    extend: {
      colors: {
        // Metaphor-driven brand colors
        bloom: '#B4436C',
        stem: '#3F6E58',
        mist: '#EEF1EC',
        soil: '#9A7452',
        night: '#1F2430',

        // Secondary palette
        'bloom-light': '#D47A9A',
        'stem-light': '#7FA592',
        'mist-light': '#F7F8F5',

        // Darker variations (hover states under white text)
        'bloom-dark': '#963459',
        'stem-dark': '#2F5543',
      },

      // Phase-based timing
      transitionDuration: {
        'sprout': '150ms',
        'settle': '500ms',
        'grow': '700ms',
        'cycle': '1000ms',
        'mature': '1500ms',
      },

      // Semantic shadows
      boxShadow: {
        'card': '0 4px 24px rgba(0, 0, 0, 0.08)',
        'card-hover': '0 8px 32px rgba(0, 0, 0, 0.12)',
        'elevated': '0 12px 40px rgba(0, 0, 0, 0.15)',
        'feature': '0 20px 60px rgba(0, 0, 0, 0.15)',
        'brand-sm': '0 8px 24px rgba(180, 67, 108, 0.3)',
        'brand': '0 12px 32px rgba(180, 67, 108, 0.4)',
      },

      // Z-index stack
      zIndex: {
        'behind': -1,
        'base': 0,
        'content': 10,
        'card': 20,
        'overlay': 30,
        'sticky': 40,
        'nav': 50,
        'modal': 60,
        'tooltip': 70,
      },

      // Typography (if using custom fonts)
      fontFamily: {
        headline: ['Space Grotesk', 'system-ui', 'sans-serif'],
        body: ['Literata', 'Georgia', 'serif'],
      },

      // Custom sizes (from brand scale)
      fontSize: {
        'hero': ['4.5rem', { lineHeight: '1.1' }],    // 72px
        'display': ['3.5rem', { lineHeight: '1.2' }], // 56px
        'h1': ['2.5rem', { lineHeight: '1.3' }],      // 40px
        'h2': ['1.875rem', { lineHeight: '1.3' }],    // 30px
        'h3': ['1.5rem', { lineHeight: '1.4' }],      // 24px
        'h4': ['1.25rem', { lineHeight: '1.4' }],     // 20px
        'body': ['1rem', { lineHeight: '1.6' }],      // 16px
        'small': ['0.875rem', { lineHeight: '1.5' }], // 14px
      },
    },
  },
};
```

---

## Design System Principles Summary

### 1. Semantic Naming
- Use names that describe **purpose** or **metaphor**, not appearance
- Examples: `bloom`, `stem`, `mist` (metaphor); `action-primary`, `surface-elevated` (purpose)
- Prefer role or metaphor names when building a new system; keep existing project names such as
  `blue-500` or `accent` when a project already uses them. Names like `color-1` say nothing
  about the role, so they are worth replacing only when the project is renaming anyway.

### 2. Metaphor Alignment
- Choose metaphor that resonates with brand
- Apply consistently across all naming
- Examples: Garden (bloom, stem, soil), Ocean (wave, depth, tide), Time (dawn, noon, dusk)

### 3. Semantic Duration
- Name animation speeds by feeling/purpose
- Examples: `sprout` (quick), `grow` (progressive), `mature` (patient)
- Prefer purpose names when building a new system; keep existing project names such as `fast`,
  `medium` and `slow` when a project already uses them.

### 4. Purpose-Based Shadows
- Name shadows by where they're used
- Examples: `card`, `elevated`, `feature`, `button`
- Prefer purpose names when building a new system; keep existing project scale names such as
  `sm`, `md`, `lg` and `xl` when a project already uses them.

### 5. Structured Z-Index
- Use named layers, not magic numbers
- Creates predictable stacking order
- Easy to insert new layers

### 6. Component Utilities
- Create reusable patterns as utilities
- Combines multiple Tailwind classes
- Ensures consistency

---

## Migration Path

If converting an existing system to semantic:

### Step 1: Audit Current Usage
```bash
# Find all color uses
grep -r "bg-blue-" src/
grep -r "text-gray-" src/

# Find all shadow uses
grep -r "shadow-" src/
```

### Step 2: Map to Semantic Names
```
bg-blue-600 → bg-bloom
text-gray-900 → text-night
shadow-md → shadow-card
duration-150 → duration-sprout
```

### Step 3: Update Config
Add semantic names to tailwind.config.js

### Step 4: Replace Incrementally
Use find-and-replace or codemod to migrate files one at a time.

---

## Related Documents

- [Design Archetypes](design_archetypes.md) - Project-type templates
- [Component Library](component-library.md) - Components using these systems
- [Output Formats](output_formats.md) - Design tokens JSON format
