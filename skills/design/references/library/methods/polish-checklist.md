---
description: The full polish pass for a page that works but looks unfinished, covering visual refinement, type, spacing, interaction states, micro-interactions, content and quick edge cases, plus completion criteria.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->

# Polish checklist

Depth for the polish pass in [improve.md](../../improve.md), opened when a page works and needs
finishing. improve.md's loop and report still govern; this file is the full list of what to look
at.

Polish refines. It does not change layout, structure or purpose, and it does not add features. A
section or asset the owner already approved is kept exactly as it is: port it literally, never
re-derive or "improve" it into drift.

**About the numbers below.** Where a number appears (a ratio, a grid, a duration, an opacity), it
applies only when the project has no rule of its own. The project's scale, tokens and existing
values always win.

---

## Polish works best when

These are not gates. If one is missing, say so and polish anyway, or offer the better pass first.

- Nothing in the page blocks use. If something does, a review or a harden pass comes first.
- Loading, error, empty and success states exist.
- A phone layout exists.
- The functionality is complete: polish is the final layer only.

If the page feels generic, a critique first may help more ([review-rubrics.md](review-rubrics.md)).
Polishing a boring design produces a polished boring design.

## How to look

```
ZOOM IN → ZOOM OUT → DEVICE CHECK
```

1. **Zoom in.** Component by component at 100%: spacing and type.
2. **Zoom out.** The whole page: hierarchy, flow and balance.
3. **Device check.** 375 and 1440 wide. Do issues appear at either?

---

Work through all seven areas. The combined effect of all seven is what reads as polished.

## 1. Visual refinement

- [ ] No framework default colours (`blue-500`, `gray-200` and the like) left as generic choices.
- [ ] Colour proportion is deliberate. With no project rule, a 60-30-10 split (dominant ground,
      secondary surfaces, accent) is a useful check. See [color-theory.md](../design-ui/color-theory.md).
- [ ] The machine-made tells in [checks.md](../../checks.md#machine-made-tells) are absent unless
      chosen.
- [ ] Surfaces that feel unintentionally flat get texture or depth, in the project's own way of
      giving depth.
- [ ] Shadows and elevation follow an intentional order.

## 2. Type hierarchy

- [ ] The headline-to-body contrast is dramatic. With no project scale, a headline at three times
      body size or more.
- [ ] Weights are used with purpose: the full range the page needs, not only bold and regular.
- [ ] Line height and letter spacing match the aesthetic direction.
- [ ] Body line length is around 55 to 75 characters.
- [ ] Headings have editorial presence: not just bigger body text.

## 3. Spacing precision

- [ ] Every spacing value sits on the project's scale. With no scale of its own, a 4px grid
      (off-grid values such as 18px or 22px are the ones to fix).
- [ ] Spacing has contrast: tight and generous areas, not one even gap everywhere.
- [ ] Vertical rhythm is consistent within a section.
- [ ] Padding asymmetry, where present, creates flow, not randomness.

## 4. Interaction states

- [ ] **Hover:** subtle but visible on everything clickable.
- [ ] **Focus:** a visible ring or equivalent on every interactive element, meeting 3:1 against
      its surroundings.
- [ ] **Active or pressed:** buttons respond to the press (with no project style, a slight scale
      such as 0.95 or a darker fill).
- [ ] **Disabled:** with no project style, around 60% opacity, `cursor: not-allowed`, not
      clickable.

## 5. Micro-interactions

Patterns and timing: [micro-interactions.md](../design-ui/micro-interactions.md) and
[animation-patterns.md](../design-ui/animation-patterns.md).

- [ ] Button press feedback (with no project timing, around 100 to 150ms).
- [ ] Input focus transition (a colour shift on the border).
- [ ] Success and error feedback animation.
- [ ] Icon or chevron rotation where it applies.
- [ ] Restraint: a few micro-interactions per page, not dozens. More reads as slop.

## 6. Content

- [ ] Headlines are active and specific ("Book a taster session" rather than "Our solution").
- [ ] Buttons use specific verbs, not "Submit" or "Click here".
- [ ] Empty states guide and teach, not "Nothing here".
- [ ] Errors are specific and actionable.

Rules and examples: [ux-writing.md](../design-ui/ux-writing.md),
[copy-and-clarity.md](copy-and-clarity.md).

## 7. Edge cases (quick)

- [ ] Long strings truncate cleanly: names, emails, descriptions.
- [ ] A list or grid with a single item.
- [ ] Missing images fall back (avatar, card image).

---

## Report each fix

Use improve.md's report. For each item, in the project's own terms (its classes or tokens,
Tailwind, CSS variables, whatever it uses):

```
[Area]: [issue]
Was: [current code or state]
Now: [the fixed code]
Why: [one sentence on why this is more polished]
```

## Completion criteria

A polish pass is complete when:

- [ ] All seven areas were reviewed.
- [ ] Nothing in [fatal_flaws.md](../design-ui/fatal_flaws.md) was introduced by the changes.
- [ ] The page passes the quick check in [ai-slop-test.md](../design-ui/ai-slop-test.md).
- [ ] Interaction states exist for every interactive element.
- [ ] The type hierarchy is clear at a glance.
- [ ] The page was looked at after the changes, rendered at 375 and 1440, or the report says it was
      judged from source.
- [ ] Anything that could not be verified (a screenshot, an interaction) is listed as not verified,
      never assumed to pass.

A polish pass can legitimately find little to fix. Report that plainly with what you checked.

## Pitfalls

- Polishing before the page works: wasted effort.
- Redesigning during polish: layout, structure and purpose stay as they are.
- Polishing in isolation: always check a change in the context of the whole page.
- Over-polishing: three micro-interactions per page, not thirty.
- Adding features: polish is not a scope expansion.
