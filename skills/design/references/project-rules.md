---
description: "How to use a project's design rules, write them down from an existing site, and add decisions as they get made."
---
# Project rules: use them, write them down, add to them

Read this when the project's rules conflict with something, when the user wants their design
written down ("document our design system", "learn our look"), or when the user said yes to saving
decisions. Finding the rules is covered in `SKILL.md`; this file covers what happens next.

A project's rules are its own. They live in the project, in one file to begin with: `DESIGN.md`
at the project root, or wherever the project already keeps such a thing. If a rules file exists
under another name, add to that file. Do not start a second one.

## When rules and the request disagree

- **The user asks for something a written rule forbids.** Do what the user asked, inside the thing
  they named, and say in one line which rule it departs from. Do not change the rule. A request to
  try another direction is not a request to rewrite the project's permanent rules.
- **A rule conflicts with accessibility or with a broken result.** Name the rule and what breaks,
  propose the smallest amendment, and ask. If the owner agrees, change the rule in the file and
  date the change.
- **The rules file and the token config in code disagree.** The code is what ships. Say which
  value differs and ask which is right. Fix whichever is wrong the same day.
- **The rules are silent.** Decide, and mark the decision as yours ("my call: card padding 24px").
  It becomes a rule only if the owner accepts it and you write it down.

## Writing down a look that already exists

Use this for "write down our design system" on a project that already has styled pages. The aim is
a short file that is true, not a long one that is aspirational.

1. **Read the code first.** Collect what is actually in use: the token source (theme config, CSS
   custom properties, a tokens file), the fonts loaded, the spacing and type sizes that recur, how
   cards, buttons and inputs are built, how sections get their backgrounds, and the two or three
   components reused most. Note where the code is inconsistent; do not smooth it over.
2. **Ask only what code cannot show**, at most three questions in one message, each with your
   guess: who it is for and what it should feel like; what it must never be mistaken for; anything
   in the current site that is there by accident and should not be treated as a rule.
3. **Draft `DESIGN.md`** from `../templates/DESIGN.md`. Copy values exactly from the code. Mark each
   entry as **in use** (you found it in the code) or **decided** (the owner said so). Never record
   something you inferred as decided.
4. **List the reusable pieces** in the Components section: the path, what it is for, and "reuse,
   do not rebuild".
5. **Show the draft** and write it once the owner says go. Then offer one line for the project's
   agent instructions (`AGENTS.md`, `CLAUDE.md` or similar) naming the file, so the next session finds it.

Inconsistencies you found go in a short "Open questions" list at the end of the file, not into the
rules as if they were intended.

## Starting a rules file from nothing

Do not write rules before there is a design. Design first (`make.md`), or find the direction first
(`interview.md`). When the owner accepts a direction, the tokens and choices of that accepted
design are the first entries. Copy them exactly from what was built.

## Adding a decision

When the user accepted the one-line offer, or said "remember this":

- **A choice they accepted** (a color, a type pairing, a layout rule): add it under the matching
  section, dated, as **decided**.
- **A rule they stated** ("never center body text"): add it under Do's and Don'ts in their words.
- **A design they sent back**: add a rejected entry under Do's and Don'ts with four parts: what was
  built, what they said (their words, quoted), what replaced it, and the date. One rejected page
  does not ban every technique it used. Record a general rule only if they made one.
- **A reusable component or asset** that now exists: add it under Components.

Show the lines you are about to add, then write them. Append; do not reorganize the file. When the
rejected entries pass about forty lines, move them to `docs/design/rejected.md` and leave a link.

## Format

`../templates/DESIGN.md` follows the open `DESIGN.md` format: design tokens in YAML frontmatter,
then short prose sections. The format now also has motion and voice sections; delete either one when
you have nothing real to put in it. If the owner wants strict conformance to that format, read
`vendor/google-design-md/spec.md`. Otherwise the template is enough.

## Done when

The file contains only things found in the code or said by the owner, each marked as which; the
values match the code; the owner has seen it; and nothing was written into the skill folder.

## Go deeper

Use these when writing down or structuring a project's design rules. Open the one or two that
fit and say which you used. The project's code and the owner's decisions always outrank a
template.

| Reference | What is in it | Open it when |
|---|---|---|
| [Design system extraction](library/methods/design-system-extraction.md) | Where to look in a codebase, what to extract, the full output template | Writing down a look that already exists |
| [Design system starters](library/design-ui/design_system_starters.md) | Ways to structure tokens | The project's tokens need organizing |
| [Brand context template](library/design-ui/brand-context-template.md) | Personality and anti-references | The owner wants the brand written down as well as the tokens |
