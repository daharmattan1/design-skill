---
description: Lo-fi wireframe patterns for navigation, content, inputs and feedback, with a state matrix, annotation conventions and an output template.
---

# Wireframe Component Patterns

Lo-fi component library for rapid wireframing with complete state coverage. Depth for this skill's
structure work (`../../structure.md`).

These are starting structures, not a look: boxes and labels only. When a wireframe becomes a design,
restyle everything to the project's own tokens and components.

---

## Fidelity Levels

| Level | Characteristics | When to Use |
|-------|-----------------|-------------|
| **Lo-fi** | Gray boxes, placeholders, no styling | Early exploration, rapid iteration |
| **Mid-fi** | Basic structure, some typography | Stakeholder review, usability testing |
| **Hi-fi** | Full visuals, real content | Developer handoff, final approval |

**This document covers lo-fi patterns.**

---

## Navigation Patterns

### Header Bar
```
┌─────────────────────────────────────────────────────┐
│ [Logo]    [Nav Item] [Nav Item] [Nav Item]  [CTA]  │
└─────────────────────────────────────────────────────┘
```

### Sidebar Navigation
```
┌──────────┬──────────────────────────────┐
│ [Logo]   │                              │
├──────────┤                              │
│ ▶ Active │                              │
│   Item   │         Content Area         │
│   Item   │                              │
│   Item   │                              │
│   ──     │                              │
│   Item   │                              │
│   Item   │                              │
└──────────┴──────────────────────────────┘
```

### Breadcrumbs
```
Home > Category > Subcategory > Current Page
```

### Tabs
```
┌────────┬────────┬────────┐
│ Tab 1  │ Tab 2  │ Tab 3  │ ← active has border/fill
├────────┴────────┴────────┴──────────────┐
│                                          │
│           Tab content area               │
│                                          │
└──────────────────────────────────────────┘
```
For long detail pages, also offer a one-page toggle: every section stacks under a pinned bar and the tabs become jump links.

### Bottom Navigation (Mobile)
```
┌────────────────────────────────────┐
│          Content Area              │
├────────┬────────┬────────┬────────┤
│  Home  │ Search │  Add   │Profile │
│   🏠   │   🔍   │   ➕   │   👤   │
└────────┴────────┴────────┴────────┘
```

---

## Content Patterns

### Card
```
┌─────────────────────┐
│  ┌───────────────┐  │
│  │    [Image]    │  │
│  └───────────────┘  │
│  Title              │
│  Description text   │
│  [Meta] • [Meta]    │
│         [Action]    │
└─────────────────────┘
```

### List Item
```
┌─────────────────────────────────────────┐
│ [Icon]  Title                    [Meta] │
│         Description text         [→]    │
└─────────────────────────────────────────┘
```

### Table
```
┌────────┬────────────┬──────────┬────────┐
│ Header │ Header     │ Header   │ Action │
├────────┼────────────┼──────────┼────────┤
│ Data   │ Data       │ Data     │ [···]  │
├────────┼────────────┼──────────┼────────┤
│ Data   │ Data       │ Data     │ [···]  │
├────────┼────────────┼──────────┼────────┤
│ Data   │ Data       │ Data     │ [···]  │
└────────┴────────────┴──────────┴────────┘
```

### Hero Section
```
┌─────────────────────────────────────────┐
│                                         │
│         Headline Text                   │
│         Subheadline supporting copy     │
│                                         │
│         [Primary CTA]  [Secondary]      │
│                                         │
└─────────────────────────────────────────┘
```

### Feature Grid (2x2)
```
┌───────────────┬───────────────┐
│ [Icon]        │ [Icon]        │
│ Feature 1     │ Feature 2     │
│ Description   │ Description   │
├───────────────┼───────────────┤
│ [Icon]        │ [Icon]        │
│ Feature 3     │ Feature 4     │
│ Description   │ Description   │
└───────────────┴───────────────┘
```

---

## Input Patterns

### Text Field
```
Label
┌─────────────────────────────────┐
│ Placeholder text                │
└─────────────────────────────────┘
Helper text
```

### Text Field (Error State)
```
Label
┌─────────────────────────────────┐ ← red border
│ Invalid input                   │
└─────────────────────────────────┘
⚠️ Error message explaining issue
```

