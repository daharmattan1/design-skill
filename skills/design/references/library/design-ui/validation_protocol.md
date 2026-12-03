---
description: A step-by-step loop for designing, validating, scoring and refining a UI design, with a layout-reconception check for redesigns and copyable validation templates that mark items pass or fail.
---
<!-- The personality directions draw on Dammyjay93/interface-design (https://github.com/Dammyjay93/interface-design), Copyright (c) 2026 Damola Akinleye, MIT. Modified. See NOTICE.md. -->
# Design Validation Protocol

A systematic loop for reviewing, iterating on and validating UI designs. Adapted from the author's
own prompt-review loop.

This is depth for page-sized work. For a quick look or a one-line request, the router in
[../../make.md](../../make.md) and [../../review.md](../../review.md) is enough. A review produces
findings, not edits; an item that could not be tested is "not checked", never "failed"; and a
clean result is allowed.

---

## The Loop

```
1. PIN → What exists, what the page is for, who it is for, what proof it has
        ↓
2. SHAPE → Compare low-fidelity layouts, including what mobile shows
        ↓
3. SELECT → The user picks a direction (or you recommend one and say so)
        ↓
4. DESIGN → Produce one polished direction
        ↓
5. VALIDATE → Fatal flaws + rendered check + the user's judgement
        ↓
6. REFINE → Targeted improvements, then re-validate
```

---

## Phase 1: Design

### Before Starting

1. **Pin what you are working from:** the user's words, the project's design rules if any, its
   token config, the existing pages closest to the target, and whether you may edit the source.
   Say in one line what you found.
2. **Check the nearest archetype (optional),** after the subject has spoken: compare its needs
   against [Design Archetypes](design_archetypes.md) to catch missing regions or anti-patterns,
   without adopting its look or letting it pick the structure.
3. **Gather requirements from evidence** (the brief, the existing page, the content):
   - What is the primary goal?
   - Who is the audience?
   - What content needs to be shown?
   - What brand constraints exist?
4. **Optionally name a design personality** as diagnostic vocabulary, only after the subject
   and evidence have set the direction and only when the project has no look of its own to
   follow. It is shorthand for a direction already chosen, not a menu to pick from:
   - Precision (developer tools)
   - Warmth (consumer apps)
   - Sophistication (enterprise/finance)
   - Boldness (dashboards/data)
   - Function (utilities/admin)
   - Expression (creative/portfolio)


### Layout Reconception Check (for Redesigns)

**When the story, framing or audience has changed from the prior version, the layout usually needs
to change too.** Iterating within the same component structure while swapping words rarely
works. A redesign of that kind means new structure that matches the new information architecture,
not new words in old containers.

**Ask before touching code:**

1. Has the positioning or framing changed? (For example, an app that described itself as "Team
   Chat Software" now leads with "Async Updates for Remote Teams".)
2. Has the audience changed? (For example, from technical administrators to non-technical team
   leads.)
3. Did the user provide an interview, brief or reframe that contradicts the current layout's
   assumptions?

**If yes to any:** start from the new story, not the prior component skeleton. Before polished
HTML or CSS, sketch two structurally different desktop layouts (ASCII is fine) and say what each
shows first on mobile. For each, note relative space, the dominant element, where proof sits,
the background treatment, what moves and how it ends, and any clash with neighbouring pages. Let
the user choose, or recommend one and say you did.

**If no to all:** incremental iteration on the existing layout is fine, though an important new
section still benefits from two low-fidelity options before high fidelity.

**Common failure:** keeping the same proof strip, table and testimonial skeleton across several
versions while only swapping words. The layout is the information architecture: when the story
changes, the containers usually change too. New stories often need new visual forms (diagrams,
timelines, card grids, flows), not new text in old boxes.

Going to high fidelity too early is one common failure, not the only one. This check does not
replace getting the copy right, real proof, mobile meaning, or the user's judgement.

### During Design

Follow the archetype's structure, restyled to the project. Reference:
- [Section Patterns](section-patterns.md) for section variations
- [Page Templates](page-templates.md) for complete layouts
- [Component Library](component-library.md) for individual components

---

## Phase 2: Validate (Fatal Flaws Check)

### Fatal Flaws Check

Mark each **pass**, **fail** or **not checked**:

| Check | Result |
|-------|-------|
| **Text contrast at least 4.5:1** for body text (3:1 for large text: at least 24px, or about 18.7px bold) | |
| **Touch targets large enough** on mobile (24×24px WCAG 2.2 AA minimum; 44×44px recommended) | |
| **Focus states visible** for interactive elements | |
| **Loading state defined** for async actions | |
| **Error state defined** for failures | |
| **Empty state defined** where applicable | |
| **Mobile layout exists** (not desktop-only) | |
| **Mobile keeps the meaning** (labels, sequence, proof, interaction) | |
| **Motion has a purpose and an end state**, with a complete reduced-motion version | |
| **No horizontal scroll** at any breakpoint | |
| **No unexplained default-look red flags** (see [ai-slop-test.md](ai-slop-test.md)) | |

**Summary:** list every failing item and every "not checked" item with its reason. Zero failures
on checked items is a clean check, not a ship approval. Any fail is a finding to fix before
moving on.

See [Fatal Flaws](fatal_flaws.md) for detailed criteria and fixes.

---

## Phase 3: Analyze (Quality Rubric)

### Questions

| Dimension | Question |
|-----------|----------|
| **Visual Hierarchy** | Can users instantly find the primary action? Is there a clear reading path? |
| **Accessibility** | Does it meet WCAG 2.2 AA? Is everything keyboard-accessible? |
| **Consistency** | Does it follow one systematic design language throughout? |
| **Responsiveness** | Does it work at every width? Touch-friendly on mobile? |
| **Implementation-Readiness** | Is the code ready to paste, in the project's own classes or tokens (Tailwind, CSS variables, whatever it uses)? |

### Rubric

| Dimension | 0 (Missing) | 1 (Partial) | 2 (Complete) |
|-----------|-------------|-------------|--------------|
| **Visual Hierarchy** | No clear focus, everything same weight | Some structure, primary action visible | Clear flow, eye drawn to key elements |
| **Accessibility** | Fatal violations (contrast, no focus) | Minor issues, mostly compliant | WCAG 2.2 AA as far as tested, reduced motion supported |
| **Consistency** | Random spacing, colours, type | Mostly systematic, some exceptions | Design system applied throughout |
| **Responsiveness** | Desktop only | Breakpoints defined, some issues | All widths polished |
| **Implementation-Readiness** | Vague description, incomplete code | Some code, needs interpretation | Ready to paste, all states documented |

### How to Use the Scores

Score each dimension 0, 1 or 2. **The score orders findings, it does not approve the page.** A
dimension at 0 or 1 tells you where to look first; it is not a pass mark, and a builder's own
score never approves their own work. What decides readiness is the fatal-flaws check, the
rendered check and the user's judgement.

```
Visual Hierarchy:      ___/2
Accessibility:         ___/2
Consistency:           ___/2
Responsiveness:        ___/2
Implementation-Ready:  ___/2
```

---

## Phase 4: Refine

### Principles

1. **One change at a time**: isolate improvements so you can tell what worked
2. **Target the root cause**: fix the underlying issue, not the symptom
3. **Prioritise by impact**: fatal flaws first, then the weakest dimensions
4. **Preserve what works**: don't break passing elements

### Common Refinements

| Weak In | Common Fixes |
|--------------|--------------|
| **Visual Hierarchy** | More contrast between primary and secondary, more whitespace, a firmer type scale |
| **Accessibility** | Focus rings, more contrast, ARIA labels, keyboard testing |
| **Consistency** | Apply the spacing scale, unify colours to the palette, use the type scale |
| **Responsiveness** | Check at 375px, mobile-first breakpoints, larger touch targets |
| **Implementation** | Complete all states (hover, focus, loading, error), fill in missing classes |

### Refinement Log Template

```markdown
## Refinement Log: [Design Name]

### Iteration 1
**Date:** YYYY-MM-DD
**Issue:** [What was wrong]
**Change:** [What you changed]
**Result:** [What is now different, e.g. "contrast check now passes"]

### Iteration 2
**Date:** YYYY-MM-DD
**Issue:** [What was wrong]
**Change:** [What you changed]
**Result:** [What is now different]
```

---

## Phase 5: Re-Validate

### Regression Check

After changes:

1. **Re-run the fatal flaws check**: make sure fixes didn't introduce new issues
2. **Re-score the dimensions**: confirm the targeted ones moved
3. **Spot-check passing elements**: make sure they still work

### Completion Criteria

Mark each pass, fail or not checked. Hand the design over to the user once no checked fatal-flaw
item is failing, any rubric dimension at 0 has been addressed or explicitly scoped out, and every
"not checked" item is named for the user:

- [ ] Fatal flaws check: every checked item passes
- [ ] Any rubric dimension at 0 addressed or reported to the user
- [ ] All states documented (default, hover, focus, loading, error, empty)
- [ ] Responsive behaviour checked at 375px, 768px and 1280px
- [ ] Mobile and reduced-motion versions keep the meaning
- [ ] Proof on the page is real (no invented testimonials, metrics or results), and the page does not clash with its neighbours
- [ ] It is clear what evidence each check rests on: source, a static render, a live page, or the user's own judgement
- [ ] Anything still to be checked, and by whom, is named

---

## Quick Workflow

For small changes, a condensed version:

### 30-Second Check

1. **Fatal flaws?** Contrast, touch targets, mobile layout, states
2. **Primary action clear?** Can a visitor find the main action in two seconds?
3. **Code complete?** All classes or tokens specified, ready to paste?

### 2-Minute Rubric

| Dimension | Quick Test | Score |
|-----------|------------|-------|
| Hierarchy | Squint test: can you see the structure? | /2 |
| Accessibility | Tab through: is focus visible? | /2 |
| Consistency | Same spacing, colours, fonts throughout? | /2 |
| Responsive | Narrow the window to phone width: anything break? | /2 |
| Implementation | Would a developer have to ask about any class? | /2 |

The scores point at where to look; they are not a verdict.

---

## Validation Template

Copy for each design:

```markdown
## Design Validation: [Design Name]

### Context
- **Working from:** [the user's words / design rules file / token config / existing pages]
- **Archetype:** [Product Landing / Dashboard / Blog / E-Commerce / Portfolio / none]
- **Personality or direction:** [the project's own look, or Precision / Warmth / Sophistication / Boldness / Function / Expression]
- **Evidence:** [source only / static render / live page / user's judgement]
- **Selected shape:** [chosen by the user, or recommended by you and stated]

---

### Fatal Flaws Check (pass / fail / not checked)

- [ ] Text contrast at least 4.5:1 (3:1 large text)
- [ ] Touch targets large enough
- [ ] Focus states visible
- [ ] Loading state defined
- [ ] Error state defined
- [ ] Empty state defined
- [ ] Mobile layout exists
- [ ] Mobile keeps the meaning
- [ ] Motion has a purpose, an end state and a reduced-motion version
- [ ] No horizontal scroll
- [ ] No unexplained default-look red flags

**Result:** [ ] PASS / [ ] FAIL: [which items] / Not checked: [which items, why]

---

### Rubric (orders findings; does not approve)

| Dimension | Score |
|-----------|-------|
| Visual Hierarchy | /2 |
| Accessibility | /2 |
| Consistency | /2 |
| Responsiveness | /2 |
| Implementation-Ready | /2 |

---

### Findings

1. [Finding, with the element or value] → [Proposed fix]
2. [Finding, with the element or value] → [Proposed fix]

(None found is a valid result.)

---

### Final Status

- [ ] Fatal flaws: nothing failing
- [ ] All states documented
- [ ] Responsive verified
- [ ] Proof real; no clash with neighbouring pages
- [ ] Anything still unchecked is named

**Status for user decision:** [ ] No known blockers / [ ] Blockers remain: [which items] / Unchecked: [which items]
```

---

## Iteration Limits

If three iterations have not cleared the fatal flaws or moved the weak dimensions:

1. **Re-check the requirements**: is the scope too broad?
2. **Simplify the design**: remove non-essential elements
3. **Get another view**: show it to someone else
4. **Write down the limits**: what couldn't be achieved and why

Don't iterate endlessly. If you are stuck, say so and adjust the scope.

---

## Related

- [Fatal Flaws](fatal_flaws.md): detailed criteria
- [Design Archetypes](design_archetypes.md): project-type templates
- [Accessibility Guide](accessibility-guide.md): WCAG details
- [Component Library](component-library.md): reference components
