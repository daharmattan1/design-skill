---
description: How to design or redesign a page, section or component, inside an existing project or from nothing.
---

# Make

Use this when the user wants a page, section or component designed or redesigned. It covers both
cases: a project that already has rules or a styled site, and a blank start.

## Before you draw

For any page, section or multi-state component, pick one or two references from "Go deeper" at the
end of this file before you sketch, and name them in your reply.

Pin the subject, the audience and the single job of the page yourself, from the request and the
project. State them in one line: "A booking page for a climbing gym, for first-time visitors; job:
book a taster session." Then take one of two branches. Neither is the lesser case.

**Inside what exists.** Read the project's rules, its token source and the two existing pages
closest to the target. Reuse its components before inventing new ones. Take sizes, colors and
spacing from the project, never from the nearest framework default; if it names a section-heading
size, use that one. If an approved section or asset already covers the need, port it as it is
rather than redrawing it. If a look is already there but nobody wrote it down, match it and say you
inferred it.

**A comp outside the site's code** (a standalone HTML file for an existing site) starts from the
site's own values: copy its colour, type, spacing and radius tokens into one `:root` block of CSS
variables, with the rule file's minimums beside them (tap size, contrast, radius), and use only
those variables in the comp. Before showing it, list every colour, size, spacing and radius value
in the comp's CSS and inline styles and check each against that block; fix or name any that is not
there. Hand-typed values are where comps drift off a site's palette and scale.

**From nothing.** Design from the subject's own world: its materials, tools, artifacts and
vocabulary. Then read [the vendored frontend-design guide](vendor/anthropic-frontend-design/frontend-design.md)
for the visual plan (palette, type, layout, principles, copy) and its list of the looks generated
pages fall into. That guide says to confirm the subject with the client. Here, state your proposal
in one line and keep going; the two shapes below are the cheap moment for the user to steer. Let the subject set the look. If you open the archetypes
or the starting points from the table at the end, borrow a section budget or a scale, never a stock
personality.

## Shapes before polish

For anything page-sized, or any section that matters, sketch two structurally different layouts in
ASCII before any styled code (or as many as the user asked for). Different means a different
dominant object or arrangement, not the same grid restyled. If you drew on a library reference for
the structures, name it in the reply. For each, say what it becomes on a phone: what reorders, what collapses, what
gets promoted. A phone layout is a recomposition, not a shrink; a wide diagram may become a staged
sequence, never an unreadable miniature.

```
A: claim left, live schedule right    B: schedule full width, claim as caption
phone: schedule moves above the fold  phone: schedule becomes a day-by-day list
```

Recommend one and say why in a sentence. If the user asked for a design, stop here and show them.
If they asked you to build it, build the recommended one in the same turn and keep the other sketch
in the reply. Never present a polished first draft as the only option for something page-sized:
once a polished render exists, every later round only restyles it.

For a redesign, check first whether the story changed: new positioning, new audience, or a brief
that contradicts the current layout. If it did, start the sketches from the new story, not from the
old containers.

## Rules of composition worth carrying

- **One job and one dominant object per section.** Supporting labels and cards are fine; a second
  structure the reader has to decode is not.
- **Neighbours differ.** Two adjacent sections must not make the same claim or use the same
  geometry. Combine, move or cut one.
- **Real content and real proof over decoration.** An image can be ground (atmosphere), evidence (a
  real output, screenshot or dataset), a diagram, or film. Atmosphere sets the mood a section sits
  on; it never stands in for proof. A section that needs evidence carries evidence.
- **A budget of sections.** Decide how many sections the page gets from its job (a decision page
  needs fewer than a long argument) and keep to it. More to say is not a reason for a ninth.
- **One signature object per important page.** The one thing a visitor would describe to a friend.
  Spend effort there and keep the rest quiet. Working product screens (settings, forms, tables)
  do not need one: there, clarity and the project's conventions are the job.
- **Pictures and text each get their own space.** Keep both in the normal flow of the page. A
  decoration positioned over the layout beside some text is what ends up on top of the words at a
  width nobody checked. Text set on an image on purpose needs a solid enough ground and a look at
  every width.
- **An idea is not automatically a box.** If the arrangement already shows the point, do not add a
  labelled card that repeats it.
- **A heading says something a visitor could repeat,** in ordinary words. "Topic: finding, and
  finding" and a bare statistic are notes, not headings. Open a section on its heading, without a
  small label above it, unless the label tells the reader something the heading does not.
- **Copy and object share the work.** When an object can show the mechanism, the headline names the
  payoff and the subhead introduces the object; do not stack paragraphs that repeat what the object
  shows. Copy fits its containers: set rough lengths per slot so the design constrains the copy.
- **When the story changes, change the containers,** not just the words in them.
- **When the design needs real data you do not have** (numbers, quotes, logos, what other members
  pay), build the slot and leave it empty or hidden, say so, and ask for the data. Never fill it
  with invented figures. Plain stand-ins for a business's name, address, prices or hours are fine
  on a first build, and so is demo state an interactive piece needs to make sense (which slots
  are taken, a sample cart); list each one so the user can replace it. If the page changes with
  the time or date, say what moment your screenshot shows.

## Working from a reference site

When the user says "make ours like this", name what you are borrowing (a way of showing
information: a fixed rail beside a moving canvas, depth as hierarchy, one number with a motion that
explains it) and name what you are leaving behind (its palette, icons, subject, layout geometry).
Rebuild the idea in the project's own tokens and content. Expect to end far from the source: a first
pass that still looks like the reference is the failure, not the finish. Do not copy measurements,
images, copy or code. Done when a stranger could not tell which site it started from.

## Components

