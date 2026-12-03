---
description: The directions for changing a design's feel (bolder, quieter, simpler or toward a named direction), kept inside the project's tokens and checked afterwards.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->

# Direction moves

Depth for the direction pass in [improve.md](../../improve.md), opened when a page needs its feel
changed rather than its faults fixed. improve.md's loop (look, name the pass and what survives,
change, look again, report) and its limit on changes per pass still govern; this file holds the
directions and how to apply them.

A direction pass changes a design's character, intensity or personality along one axis. It does
not fix accessibility or broken layouts; note those for a review or a harden pass.

---

## Before you change anything

1. **Place the current state in one sentence.** "Currently reads as [description]."
2. **Place it on the axis.** For bolder, for example: timid to bold. Where does it sit?
3. **Name the single biggest thing holding it back** from the target.
4. **Name two or three things that work** and must survive. If a move would damage one, skip it.

If a critique already exists, start from it; this quick placement stands in for one when it does
not ([review-rubrics.md](review-rubrics.md#2-scored-critique-five-dimensions)).

---

## Bolder

Push a conservative design toward impact and confidence.

**Increase:** contrast between elements; the scale difference between heading and body; dramatic
white space (more generous around key elements); typographic weight and presence; colour
saturation on accent elements.

**Decrease:** visual clutter that dilutes impact; tentative "safe" medium sizes; uniform spacing
that creates monotony; competing focal points (pick one and amplify it).

**Technique.** Find the strongest element. Make it about twice as strong. Remove the elements
competing with it. The page should have a heartbeat: one dominant pulse.

## Quieter

Pull back overselling and visual aggression; increase sophistication.

**Increase:** breathing room between elements; typographic refinement (weight variation,
tracking); content density where appropriate; restraint and intentional silence.

**Decrease:** decoration that does not earn its place; how often and how much things animate;
colour variety (narrow the palette); hyperbole in the copy; visual noise (gradients, overlays,
effects).

**Technique.** Remove the loudest element. Look again: did the page improve? Repeat until
removing anything more would hurt understanding. What remains is signal.

## Simpler

Ruthless subtraction to what the page needs. (Older notes call this "distill".)

**Core question for every element:** "If I remove this, does the page still do its job?"

**Keep:** the main action; the core claim; the one proof point that creates the most trust;
navigation people actually use.

**Remove:** decorative sections that do not move the page's goal; repeated proof; secondary
actions that dilute the main one; filler ("our values", generic team photos); sections that exist
only because "a page should have X sections".

**Yardstick:** a simpler pass often ends with roughly half the visual elements and the same or a
clearer goal. That is a yardstick, not a quota. If the simpler version feels empty, the original
was hiding a weak core claim behind visual volume.

**Simplify presentation, not content.** If the core message disappears, you cut too deep.

---

## Toward a named direction

For "more editorial", "more brutalist" and the like. Vocabulary for named directions and their
traits: [aesthetic-directions.md](../design-ui/aesthetic-directions.md).

1. **Load the target's traits:** type, colour, layout, motion.
2. **Map the current design's choices** against the target's conventions.
3. **Pick the highest-impact changes** that shift toward it, within the per-pass limit in
   improve.md.
4. **Apply inside the project's tokens** (below). Do not break the token system to chase a look.

---

## Staying inside the project's tokens

A direction pass moves within the system, not around it:

- **Colours:** only from the project's palette or tokens.
- **Type:** only sizes and weights on the project's scale.
- **Spacing:** only the project's steps.

When the system blocks the direction (for example, it cannot go bolder because the palette is
muted), say so as a finding rather than inventing new colours, sizes or spacing values. The system
may need updating ([design-system-extraction.md](design-system-extraction.md)), but a direction
pass is not the place to do it. If the project has no written brand context, note the gap:
steering without it risks generic results.

### Recording each change

Each change in the report names:

- **Element:** which section or component.
- **Was:** the classes, tokens or a short visual description.
- **Now:** the new classes or tokens, in the project's own terms (Tailwind, CSS variables,
  whatever it uses).
- **Why:** one sentence on how it moves toward the direction.

---

## Checking a direction pass did not break anything

After the changes, look again at 375 and 1440 if you can, and compare before and after for at
least the most important change. Then check:

| Check | What to look for |
|---|---|
| The target moved | Describe what changed in concrete visual terms (before -> after) using the dimension's criteria in [review-rubrics.md](review-rubrics.md#2-scored-critique-five-dimensions); skip numeric scores unless the user asked for a scored critique |
| Nothing else got worse | Name any other dimension that dropped |
| What had to survive survived | The two or three things you named at the start are intact |
| Fatal flaws | Nothing in [fatal_flaws.md](../design-ui/fatal_flaws.md) was introduced |

## Diagrams and data visuals

When the target is a diagram, infographic or data story, a direction pass may only change how it
looks. If the change would alter what it means (its hierarchy, its relationships, its metaphor),
settle the meaning first with [diagrams.md](../../diagrams.md), then restyle.

## Pitfalls

- Steering without knowing the brand produces generic results.
- Mixing a direction pass with a review in one pass weakens both. Note technical problems such as
  accessibility faults or broken layouts for a review; do not fix them here.
- Changing everything at once produces an incoherent page. Make one coherent shift, look, then
  steer again in a later pass if needed.
- Breaking the design system: tokens are constraints, not obstacles.
- Steering toward "good" instead of something specific. "Make it better" is not a direction;
  "bolder with more typographic contrast" is.
- Confusing simpler with deleting content.
