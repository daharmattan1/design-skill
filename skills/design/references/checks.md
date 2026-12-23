---
description: Short checklists for states and edge cases, interface wording, machine-made tells and the key accessibility numbers; read the section you need.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
<!-- The "current AI-default looks" are adapted from Anthropic's frontend-design skill (https://github.com/anthropics/skills), Apache-2.0. Modified. -->
# Checks

Lists only. The method for using them is in [review.md](review.md) and [improve.md](improve.md).

## States and edge cases

Every interactive or data-backed element must survive these.

- **Data:** zero items (empty state with a next step); one item in a layout built for many; a
  very large count (50+ in a dropdown, 1,000+ in a table); a string three times the expected
  length; an unbroken email or URL; names with apostrophes, ampersands or `<`; a missing image,
  avatar or field; a null value from the server.
- **Async:** loading (layout holds its shape); error with plain cause, a recovery action and a
  way out if that fails; success that confirms and points to the next step; disabled, with a
  reason when it is not obvious.
- **Interaction:** hover, focus, active and disabled on every control; double-submit; acting on
  stale data after hours open; session expiry mid-task; offline; a destructive action with a
  confirm step or undo; unsaved changes on leaving.
- **Device:** 375 and 1440 wide with no sideways scroll (320 as an extra check when hardening); landscape phone for forms and
  dialogs; the on-screen keyboard covering the field; slow connection; 2x and 3x screens.
- **Language:** text 30 to 40% longer (German) and much shorter (Japanese); right-to-left
  (spacing, borders and directional icons mirror); locale-formatted numbers, currency and dates.

## Interface wording

- **Buttons say what happens.** "Submit" → "Save changes". "Yes" → "Delete project".
- **Errors say what went wrong and how to fix it.** "Invalid input" → "Enter a date after today."
- **Blame the system, never the user.** "You entered an invalid email" → "Enter an email like
  name@example.com."
- **Plain words, no codes.** "401 Unauthorized" → "You were signed out. Sign in again."
- **Empty states invite an action.** "No items found." → "No projects yet. Create your first
  project."
- **Loading names the work.** "Loading..." → "Saving your changes…"
- **Destructive confirmations state the consequence.** "Are you sure?" → "Delete 'Q3 plan' and
  its 12 files? This can't be undone."
- **One name per action through a flow.** "Remove" button, "Delete item?" dialog → "Delete"
  everywhere.
- **Labels are not placeholders.** Placeholder "Email" with no label → label "Work email",
  placeholder "you@example.com".
- **Links say where they go.** "Click here" → "Read the pricing details".

## Machine-made tells

None of these is banned. A tell is a default that nobody chose. Each one counts only if it is
here without the subject or the project asking for it.

- A purple or violet gradient on white.
- Gradient-filled headline text.
- Frosted-glass panels (blur over a translucent fill).
- Cards nested inside cards.
- A hero row of big numbers with small labels ("98% satisfaction").
- Cyan or teal on a dark ground as the only accent.
- A rounded rectangle with a drop shadow as the only container shape.
- Bouncy entrance motion on every element.
- One generic sans (Inter, Roboto, the system stack) for everything, with no type contrast.
- Fully saturated primaries.
- Everything centred and at the same weight; centred hero, then three feature columns, then a
  call to action.
- Stock photography with no connection to the subject.
- A small label above a heading (an eyebrow), most of all in spaced-out capitals. The heading can
  open the section by itself.
- One word or phrase of the headline in another colour, in italics or in a different weight.
- 01, 02, 03 on things that are not a sequence.
- One card for everything: the same radius, the same soft grey shadow, a gradient wash behind.
- Small facts strung together with middle dots, a monospace face for small labels, and an arrow
  after every link.
- Every section fading and sliding up as it enters; every card lifting on hover.

Three whole looks that generated pages fall into. Each is a tell when the subject's world would have suggested
something else:

1. Warm cream ground, a high-contrast serif display face and one terracotta or rust accent.
2. Near-black ground with one acid-green or vermilion accent.
3. Broadsheet: hairline rules, square corners, dense newspaper columns.

## Accessibility numbers

- **Text contrast:** 4.5:1 for normal text; 3:1 for large text, meaning 18pt (24px) regular or
  14pt (about 18.7px) bold.
- **Non-text contrast:** 3:1 for control borders, icons, focus rings and chart marks against what
  sits next to them.
- **Touch targets:** at least 24×24px (WCAG 2.2 AA); aim for 44×44px on touch screens.
- **Focus:** every interactive element shows a visible focus indicator; never remove the outline
  without a replacement; a sticky header must not cover the focused element.
- **Reduced motion:** honour `prefers-reduced-motion`; every animation has a still or minimal
  version that keeps the meaning.
- **Meaning not by colour alone:** pair colour with text, an icon or a pattern.
- **Easier does not mean less.** For older or less technical readers, keep the full content at normal
  type sizes or larger. Remove the friction: fewer steps, plain labels, visible alternatives to
  gestures and hover.

For the rest (forms, keyboard, semantics, motion, performance) see
[the Vercel guidelines](vendor/vercel-web-interface-guidelines/AGENTS.md).

## Go deeper

The lists above are the short form. Open the long form below when a check needs detail, and read
the section you need.

| Reference | What is in it | Open it when |
|---|---|---|
| [Hardening patterns](library/design-ui/hardening-patterns.md) | The long form of the states and edge cases above | A check here needs detail |
| [UX writing](library/design-ui/ux-writing.md) | The long form of the wording rules | Rewriting more than a label or two |
| [AI slop test](library/design-ui/ai-slop-test.md) | The long form of the tells | Working out why something reads as generated |
| [Accessibility guide](library/design-ui/accessibility-guide.md) | WCAG 2.2 and ARIA patterns | Anything beyond the numbers above |
| [Fatal flaws](library/design-ui/fatal_flaws.md) | The failures that sink a page, with before and after code | Turning a failed check into a concrete fix |
