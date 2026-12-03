---
description: Deliverable formats for UI design work (raw HTML, React component, design tokens JSON, design spec, hybrid) with templates for each.
---
# Output Formats

A library of starting structures and worked examples. Nothing here is a rule. Restyle every template to the project's own tokens and components, and deliver in the format the project already uses; if the project has none, treat these as scaffolding and design from the subject.

Deliverable format specifications for UI designs. Choose based on use case and downstream requirements.

---

## Format Selection Guide

| Format | Best For | Deliverable |
|--------|----------|-------------|
| [Raw HTML/Tailwind](#format-1-raw-htmltailwind) | Quick prototypes, demos, copy-paste | `.html` file or code block |
| [React Component](#format-2-react-component) | Production apps, component libraries | `.tsx` file with TypeScript |
| [Design Tokens JSON](#format-3-design-tokens-json) | Design system handoff, theming | `.json` config file |
| [Design Spec](#format-4-design-spec) | Figma/tool handoff, documentation | Markdown specification |
| [Hybrid](#format-5-hybrid) | Complex deliverables, documentation | Multiple formats combined |

---

## Format 1: Raw HTML/Tailwind

**Use when:**
- Quick prototyping or demos
- Copy-paste into existing projects
- Client needs immediate implementation
- No build tooling available

**Output structure:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Component Name</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body>
  <!-- Component HTML with inline Tailwind classes -->
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
    <h1 class="text-4xl font-bold text-gray-900">Component Title</h1>
    <!-- More content -->
  </div>
</body>
</html>
```

**Include:**
- Complete HTML structure
- All Tailwind classes inline
- Responsive breakpoints
- All state variations (hover, focus, etc.)
- Comments for customization points

**Example deliverable:**
```markdown
## Component Name

### Implementation

[Full HTML code block above]

### Customization Points

**Colors:**
- Primary: `bg-blue-600` → Replace with your brand color
- Text: `text-gray-900` → Adjust for your palette

**Spacing:**
- Section padding: `py-16` → Adjust vertical rhythm
- Container: `max-w-7xl` → Change max width

### Browser Support

- Modern browsers with Tailwind CSS v3+
- Requires CDN or installed Tailwind
```

---

## Format 2: React Component

**Use when:**
- Production React/Next.js applications
- Component library development
- TypeScript-based projects
- Need reusable, typed components

**Output structure:**

```typescript
import { cva, type VariantProps } from "class-variance-authority";
import { HTMLAttributes } from "react";

const componentVariants = cva(
  "base classes here",
  {
    variants: {
      variant: {
        default: "bg-blue-600 text-white hover:bg-blue-700",
        secondary: "bg-gray-100 text-gray-900 hover:bg-gray-200",
        outline: "border-2 border-gray-300 hover:border-gray-400",
      },
      size: {
        sm: "px-3 py-1.5 text-sm",
        md: "px-6 py-3",
        lg: "px-8 py-4 text-lg",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "md",
    },
  }
);

export interface ComponentProps
  extends HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof componentVariants> {
  // Additional props
}

export const Component = ({
  variant,
  size,
  className,
  ...props
}: ComponentProps) => {
  return (
    <div className={componentVariants({ variant, size, className })} {...props}>
      {/* Component JSX */}
    </div>
  );
};
```

**Include:**
- TypeScript types and interfaces
- CVA variants for flexibility
- Proper prop spreading
- JSDoc comments for documentation
- Usage examples

**Example deliverable:**
```markdown
## Component Name (React)

### Installation

\`\`\`bash
npm install class-variance-authority
\`\`\`

### Component Code

[TypeScript code block above]

### Usage

\`\`\`tsx
import { Component } from "./Component";

export default function Page() {
  return (
    <>
      <Component variant="default" size="md">
        Default button
      </Component>

      <Component variant="outline" size="lg">
        Large outline button
      </Component>
    </>
  );
}
\`\`\`

### Props

| Prop | Type | Default | Description |
|------|------|---------|-------------|
| variant | "default" \| "secondary" \| "outline" | "default" | Visual style |
| size | "sm" \| "md" \| "lg" | "md" | Component size |
| className | string | - | Additional Tailwind classes |
```

---

## Format 3: Design Tokens JSON

**Use when:**
- Handing off design system to developers
- Theming multiple applications
- Design tool → code pipeline
- Need structured configuration

**Output structure:**

```json
{
  "colors": {
    "brand": {
      "primary": {
        "50": "#eff6ff",
        "100": "#dbeafe",
        "500": "#3b82f6",
        "600": "#2563eb",
        "700": "#1d4ed8",
        "900": "#1e3a8a"
      },
      "secondary": {
        "500": "#10b981",
        "600": "#059669"
      }
    },
    "semantic": {
      "success": "#10b981",
      "warning": "#f59e0b",
      "error": "#ef4444",
      "info": "#3b82f6"
    },
    "neutral": {
      "50": "#f9fafb",
      "100": "#f3f4f6",
      "500": "#6b7280",
      "900": "#111827"
    }
  },
  "spacing": {
    "xs": "0.25rem",
    "sm": "0.5rem",
    "md": "1rem",
    "lg": "1.5rem",
    "xl": "2rem",
    "2xl": "3rem"
  },
  "typography": {
    "fontFamily": {
      "sans": ["Inter", "system-ui", "sans-serif"],
      "serif": ["Georgia", "serif"],
      "mono": ["Menlo", "monospace"]
    },
    "fontSize": {
      "xs": ["0.75rem", { "lineHeight": "1rem" }],
      "sm": ["0.875rem", { "lineHeight": "1.25rem" }],
      "base": ["1rem", { "lineHeight": "1.5rem" }],
      "lg": ["1.125rem", { "lineHeight": "1.75rem" }],
      "xl": ["1.25rem", { "lineHeight": "1.75rem" }],
      "2xl": ["1.5rem", { "lineHeight": "2rem" }],
      "3xl": ["1.875rem", { "lineHeight": "2.25rem" }],
      "4xl": ["2.25rem", { "lineHeight": "2.5rem" }]
    },
    "fontWeight": {
      "normal": "400",
      "medium": "500",
      "semibold": "600",
      "bold": "700"
    }
  },
  "borderRadius": {
    "none": "0",
    "sm": "0.125rem",
    "md": "0.375rem",
    "lg": "0.5rem",
    "xl": "0.75rem",
    "2xl": "1rem",
    "full": "9999px"
  },
  "shadows": {
    "sm": "0 1px 2px 0 rgba(0, 0, 0, 0.05)",
    "md": "0 4px 6px -1px rgba(0, 0, 0, 0.1)",
    "lg": "0 10px 15px -3px rgba(0, 0, 0, 0.1)",
    "xl": "0 20px 25px -5px rgba(0, 0, 0, 0.1)"
  }
}
```

**Include:**
- Complete color palette with shades
- Spacing scale (4px grid)
- Typography system (families, sizes, weights)
- Border radius values
- Shadow definitions
- Optional: animations, transitions, breakpoints

**Example deliverable:**
```markdown
## Design System Tokens

### Configuration File

[JSON above]

### Integration

**Tailwind CSS:**
\`\`\`javascript
// tailwind.config.js
const tokens = require('./design-tokens.json');

module.exports = {
  theme: {
    extend: {
      colors: tokens.colors,
      spacing: tokens.spacing,
      fontFamily: tokens.typography.fontFamily,
      fontSize: tokens.typography.fontSize,
      // ...
    },
  },
};
\`\`\`

**CSS Variables:**
\`\`\`css
:root {
  --color-primary-500: #3b82f6;
  --color-primary-600: #2563eb;
  --spacing-md: 1rem;
  /* ... */
}
\`\`\`

### Usage Notes

- Color values use hex format for maximum compatibility
- Spacing follows 4px grid (0.25rem base unit)
- Typography line heights optimized for readability
- Shadows use rgba for better browser support
```

---

## Format 4: Design Spec

**Use when:**
- Handing off to Figma or design tools
- Need documentation without code
- Client reviews before implementation
- Creating design system documentation

**Output structure:**

```markdown
# Component Name - Design Specification

## Overview

Brief description of component purpose and use cases.

## Layout

### Structure
- Container: max-width 1280px, centered
- Padding: 64px vertical, 32px horizontal
- Grid: 12 columns, 24px gap

### Hierarchy
1. Primary heading (48px, Bold, Gray 900)
2. Supporting text (18px, Regular, Gray 600)
3. CTA button (prominent placement)

## Typography

| Element | Font | Size | Weight | Line Height | Color |
|---------|------|------|--------|-------------|-------|
| H1 | Inter | 48px | 700 | 1.2 | Gray 900 |
| H2 | Inter | 36px | 700 | 1.3 | Gray 900 |
| Body | Inter | 16px | 400 | 1.5 | Gray 700 |
| Caption | Inter | 14px | 400 | 1.4 | Gray 500 |

## Colors

### Primary Palette
- Primary: #2563EB (Blue 600; 5.17:1 with #FFFFFF)
- Primary Hover: #1D4ED8 (Blue 700)
- Primary Text: #FFFFFF

### Neutral Palette
- Background: #FFFFFF
- Surface: #F9FAFB (Gray 50)
- Border: #E5E7EB (Gray 200)
- Text Primary: #111827 (Gray 900)
- Text Secondary: #6B7280 (Gray 500)

### Semantic Colors
- Success: #10B981 (Green 500)
- Warning: #F59E0B (Amber 500)
- Error: #EF4444 (Red 500)

## Spacing

Based on 4px grid:
- Tight: 8px
- Standard: 16px
- Comfortable: 24px
- Spacious: 32px
- Section: 64px

## States

### Default
[Visual description]

### Hover
- Background: Darken 10%
- Cursor: Pointer
- Transition: 200ms ease-out

### Focus
- Outline: 2px solid Primary
- Offset: 2px

### Disabled
- Opacity: 50%
- Cursor: not-allowed

### Loading
- Show spinner
- Opacity: 75%
- Disable interaction

## Responsive Behavior

### Mobile (< 768px)
- Stack elements vertically
- Reduce padding to 16px
- Font sizes: -4px from desktop

### Tablet (768px - 1024px)
- 2-column grid where applicable
- Maintain desktop spacing

### Desktop (> 1024px)
- Full layout as specified
- Max width container

## Accessibility

- WCAG 2.2 AA compliant
- Minimum contrast ratio: 4.5:1 for normal text, 3:1 for large text (24px, or about 18.7px bold) and UI components
- Touch targets: 24×24px minimum (WCAG 2.2 AA), 44×44px recommended
- Keyboard navigable (Tab, Enter, Space)
- Screen reader: Proper ARIA labels
- Reduced motion: Respect user preference

## Assets Needed

- [ ] Logo (SVG)
- [ ] Icons (24×24px, stroke-2)
- [ ] Placeholder images (16:9 aspect ratio)
- [ ] Custom illustrations (if applicable)

## Implementation Notes

- Use semantic HTML (`<header>`, `<nav>`, `<main>`)
- Implement in the project's own styling system (CSS variables, Tailwind, CSS Modules, etc.)
- Container queries for card responsiveness
- Dark mode: Define all color variants
```

**Include:**
- Visual measurements and specifications
- Complete color palette with hex values
- Typography scale with all properties
- Spacing system clearly defined
- All states with visual descriptions
- Responsive breakpoint behaviors
- Accessibility requirements
- Asset requirements

---

## Format 5: Hybrid

**Use when:**
- Complex projects needing multiple formats
- Design system launch
- Documentation + implementation required
- Multiple stakeholders (designers + developers)

**Output structure:**

```markdown
# Component Name - Complete Deliverable

## 1. Overview

[Description, use cases, examples]

## 2. Design Specification

[Full design spec from Format 4]

## 3. Design Tokens

\`\`\`json
[Tokens JSON from Format 3]
\`\`\`

## 4. Implementation

### HTML/Tailwind

[Code from Format 1]

### React Component

[Code from Format 2]

## 5. Usage Examples

### Basic Usage

[Code examples]

### Advanced Usage

[Code examples with variants]

## 6. Customization Guide

### Changing Colors

[Instructions with code examples]

### Adjusting Spacing

[Instructions with code examples]

## 7. Integration Checklist

- [ ] Install dependencies
- [ ] Add design tokens to config
- [ ] Import component
- [ ] Test all states
- [ ] Verify accessibility
- [ ] Check responsive behavior
```

**Include:**
- All formats combined
- Cross-references between sections
- Complete usage documentation
- Integration checklist
- Troubleshooting notes

---

## Deliverable Checklist

Before delivering any format:

### All Formats
- [ ] Component purpose clearly stated
- [ ] All states documented (default, hover, focus, loading, error, empty)
- [ ] Responsive behavior specified
- [ ] Accessibility requirements included
- [ ] Customization points identified

### Code Formats (HTML, React)
- [ ] Code is copy-paste ready
- [ ] All styling tokens or utility classes specified in the project's stack
- [ ] Comments for customization
- [ ] Mobile-first responsive
- [ ] Dark mode considered (if applicable)

### Spec Formats (Tokens, Design Spec)
- [ ] All measurements in rem/px clearly stated
- [ ] Color values in hex
- [ ] Complete typography scale
- [ ] Spacing system documented
- [ ] Asset requirements listed

---

## Format Conversion

If user requests a different format after initial delivery:

| From | To | Effort |
|------|-----|--------|
| HTML → React | Medium | Extract to component, add TypeScript types |
| HTML → Tokens | Medium | Extract values to structured JSON |
| Spec → HTML | High | Implement from measurements |
| Tokens → Tailwind Config | Low | Map JSON to config syntax |
| React → HTML | Low | Remove JSX, inline props |

---

## Related Documents

- [Component Library](component-library.md) - Examples in multiple formats
- [Page Templates](page-templates.md) - Complete pages (HTML format)
- [Design Archetypes](design_archetypes.md) - Project-type templates
