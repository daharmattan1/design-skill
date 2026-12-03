---
description: Where UI components come from and how much of their look to adopt - borrow behaviour from unstyled primitives, take the look from the project.
---

# Component sourcing: borrow behaviour, not the look

Where UI components come from, and how much of their look to adopt: the line between reusing solid
primitives and shipping a templated skin that reads as generic.

## The policy

1. **Unstyled or low-style primitives are a consulted baseline, not a default look.** Libraries such
   as shadcn/ui and Radix get accessibility, keyboard
   handling, focus and composition right; see the vendored
   [Web Interface Guidelines](../../vendor/vercel-web-interface-guidelines/AGENTS.md) for what
   "right" means. Reach for them for *behavior and structure*. On a branded surface, do not ship
   their default visual style as the finished look.

2. **On a branded page, the project's own look wins.** Any component, sourced or hand-built, is
   restyled to the project's own tokens (colours, type scale, spacing, radius, and the way its
   surfaces get depth). If a sourced component's structure forces a departure from the project's
   rules, write the departure down before shipping: in the project's design notes (see
   [../../project-rules.md](../../project-rules.md)) or, for a diagram or complex visual, in its
   [visual design contract](../diagrams/visual-design-contract-protocol.md). A departure is a
   decision, not an accident.

3. **Reuse the project's own version first.** Before sourcing or hand-rolling a component, check
   whether the project already has one that does the job (its components folder, its section
   library, its existing pages). Ask "does a better version already exist here?" before building.
   Never hand-roll a facsimile of a component the project already has.

4. **Internal tools and prototypes may adopt library defaults freely.** Where there is no brand to
   protect, shipping shadcn/Radix defaults or a component library's stock skin is fine and fast;
   spend the effort where identity matters. A small single-file utility can stay one file, with no
   framework and no build step.

5. **Never a stock skin on a branded surface.** A branded page assembled from unmodified library
   components with their stock styling reads as "any generated page", however clean it is.

## In one line

Source **behavior** freely (accessible, well-built primitives); on branded pages, never source the
**look**. The look comes from the project, and every sourced departure is written down.