Use the project's own components first. For behavior (keyboard, focus, accessibility), lean on
solid unstyled primitives if the project already uses them. Never ship a library's stock look on a
branded page; restyle anything sourced to the project's tokens. On an internal tool or prototype
with no brand to protect, library defaults are fine.

## What to hand over

**The first thing they see is designed.** A data check, a scratch render or an unstyled draft is for
you, however clearly it is labelled. If they asked for a wireframe or a sketch, that is the design.
Use the project's real content in anything they will judge.

**Options go on the page.** When you build alternatives, put them in one file with a visible switch,
or side by side in one picture, so the user picks by looking. A list of options in chat asks them to
imagine it.

**For a design:** the two sketches with phone notes and the recommendation; a small token plan (only
when the project had no tokens); the one signature idea; short notes for whoever builds it (states
to cover, what must survive on a phone).

**For a build:** the built thing in the project's stack and styling system, plus two short lists:

```
From your rules: section heading size, card style, accent color (from the token config)
My calls where they were silent: schedule as the dominant object, phone order
```

Then look at it rendered if you can (the capture script in the skill's `scripts/` folder writes 375
and 1440 wide shots; the router gives the command) and
fix what you see. For a whole page, sweep the widths in between as well (`--widths
375,820,1024,1280,1440,1920`). If you cannot render, say "judged from source, not rendered". Leave out the
"from your rules" list when the project had none. Do not offer to save decisions on a first
delivery: nothing has been accepted yet. Make the router's one-line offer when the user accepts
the result or asks for the next page.

## Done when

- **Design:** the subject, audience and job are stated; at least two genuinely different shapes are shown
  with their phone versions; one is recommended with a reason; the user can say yes or pick the
  other.
- **Build:** the recommended shape is built in the project's own stack, takes its values from the
  project's tokens (or your stated plan), has its states and phone layout, and has been looked at
  rendered or plainly marked as not; both lists and the alternate sketch are in the reply.

## Go deeper

Use these. For any page, section or multi-state component, open the one or two references below
that fit before you design, and say in the reply which you used. In a large file, find the heading you need and read that section, not the whole file.
When several rows match, as they will on a blank build, pick at most two, for the parts you have
not solved yet (for example section patterns for structure and color theory for a palette). Do
not open every row that applies. Take structure and states from the library. Take every color, font and size from the project, or
from the subject when the project has none.

| Reference | What is in it | Open it when |
|---|---|---|
| [Section patterns](library/design-ui/section-patterns.md) | Heroes, social proof, features, pricing, CTAs, footers | Sketching the shapes for a section and you want more structures to choose between |
| [Page templates](library/design-ui/page-templates.md) | Complete page layouts: homepage, blog, dashboard, portfolio | Designing a whole page from nothing, to see what a page of that type usually carries |
| [Design archetypes](library/design-ui/design_archetypes.md) | What six common page types usually contain, and their usual mistakes | A blank project, to check your section budget and catch a missing region. Never as a look |
| [Component library](library/design-ui/component-library.md) | 25+ components with code and their states | Building a component, to check you covered every state |
| [Design principles](library/methods/design-principles.md) | Mobile-first, component variants, dark mode, state patterns, hand-off, the pre-design and output checklists | You need a concrete responsive, dark-mode, variant or hand-off pattern |
| [Modern layouts](library/design-ui/modern-layouts.md) | Bento grids, container queries, layout mechanics | The layout itself is the hard part |
| [Micro-interactions](library/design-ui/micro-interactions.md) | Hover, scroll, loading and feedback animations | Adding motion to something that reads flat |
| [Animation patterns](library/design-ui/animation-patterns.md) | CSS animation, reduced motion, timing bands | Choosing durations and easing, or building a page-load sequence |
| [Accessibility guide](library/design-ui/accessibility-guide.md) | WCAG 2.2 AA and ARIA patterns by component | Building forms, dialogs, tabs, menus or keyboard-heavy controls |
| [UX writing](library/design-ui/ux-writing.md) | Wording for errors, empty, loading and success states, and CTAs | Writing labels, empty or error states, or a destructive confirmation |
| [Starting points](library/design-ui/starting-points.md) | A type scale, a spacing ladder, a personality either/or | The project has no tokens and you need somewhere to start |
| [Design system starters](library/design-ui/design_system_starters.md) | Ways to structure tokens, from minimal to semantic | Setting up tokens for a new project |
| [Color theory](library/design-ui/color-theory.md) | OKLCH, tinted neutrals, 60-30-10 | Building or extending a palette |
| [Worked example: color system](library/design-ui/example-terminal-color-system-analysis.md) | Diagnosing a palette whose elements blur together | Elements that should read as different kinds look the same |
| [Validation protocol](library/design-ui/validation_protocol.md) | The layout reconception check and a design, validate, refine loop | Redesigning a page whose story or audience changed |
| [Design foundations](library/design-ui/design-foundations.md) | Gestalt, hierarchy, typography, color | You need the reasoning behind a call |
| [Aesthetic directions](library/design-ui/aesthetic-directions.md) | A vocabulary of looks, the memorable-element principle | Naming or describing a direction |
| [External inspiration](library/design-ui/external-inspiration.md) | Where to look for real-world references | The user wants references to react to |
| [Component sourcing](library/design-ui/component-sourcing-policy.md) | How much of a component library's look to adopt | Using a component library on a branded page |
| [Interactive evidence products](library/ux/interactive-evidence-products.md) | Structure for trackers, maps and reports with filters | Building a research hub, a market map or a filterable report |
| [Output formats](library/design-ui/output_formats.md) | What a design hand-off should contain | Handing a design to whoever builds it |
