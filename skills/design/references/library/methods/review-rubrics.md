---
description: Rubrics for a full design audit, a scored critique and a usability heuristic review, with what to check under each dimension, scoring anchors, severity tiers and report structures.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->

# Review rubrics

Depth for [review.md](../../review.md), opened when the user asks for a full audit, a scored
critique or a heuristic review. The procedure (scope, looking, the finding format, how it ends)
stays in review.md; this file only supplies what to check and how to grade it.

**What a score is for.** A score orders findings and shows where a page is weak. It never approves
a page, it is never a ship verdict, and no dimension has to score low. A dimension with nothing
wrong is reported clean, with the checks that show it. A high score needs evidence just as a low
one does: name the element that earns it.

---

## 1. Full audit: six dimensions

An audit asks "is anything broken or below standard?" Dimensions 1, 3, 4 and 5 map to review.md's
**works** lens, 2 to **generic**, and 6 to **fits**. The **clear** and **wording** lenses are covered
by the critique in section 2 and by [checks.md](../../checks.md#interface-wording). In a full audit
cover all six; each catches failures the others miss. A dimension that could not be tested is "not checked". A
dimension with nothing wrong is reported clean.

### 1. Accessibility

- Text contrast: 4.5:1 for body text; 3:1 for large text (18pt / 24px regular, or 14pt / about
  18.7px bold).
- Keyboard path: is the tab order logical?
- Focus indicators visible (`focus-visible:ring-2` or equivalent).
- Touch targets: at least 24×24px (WCAG 2.2 AA); aim for 44×44px on phones.
- Alternative text on images.
- Form labels on every input.
- Roles on custom interactive components.

When unsure of a severity on accessibility, check the WCAG 2.2 AA success criterion rather than
judging it alone. Depth: [accessibility-guide.md](../design-ui/accessibility-guide.md) and
[checks.md](../../checks.md#accessibility-numbers).

### 2. Machine-made look

Run the tells in [checks.md](../../checks.md#machine-made-tells). Open the matching part of
[ai-slop-test.md](../design-ui/ai-slop-test.md) only when a generic look is the main complaint. The tells: purple gradients, gradient
text, glassmorphism, nested cards, hero metric boxes, cyan on dark, rounded rectangle plus drop
shadow, bouncy animations, one generic sans as the only typeface (when the project has no type
rule of its own), 100% saturation, everything centred.

A tell is a finding only when the subject or the project did not ask for it. A project whose own
rules name Inter, or whose brand is a near-black ground with one bright accent, is following its
rules, not defaulting.

### 3. Performance (as it shows in the design)

- Images: a suitable format (WebP or AVIF), lazy loading, responsive `srcset`.
- Fonts: a subset loaded, `font-display: swap`. How many typefaces is the project's call; when it
  has no rule, more than two is worth a note.
- Animation: only `transform` and `opacity`; no layout-triggering properties.
- Heavy components: lists over about 50 items virtualised; no blocking renders.

Code-level detail (hydration, bundle, waterfalls) is in
[the Vercel guidelines](../../vendor/vercel-web-interface-guidelines/AGENTS.md).

### 4. Responsive

- A phone layout (375 wide) is explicitly defined.
- Touch targets meet the size requirement.
- No sideways scroll at any width.
- Multi-column layouts stack correctly on small screens.
- Forms and dialogs tested in landscape on a phone.

### 5. States

- Loading for every async action.
- Error with a recovery path for every failure mode.
- Empty with guidance for every collection or list.
- Disabled for actions that are conditionally unavailable.
- Hover and focus on every interactive element.

The full list of states and edge cases: [checks.md](../../checks.md#states-and-edge-cases).

### 6. Design system fit

- Colours are consistent with the project's palette.
- Type uses the project's scale, not arbitrary sizes.
- Spacing follows the project's steps (with no written scale, a 4px grid is the usual check).
- Components reuse existing patterns, not invented variants.

With no written rules, say so and judge against the page's own implied system.

### Audit severity tiers

Findings are labelled with review.md's three severities. The four audit tiers below are the
calibration: what tends to land where.

| Audit tier | review.md label | Meaning | Examples |
|---|---|---|---|
| Critical | blocks use | Ships broken or unusable | Missing error states; accessibility violations; broken layout |
| High | hurts | Damages trust or the page's goal | Machine-made tells nobody chose; no phone layout; missing loading states |
| Medium | hurts or polish | Quality degraded | Inconsistent spacing; minor contrast issues; too much animation |
| Low | polish | A polish opportunity | Minor type refinements; hover state improvements |

### Audit workflow

```
SCAN → CATEGORISE → PRIORITISE → REPORT
```

1. **Scan** each dimension in turn.
2. **Categorise** each finding by dimension and severity.
3. **Prioritise**: blocks use, then hurts, then polish.
4. **Report** in the structure below.

### Audit report structure

```
## Design audit: <target>
Judged from: rendered at 375 and 1440 / judged from source, not rendered
Rules read: <files> / none: judged against the page's own system
Scope: <full page / component / widths>

### Summary
- Blocks use: N    Hurts: N    Polish: N

### Findings (most important first)
1. [blocks use] <Where: element text or file:line>
   <What is wrong.> <Its impact on people.>
   Fix: <brief direction>
   Dimension: <accessibility / ...>

### Checks run
| Dimension | Check | Result |
|---|---|---|
| <dimension> | <the specific check performed> | <seen / inferred from source / not checked: why> |
```

There is no ship verdict in an audit. A clean dimension is listed as clean in the checks table.

### Audit pitfalls

- **Fixing during the audit.** Audit and fix are separate passes; mixing them leaves the audit
  incomplete.
- **Redesigning.** An audit finds problems; it does not propose a new design direction.
- **Skipping dimensions.** Each one catches failures the others miss.
- **Judging accessibility severity alone.** When unsure, check the WCAG 2.2 AA success criterion.
- **Padding the report.** A dimension with nothing wrong is reported clean, with the checks that
  show it. Zero findings is a valid result; never invent one to look thorough.

### After an audit: which pass fits which findings

| Findings | Next pass (in [improve.md](../../improve.md)) |
|---|---|
| Any blocking finding | Harden, then polish |
| Machine-made look | A critique (below), then a direction pass |
| Missing states | Build the missing states before shipping |
| Responsive | Harden, for layout resilience |
| Only medium and low | A critique for the look, then polish |

---

## 2. Scored critique: five dimensions

A critique asks "does this feel right?" rather than "is this correct?". An audit catches broken; a
critique catches forgettable. It maps onto review.md's **clear**, **fits** and **generic** lenses.

Score each dimension 1 to 5 and cite the visible element that sets the score. Never score
without pointing at something in the page or screenshot.

Judge brand fit against the project's written rules if they exist (its `DESIGN.md` Overview
usually holds who it is for, how it should feel and what it must not be mistaken for). With none,
judge against the page's own look and the stated goal, and say so in the report.

### 1. Hierarchy and clarity (lens: clear)

Questions:
- Can you name the single most important element within two seconds?
- Is there a scanning path that leads the eye in a sensible order?
- Does the hierarchy serve the page's goal or fight it?
- Is there one dominant element, or does everything compete at the same weight?

| Score | Anchor |
|---|---|
| 1 Muddy | No clear entry point; everything at equal weight; the eye wanders |
| 2 | An entry point exists but secondary elements compete with it |
| 3 Clear | Hierarchy works; the scanning path is logical |
| 4 | A strong visual story with deliberate contrast between levels |
| 5 Commanding | The hierarchy is strong enough to guide what people do, not only where they look |

### 2. Emotional resonance (lens: fits)

Questions:
- What feeling does the page give in the first three seconds?
- Is that the feeling the project intends (from its rules, its subject, or the user's words)?
- Does it create trust, curiosity, desire or calm, or nothing at all?
- Does the tone shift appropriately as you scroll, or stay flat?

| Score | Anchor |
|---|---|
| 1 Flat | No response at all; template energy |
| 2 | Vaguely professional and forgettable |
| 3 Present | A deliberate mood that matches what the category expects |
| 4 | The response is specific and matches the project's intent |
| 5 Visceral | An immediate reaction (trust, intrigue, desire) that could not be faked |

### 3. Brand fit (lens: fits)

Questions:
- Could this belong to any company, or only to this one?
- Do the choices express the project's character, or only its colour palette?
- Does the typography feel chosen by someone, or taken from a template?
- Swap the logo for a competitor's: would anyone notice?

| Score | Anchor |
|---|---|
| 1 Generic | The logo-swap test fails completely; it could be anyone's page |
| 2 | Brand colours are present but the personality is absent |
| 3 On-brand | Recognisable as this brand through its design choices |
| 4 | The choices actively express the brand's personality |
| 5 Distinctive | The design is the brand: recognisable without the logo |

### 4. Memorability (lens: generic)

Questions:
- Would someone remember this page tomorrow?
- Is there one element someone would describe to a friend?
- Does it break at least one expected pattern of its category, or follow all of them?
- Look for five seconds, then look away: what do you still see?

| Score | Anchor |
|---|---|
| 1 Forgettable | Nothing sticks; identical to every other page in the category |
| 2 | Competent, nothing to talk about |
| 3 Competent | Meets expectations well; one element stands out slightly |
| 4 | A clear memorable element you would describe to someone |
| 5 Unforgettable | Breaks a convention in a way that reinforces the brand |

### 5. Made by someone, not by default (lens: generic)

Run the 30-second scan in [ai-slop-test.md](../design-ui/ai-slop-test.md) and the tells in
[checks.md](../../checks.md#machine-made-tells).

Questions:
- Are any of the default tells present without the subject or the project asking for them?
- Do the choices look made on purpose, or like safe defaults?
- Are there signs of "what a generator thinks good design looks like"?

| Score | Anchor |
|---|---|
| 1 Obviously generated | Several unchosen tells; reads as a template |
| 2 | One or two tells; a generally generic feel |
| 3 Could be either | No tells, but no visible evidence of choices either |
| 4 | Intentional choices are visible: type pairings, asymmetry, texture |
| 5 Clearly crafted | Every choice looks deliberate; nothing reads as a default |

### Reading the profile

The total out of 25 is not a verdict. Read the shape instead:

| Profile | What it usually means | Next step to offer |
|---|---|---|
| Even and high | The page is in good shape on these lenses | Polish |
| One or two dimensions clearly lower | Flat dimensions | A direction pass aimed at those dimensions ([direction-moves.md](direction-moves.md)) |
| Low across several dimensions | The creative direction needs work | A direction pass with a significant shift |
| Low almost everywhere | A fundamental rethink | Back to [make.md](../../make.md) with clearer brand context |

### Critique report structure

```
## Design critique: <target>
Judged from: rendered at 375 and 1440 / judged from source, not rendered
Brand context: <rules read> / none: judged against the page's own look and stated goal

### Scores
| Dimension | Score | Evidence |
|---|---|---|
| Hierarchy and clarity | /5 | <the specific element> |
| Emotional resonance | /5 | <the specific observation> |
| Brand fit | /5 | <what makes it on or off brand> |
| Memorability | /5 | <the memorable element, or its absence> |
| Made by someone | /5 | <tells found, or evidence of choices> |
(The scores order the findings below. They do not approve the page.)

### Design story
One paragraph describing the page to someone who has not seen it: what it communicates, what it
makes you feel, where it lands and where it goes flat.

### Strongest dimension
What is working, and must survive any change.

### Weakest dimension
The specific elements that pull it down, as findings in review.md's format.

### Suggested direction
If a direction pass: which way (bolder, quieter, simpler, toward a named direction) and why.
If polish: which areas. If a rethink: which fundamental choice would have to change.
```

Say uncomfortable observations plainly; a critique that avoids them is no use. Do not invent one
to look thorough.

### Critique pitfalls

- **Confusing it with an audit.** An audit asks "is it broken?"; a critique asks "is it
  forgettable?". Different questions, different reports.
- **Fixing during the critique.** Assess only; a direction pass or polish makes the changes.
- **Critiquing without context.** Read the project's rules, or the stated goal and audience,
  first; a critique with no context produces generic advice. With none available, say so.
- **Scoring without evidence.** Every score points at a visible element, high scores included.
- **Softening what you see.** If something is weak, say so plainly. If nothing is weak, say that
  too; a strong page is a valid result.

---

## 3. Usability heuristic review

For "review the flow", "heuristic evaluation" or a usability pass on an interactive product. After
Jakob Nielsen's ten usability heuristics (nngroup.com). It maps onto review.md's **works**,
**clear** and **wording** lenses.

| # | Heuristic | Key question |
|---|---|---|
| 1 | Visibility of system status | Does the person know what is happening after every action? |
| 2 | Match with the real world | Would a newcomer understand the words and order? |
| 3 | User control and freedom | Can they undo, cancel and leave? |
| 4 | Consistency and standards | Does the same thing work and read the same way everywhere? |
| 5 | Error prevention | Does the design stop mistakes before they happen? |
| 6 | Recognition over recall | Are options visible, or must people remember them? |
| 7 | Flexibility and efficiency | Can frequent users go faster? |
| 8 | Aesthetic and minimalist design | Does every element earn its place? |
| 9 | Help with errors | Can people understand and fix an error easily? |
| 10 | Help and documentation | Is help available where the task is? |

Which heuristics weigh most depends on the product:

| Product | Heuristics that usually matter most |
|---|---|
| Data-heavy work tool | 7 Flexibility, 6 Recognition |
| Consumer app | 3 User control, 8 Minimalist design |
| Developer tool | 7 Flexibility, 10 Help |
| Online shop | 5 Error prevention, 1 Status |

### Heuristic severity

| Rating | Meaning | review.md label |
|---|---|---|
| 0 | Not a usability problem | (no finding) |
| 1 | Cosmetic; fix if time allows | polish |
| 2 | Minor; schedule it | polish or hurts |
| 3 | Major; fix before release | hurts |
| 4 | Catastrophic; stop and fix | blocks use |

### Heuristic report structure

```
## Heuristic review: <flow or feature>
Judged from: <running product / prototype / screenshots / source>

| Severity | Count |
|---|---|
| 4 | N |
| 3 | N |
| 2 | N |
| 1 | N |

1. [3, hurts] <Screen > component>
   Heuristic: 1 Visibility of system status
   <What happens, and its effect on the person.>
   Fix: <concrete change>
```

All ten heuristics are covered in a full heuristic review; a heuristic with no problems is
reported clean.
