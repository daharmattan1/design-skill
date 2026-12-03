---
description: How to read an existing project and write its design system down, with where to look, what to extract, the questions code cannot answer and a DESIGN.md output template.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->

# Design system extraction

Depth for "writing down a look that already exists" in
[project-rules.md](../../project-rules.md), opened when a project has styled pages but no written
design system. project-rules.md's steps (read the code, ask only what code cannot show, draft,
show, write) still govern; this file is the detailed method and the full template.

The aim is a short file that is true. Document only what exists in the code or what the owner
says. A concise system that exists beats a complete one that takes three sessions.

---

## Where to look and what to extract

Scan in this order:

| Where | What to extract |
|---|---|
| `tailwind.config.{ts,js}` (or a Tailwind v4 `@theme` block in the main CSS) | Custom colour tokens, font families, spacing overrides, breakpoints |
| `globals.css`, `global.css`, `app.css` | CSS custom properties, root variables, base styles |
| `*.css` with `:root` or `--` | CSS variable definitions |
| `package.json` | UI library dependencies (a component kit, unstyled primitives and the like) |
| `README.md` | Design principles, brand notes |
| `src/components/` | Common component patterns, recurring class combinations |
| Brand assets (`public/`, `assets/`, `images/`) | Logo, brand colours visible in images |

---

## Token categories

From the scan and the answers, extract:

**Typography**
- Font families: display, body, mono.
- The type scale (class names or pixel values).
- Weights in use.
- Line heights for body and headings.

**Colour**
- The primary or brand colour (a value or a CSS variable).
- The secondary or accent colour.
- The neutral and background scale.
- Semantic colours: success, error, warning, info.

[color-theory.md](../design-ui/color-theory.md) covers OKLCH and token patterns for writing these
down.

**Spacing**
- The base unit (4px, 8px and so on).
- Common spacing values in use.
- Section padding patterns.

**Components**
- Button variants (for example primary, secondary, ghost, destructive).
- Card or panel style.
- Input field style.
- Navigation pattern.

---

## Questions code cannot answer

Scanned files supply the tokens; questions supply the intent. Adapt the questions to what the scan
found. Ask at most three at once: start with the two that matter most, then follow up.

| Question | Where the answer goes |
|---|---|
| What is this product? (one sentence) | Overview |
| Who is the primary user? (consumer, developer, a business, an internal team) | Overview |
| What aesthetic describes it? Offer named directions from [aesthetic-directions.md](../design-ui/aesthetic-directions.md) if helpful | Overview |
| Which brands or products inspire it? | Overview |
| Is there a dark mode? | Colors |
| Are there brand guidelines to follow (logos, colours, fonts)? | Colors, Typography, Do's and Don'ts |

When the project has marketing or landing pages, not only product UI, also ask:

| Question | Where the answer goes |
|---|---|
| What three words describe the brand's personality? (its character, not its features) | Overview |
| What must it not look like? (competitors, styles or patterns to avoid) | Overview, and Do's and Don'ts if stated as a rule |
| What is the one thing someone should remember after visiting? | Overview |
| Does the design serve the product (product UI), make the impression (marketing), or both? | Overview |

A fuller set of brand questions is in
[brand-context-template.md](../design-ui/brand-context-template.md); the answers still go into the
one `DESIGN.md`, not a second file.

---

## Output template

This produces the project's `DESIGN.md`, in the shape of
[the skill's template](../../../templates/DESIGN.md) (tokens in YAML frontmatter, then short prose
sections). Every value comes from the code or the owner. Every entry carries a status:

- **in use**: found in the code (say where, when it is not obvious);
- **decided YYYY-MM-DD**: the owner said so.

Never mark an inference as decided. Delete any section with nothing real in it. Placeholders in
angle brackets are to be replaced from the code; nothing here is a suggested value.

````markdown
---
version: alpha
name: <Project name>
description: <One line: what it is, who it is for, what it should feel like>
colors:
  <role>: "<value from the token source>"
  # one entry per colour role found
typography:
  <role>:
    fontFamily: <family as loaded>
    fontSize: <size from the scale>
    fontWeight: <weight in use>
    lineHeight: <value, if set>
  # one entry per type role found
