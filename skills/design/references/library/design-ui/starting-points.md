---
description: Generic starting points (type scale, spacing, texture, personality, archetypes) for a blank project that has no design rules of its own.
---
<!-- The personality directions draw on Dammyjay93/interface-design (https://github.com/Dammyjay93/interface-design), Copyright (c) 2026 Damola Akinleye, MIT. Modified. See NOTICE.md. -->

# Starting points when a project has no rules of its own

These are starting points for a blank project: no written design rules, no token config, no existing
pages to learn from. A project's own rules, tokens and existing look always replace them. When a
project has its own type scale, spacing or personality, use that and ignore this file. Applying one
of these on top of a project's own rules is a mistake, not a safety net.

## Type scale

A Perfect Fourth (1.333) scale is a reasonable blank-slate starting point. The Tailwind names are
for illustration; use whatever styling system the project uses.

```
text-5xl  (48px) - Display, hero headlines
text-4xl  (36px) - H1, page titles
text-3xl  (30px) - H2, section headers
text-2xl  (24px) - H3, card titles
text-xl   (20px) - Lead text, emphasis
text-base (16px) - Body text
text-sm   (14px) - Secondary text, labels
text-xs   (12px) - Captions, metadata
```

## Spacing

A 4px-grid ladder (`p-1` to `p-16` in Tailwind terms: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64px) is a
common starting point.

## Texture and composition

On a blank slate, asymmetry, overlap, diagonal flow, grid-breaking, noise textures, grain overlays
and dramatic shadows are some of the ways to get away from template-generic output, when the subject
calls for them. They are options, not requirements: a calm, plain, symmetric page is just as valid
when it suits the content. Once a project has its own way of giving surfaces depth, that governs
instead.

## Personality

When nothing in the project or the brief settles the character of the interface, pick a
personality so the output does not drift to a generic average. The table below shows how
some project types have tended to lean. It illustrates the kind of choice, not a menu to pick a look
from, and the subject can overrule every row.

| Project Type | Personality | Key Traits |
|--------------|-------------|------------|
| **Developer tool** | Precision | Monospace, dense, minimal decoration |
| **Consumer app** | Warmth | Spacious, soft shadows, rounded corners |
| **Finance/Enterprise** | Sophistication | Cool palette, layered depth, subtle gradients |
| **Dashboard/Analytics** | Boldness | High contrast, dramatic spacing, data-first |
| **Utility/Admin** | Function | Muted colors, dense layouts like a code-hosting site |
| **Creative/Portfolio** | Expression | Bold typography, asymmetric layouts |

Ask the user which personality fits only when the project cannot answer it.
When the project already has a look, that look is the personality: skip this.

## Archetype templates

The project-type templates (SaaS landing, dashboard/app, content/blog, e-commerce, portfolio,
interactive evidence product) in [design_archetypes.md](design_archetypes.md) are blank-slate
starting structures. On a project
with its own page structure and conventions, those govern, not a generic archetype.