### Dropdown/Select
```
Label
┌─────────────────────────────┬───┐
│ Selected option             │ ▼ │
└─────────────────────────────┴───┘
```

### Checkbox Group
```
Options
☐ Option 1
☑ Option 2 (selected)
☐ Option 3
```

### Radio Group
```
Options
○ Option 1
● Option 2 (selected)
○ Option 3
```

### Search Bar
```
┌───┬─────────────────────────────┐
│ 🔍│ Search...                   │
└───┴─────────────────────────────┘
```

### File Upload
```
┌─────────────────────────────────┐
│    ┌─────────┐                  │
│    │  📁⬆️   │                  │
│    └─────────┘                  │
│    Drop files or [Browse]       │
│    PNG, JPG up to 10MB          │
└─────────────────────────────────┘
```

---

## Feedback Patterns

### Toast Notification
```
                    ┌──────────────────────────┐
                    │ ✓ Success message    [×] │
                    └──────────────────────────┘
```

### Modal Dialog
```
        ┌───────────────────────────────┐
        │ Modal Title               [×] │
        ├───────────────────────────────┤
        │                               │
        │ Modal content and message     │
        │                               │
        ├───────────────────────────────┤
        │      [Cancel]  [Confirm]      │
        └───────────────────────────────┘
```

### Alert Banner
```
┌─────────────────────────────────────────────────┐
│ ⚠️ Warning: Alert message with action  [Action] │
└─────────────────────────────────────────────────┘
```

### Empty State
```
┌─────────────────────────────────────────┐
│                                         │
│              [Illustration]             │
│                                         │
│         No items yet                    │
│         Description of what to do       │
│                                         │
│            [Add First Item]             │
│                                         │
└─────────────────────────────────────────┘
```

### Loading Skeleton
```
┌─────────────────────────────────────────┐
│ ████████████████                        │
│ ████████████████████████████████        │
│ ██████████████████████                  │
└─────────────────────────────────────────┘
```

### Error State (Page Level)
```
┌─────────────────────────────────────────┐
│                                         │
│               [Error Icon]              │
│                                         │
│         Something went wrong            │
│         Error description               │
│                                         │
│          [Try Again]  [Go Home]         │
│                                         │
└─────────────────────────────────────────┘
```

---

## State Documentation Matrix

Document these states for every interactive component:

| Component | Default | Hover | Active | Disabled | Error | Loading | Empty |
|-----------|---------|-------|--------|----------|-------|---------|-------|
| Button | ✓ | ✓ | ✓ | ✓ | - | ✓ | - |
| Input | ✓ | ✓ | ✓ | ✓ | ✓ | - | ✓ |
| Card | ✓ | ✓ | ✓ | - | - | ✓ | - |
| Table | ✓ | ✓ | - | - | ✓ | ✓ | ✓ |
| Dropdown | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Modal | ✓ | - | - | - | - | ✓ | - |
| Toast | ✓ | - | - | - | - | - | - |

---

## Annotation Conventions

### Interaction Notes
```
┌────────────────┐
│                │  ← 1. Click opens modal
│   Element      │  ← 2. Hover shows tooltip
│                │
└────────────────┘
```

### Responsive Notes
```
┌────────────────┐
│   Desktop      │  @ ≥1024px: Side by side
│   [  ] [  ]    │  @ 768-1023px: Stack
│                │  @ <768px: Hide secondary
└────────────────┘
```

### Accessibility Notes
```
┌────────────────┐
│   Button       │  a11y: aria-label="Close dialog"
│                │  a11y: focus visible
└────────────────┘
```

---

## Wireframe Output Template

```
## [Screen Name] Wireframe

**Screen type:** [Dashboard/Form/Detail/List/etc.]
**Entry from:** [Previous screen]
**Exits to:** [Next screens]

### Layout

[ASCII wireframe here]

### Components

| # | Component | State | Notes |
|---|-----------|-------|-------|
| 1 | [name] | [states to document] | [behavior] |

### Responsive Behavior

| Breakpoint | Changes |
|------------|---------|
| Desktop (≥1024px) | [default] |
| Tablet (768-1023px) | [changes] |
| Mobile (<768px) | [changes] |

### Accessibility Requirements

- [ ] Focus order logical
- [ ] All images have alt text
- [ ] Form fields have labels
- [ ] Error messages announced
```