rounded:
  <name>: <radius in use>
spacing:
  <name>: <step in use>
---

# <Project name> design rules

Token source of truth: `<path to the theme config, CSS variables or tokens file>`

## Overview

<Two or three sentences from the owner's answers: who it is for, what a visitor should feel in
the first seconds, what it must never be mistaken for, and whether it is product UI, marketing or
both. Mark as decided with the date.>

Personality: <three words, from the owner> (decided YYYY-MM-DD)
Inspiration: <brands or products the owner named> (decided YYYY-MM-DD)
The one thing to remember: <from the owner> (decided YYYY-MM-DD)

## Colors

| Role | Token | Value | Use | Status |
|---|---|---|---|---|
| <Accent> | `<token>` | `<value>` | <where it appears, how sparingly> | in use |
| <Ground> | `<token>` | `<value>` | <main page ground> | in use |
| <Surface> | `<token>` | `<value>` | <cards, panels> | in use |
| <Text> | `<token>` | `<value>` | <body copy> | in use |
| <Text, secondary> | `<token>` | `<value>` | <labels, metadata> | in use |
| <Success / Warning / Error / Info> | `<token>` | `<value>` | <states> | in use |

<Dark mode: the counterpart for each role, or "none" with its status.>

## Typography

| Role | Family | Weights in use | Class or token | Status |
|---|---|---|---|---|
| <Display / heading> | <family> | <weights> | `<class>` | in use |
| <Body> | <family> | <weights> | `<class>` | in use |
| <Mono> | <family> | <weights> | `<class>` | in use |

| Use | Class or token | Size / line height | Weight | Status |
|---|---|---|---|---|
| <Page title> | `<class>` | <size / lh> | <weight> | in use |
| <Section heading> | `<class>` | <size / lh> | <weight> | in use |
| <Body> | `<class>` | <size / lh> | <weight> | in use |
| <Small print> | `<class>` | <size / lh> | <weight> | in use |

## Layout

- Spacing steps in use: <list, with what each is for> (in use)
- Section vertical padding: <value per breakpoint> (in use)
- Container: <max width, side padding> (in use)
- Breakpoints that matter: <list> (in use)

## Elevation & Depth

<How surfaces get depth here: flat with lines, shadow, layered colour or imagery. The card recipe
and the section background treatment, copied exactly from the code. Anything the owner has ruled
out.> (in use / decided)

## Shapes

| Element | Radius | Status |
|---|---|---|
| <Buttons> | <value> | in use |
| <Cards> | <value> | in use |
| <Inputs> | <value> | in use |

## Components

Reuse these. Do not rebuild them.

| Component | Path | Use it for | Status |
|---|---|---|---|
| <Button> | `<path>` | <variants: list the ones that exist> | in use |
| <Card> | `<path>` | <what it is for> | in use |
| <Input> | `<path>` | <what it is for> | in use |
| <Navigation> | `<path>` | <what it is for> | in use |

<For a project without component files (plain HTML or utility classes inline), record each recipe
exactly as it appears in the code:>

```html
<!-- Primary button, copied from <file> -->
<button class="<classes from the code>">Label</button>

<!-- Card, copied from <file> -->
<div class="<classes from the code>">…</div>

<!-- Input, copied from <file> -->
<input class="<classes from the code>" type="text">
```

## Do's and Don'ts

Rules the owner stated, in their words:

- <"..."> (decided YYYY-MM-DD)

Conventions visible in the code (not yet confirmed by the owner):

- <a pattern that every page follows> (in use)

## Open questions

- <Inconsistencies found: two button radii, a stray colour, a heading size used once.>
- <Choices nobody has made yet.>
````

---

## Pitfalls

- **Assuming.** Verify every value against the code; ask when uncertain.
- **Overwriting.** If a rules file exists under any name, extend it; do not replace it or start a
  second one.
- **Inventing tokens.** Only document what exists. A gap goes under Open questions.
- **Comprehensive over fast.** Write the short true version first; it can grow.
- **Skipping the questions.** Files supply the tokens; the questions supply the intent.
