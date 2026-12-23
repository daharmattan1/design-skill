---
description: How to review an existing page, section or component and report findings without changing anything.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
# Review

Use when the user wants a proper look at something that exists: "audit this", "critique the
hero", "what's wrong with this page". A review produces findings. It edits nothing.

## 1. Set the scope

Name the target (page, section, component, which widths) and the lenses. Use only the lenses the
request calls for:

| Lens | The question |
|---|---|
| **works** | Is anything broken, overflowing, inaccessible or missing a state (empty, loading, error)? |
| **clear** | Can a visitor tell what this is, what matters most and what to do next? |
| **fits** | Does it match the project's rules, or with none, its own look and the stated goal? |
| **generic** | Does it read as machine-made, or as any other page in its category? |
| **wording** | Do labels, errors and empty states say what happens and what to do? |

"Audit" means all five, with every check listed. "Critique" means clear, fits and generic. A
narrower ask ("is the form accessible?") gets the one lens it names.

## 2. Read and look before judging

For a full review, pick one or two references from "Go deeper" at the end of this file for the
lenses in scope, and name them in the report.

- The target's source, and its token config if there is one.
- The project's rules for what you are touching. With none, read the page's own implied system:
  its palette, type sizes, spacing steps and depth (shadows, borders, layers). Judge the page
  against that system and the stated goal, not against your taste, and say so in the report.
- The rendered page at 375 and 1440 wide if you can get it (a screenshot, a browser,
  or the skill's capture script, see the router). Zoom into any component a finding will name.
- For a whole page, or one with columns or cards, the widths in between too (820, 1024, 1280, 1920).
  Clipped cards and collided headings often show only there.
- For works and wording, the states: trigger empty, loading and error if the page runs; read the
  code for them if it does not.

Read [checks.md](checks.md) by section when a lens needs it: states and edge cases (works),
interface wording (wording), machine-made tells (generic), the accessibility numbers (works).
When reviewing UI code, check it against
[the Vercel guidelines](vendor/vercel-web-interface-guidelines/AGENTS.md) and report those hits
with `file:line`, in the finding format below.

## 3. Whole-page questions

Ask these after the detail pass. They catch what checklists miss.

- What does the eye land on first? Is that the thing that matters most, or do several things
  compete at the same weight?
- Swap the headline onto a competitor's page. Would anyone notice?
- Would anyone remember this tomorrow? Is there one thing they would describe to a friend?
- On a marketing page, push on impact and memory. On product UI, push on clarity and task
  speed; following a convention there is usually right.
- If the story has changed (new audience, new framing) but the sections are the old containers
  with new words, say so. A new story usually needs new containers, not new copy in old boxes.

## 4. Write the findings

Each finding has:

- **Where**: an element by its visible text, a `file:line`, or a region of the screenshot.
- **What**: what is wrong, in one or two sentences.
- **Why it matters**: the effect on a visitor, not on a rule.
- **Fix**: the change that would solve it, concrete enough to apply.
- **Severity**: **blocks use** (someone cannot read, reach or complete something), **hurts**
  (trust, clarity or fit suffers), or **polish**.

Order findings most important first. Group by severity, not by lens.

```
1. [blocks use] "Start trial" button, pricing.tsx:88
   Text is #9CA3AF on white, about 2.5:1. Visitors with low vision cannot read the main action.
   Fix: use the project's body-text colour token for the label.
```

Then **Checks run**: every check you did, each marked **seen** (in rendered pixels),
**inferred from source**, or **not checked** with what would check it. Something you could not
test is "not checked", never a failure. A clean lens is reported as clean, with the checks that
show it. Zero findings is a valid result. Never invent one to look thorough.

A page that renders, passes its checks and has all its text present has not been shown to look good.
If you give a score, say it is yours; it is not the owner's approval. When a fix is to simplify or
cut, name what the visitor would lose, so the owner can weigh it.

Open the report with one line on what you judged from: rendered at which widths, or "judged from
source, not rendered", and which rules you read (or "none: judged against the page's own system").

## 5. End

Close with at most three lines on what to do next, then offer to make the top changes (that is
[improve.md](improve.md)). Do not give a verdict that approves shipping: that is the ship check
in the skill's main file. Do not fix during a review, and do not propose a new design direction
unless the user asked for one.

Done when every lens in scope has findings or a clean result, every finding has all five parts,
and the checks list shows what was seen, inferred and not checked.

## Go deeper

Use these. For a full review, open the one or two references below that fit the lenses in scope,
and say in the report which you used. In a large file, find the heading you need and read that section, not the whole file. A reference gives
you what to check; the page and the project's own rules decide what counts as a finding.

| Reference | What is in it | Open it when |
|---|---|---|
| [Review rubrics](library/methods/review-rubrics.md) | The audit dimensions and severity tiers, the critique dimensions with scoring anchors, a heuristic review, report structures | The user asks for a full audit or a scored critique |
| [Fatal flaws](library/design-ui/fatal_flaws.md) | Failures that sink a page, with before and after | Checking a page before it goes out |
| [AI slop test](library/design-ui/ai-slop-test.md) | The full list of machine-made tells and the current default looks | The complaint is "it looks generic" or "it looks AI" |
| [Accessibility guide](library/design-ui/accessibility-guide.md) | WCAG 2.2 checks and ARIA patterns | Reviewing forms, navigation or anything interactive |
| [UX writing](library/design-ui/ux-writing.md) | Rules and templates for errors, buttons, labels, empty and loading text | The wording lens is in scope and the copy needs concrete rewrites |
| [Validation protocol](library/design-ui/validation_protocol.md) | A design, validate, analyze, refine loop | Several rounds of review on the same page |
| [Usability heuristics](library/ux/usability-heuristics.md) | Nielsen's ten, with what to look for | Reviewing a flow or an app screen |
