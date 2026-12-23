---
description: How to change an existing page, section or component in one named pass (direction, polish, harden or wording) and report before and after.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
# Improve

Use when the user asked for an existing thing to be changed: "make it bolder", "polish this",
"long names break the card", "fix the labels". Do one pass per turn and name it in your first line.

## The loop

Once you have named the pass, pick one or two references for it from "Go deeper" at the end of
this file, and name them in the report. A fix the user spelled out exactly (a size, a heading
style) needs none.

1. **Look at the current state** first, before reading rule files through: if the fault is already
   gone, nothing else needs reading. Render it at 375 and 1440 wide if you can (a screenshot, a
   browser, or the skill's capture script, see the router) and keep the images as the before. Otherwise read the
   source and say so. If what the user named is already right (the fault is fixed, or was never
   there), stop here: say so in two or three lines, with the value or screenshot that shows it, and
   open no reference.
2. **Name the pass** (direction, polish, harden or wording) and what will not change: name two or
   three things that work and must survive.
3. **Make the changes** in the project's own tokens, classes and components. With no written
   system, use the values the page already uses. Do not invent new colours, sizes or spacing
   steps to reach a goal; if the system blocks the goal, say so instead.
4. **Look again** the same way, and compare with the before.
5. **Report** (format at the end).

Stay inside the thing the user named. Ask before changing a shared token or a component used
elsewhere; say where else it appears. Anything you notice outside the pass goes in the report as
a note, not a fix. If the section's story has changed (new audience or framing), new words in the
old containers will not carry it: say that the layout needs reshaping and offer
[make.md](make.md) rather than forcing it through this pass.

## Changing something they have already seen

Someone who has seen a page has decided things about it, including parts they did not mention.

- **Fix what they named and keep the rest as rich as it was.** Detail, texture and data they did not
  complain about stay. If a critique (yours, or another tool's) says to simplify, that is a
  suggestion to raise with them. It is not their request.
- **"Too prominent" means turn it down:** smaller or quieter, in the place it already has. It does
  not mean delete it, or move it somewhere else without saying so.
- **A picture, chart or illustration they liked is changed in place,** from its own source. Do not
  redraw it from scratch, even when the change sounds structural. A fresh version loses the parts
  they liked and never said so.
- **After one miss on the look, stop building full versions.** Make two or three cheap directions,
  put them side by side, and let them choose by eye.
- **Say what went.** Anything that was on the page before and is not there now is listed in the
  report, including text you shortened. If nothing went, say that.

## Direction

For "bolder", "quieter", "simpler", "more like X". At most five changes per pass; pick the ones
that move the page furthest. Move within the project's rules and existing tokens. If the
direction would break a written rule (a colour, font or look the rules exclude), say which rule
and ask before doing it, unless the user explicitly asked for that departure: then make it inside
the thing they named, say which rule it departs from, and leave the rule itself unchanged.

- **Bolder:** find the strongest element and make it clearly dominant (size, weight, contrast,
  space around it). Remove or quiet the things competing with it. Widen the gap between heading
  and body sizes. Vary spacing so key moments get more room.
- **Quieter:** remove the loudest element and see if the page improves; repeat until removing
  more would hurt understanding. Narrow the colour range, cut decoration and effects that carry
  no meaning, reduce motion, tone down overselling copy.
- **Simpler:** ask of each element, "without this, does the page still do its job?" Keep the main
  action, the core claim, the strongest proof and the navigation people use. Cut duplicate proof,
  competing secondary actions and sections that exist only because pages usually have them.
  Simplify presentation, not content: if the core message disappears, you cut too deep.
- **More like X:** name the three to five traits of X that matter (type, colour, layout,
  density, motion) and take only those that fit the project's rules.

Make each change, then check the result still reads clearly and nothing that worked got worse.

## Polish

For a page that works but looks unfinished. Fix against the project's own scale when it has one.

- Alignment: shared edges line up; nothing is a few pixels off.
- Spacing rhythm: values sit on the scale; related things are closer than unrelated things;
  sections have deliberate tight and generous areas, not one even gap.
- Type hierarchy: a clear step between levels, body line length around 55 to 75 characters,
  headings that are more than bigger body text.
- Consistency: repeated elements (cards, buttons, list items) share size, padding, radius and
  treatment.
- States: every control has the interaction states listed in [checks.md](checks.md), styled
  consistently.

Polish does not change layout, structure or purpose. Keep any section the owner already approved
exactly as it is.

## Harden

For making it survive real content and conditions. List what the design assumes (name length,
item count, language, connection), break each assumption with a concrete case, fix, and check.
Take the cases from the states and edge cases list in [checks.md](checks.md). Typical fixes:
text that wraps or truncates in bounded boxes, flex children allowed to shrink, image fallbacks,
start/end spacing instead of left/right, buttons that grow with their label. Harden only cases
that can really happen in this product.

Split the report into **changed in code** and **verified by rendering**. Every case you could not
render (320px overflow, long-string layout, double-submit) is listed as not verified. Do not
change the look while hardening.

## Wording

For labels, errors, empty states, confirmations and helper text. List every piece of interface
text in the target, worst first: errors, destructive confirmations, empty states, buttons, form
labels, loading, success, navigation. Rewrite only what fails the wording rules in
[checks.md](checks.md) (labels that say what happens, errors that say how to fix, empty states
that invite an action, one name per action); leave text that already works. Check names across
the whole flow, not one screen. Match the project's voice. Clarify, never change the meaning.

## Report

```
Pass: polish (pricing section). Kept: card order, headline copy.
1. Plan cards: padding 20/24/18 → 24 on all three (spacing token md)
2. "Most popular" badge: off the card's top edge by 3px → aligned
Looked at: before and after at 375 and 1440.
Not verified: hover states (static screenshots only).
Removed: nothing.
Noticed, not changed: footer links fail contrast on the dark band.
```

Done when the pass is named, each change is listed as was → now, what you looked at to verify is
stated, anything removed or unverified is listed, and the work stayed inside the named thing.

## Go deeper

Use these. Open the one or two references below that fit the pass you named, before you change
anything, and say in the report which you used. In a large file, find the heading you need and read that section, not the whole file.
Take structure and states from the library. Take every color, font and size from the project, or
from the subject when the project has none.

| Reference | What is in it | Open it when |
|---|---|---|
| [Direction moves](library/methods/direction-moves.md) | What bolder, quieter and simpler mean as concrete moves; steering toward a named look | A direction pass |
| [Polish checklist](library/methods/polish-checklist.md) | Alignment, rhythm, hierarchy, consistency, optical details | A polish pass |
| [Hardening method](library/methods/hardening-method.md) | The harden workflow, acceptance criteria per category, the report, the pitfalls | A harden pass |
| [Hardening patterns](library/design-ui/hardening-patterns.md) | Overflow, long text, RTL, i18n, error recovery, with code | A harden pass needs the fix for a specific case |
| [Copy and clarity](library/methods/copy-and-clarity.md) | Which text to fix first, five clarity tests, rewrite tables | A wording pass across a whole screen or flow |
| [UX writing](library/design-ui/ux-writing.md) | Errors, CTAs, empty states, loading, success | A wording pass needs a template for one kind of text |
| [Accessibility guide](library/design-ui/accessibility-guide.md) | Focus, keyboard, ARIA roles, contrast pairs | A polish or harden pass touches interactive controls or contrast |
| [Micro-interactions](library/design-ui/micro-interactions.md) | Hover, scroll, loading and feedback animations | The page feels dead and motion is the fix |
| [Animation patterns](library/design-ui/animation-patterns.md) | Timing bands, reduced motion | Tuning motion that is already there |
| [Aesthetic directions](library/design-ui/aesthetic-directions.md) | A vocabulary of looks | The user names a look ("more editorial") |
| [Color theory](library/design-ui/color-theory.md) | OKLCH, tinted neutrals, 60-30-10 | The fix is in the palette |
| [Worked example: color iteration](library/design-ui/example-terminal-color-iteration.md) | Three rounds on a code-block palette, and why matching the real thing beat designing one | A color fix is not landing after two tries |
| [Worked example: color system](library/design-ui/example-terminal-color-system-analysis.md) | Diagnosing a palette whose elements blur together | Different kinds of element in one component look the same |
| [Worked example: background image](library/design-ui/example-background-image-positioning.md) | Positioning a background image so its features line up with the text | Text and a background image fight each other |
