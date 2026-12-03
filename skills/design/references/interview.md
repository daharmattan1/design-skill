---
description: How to interview a user who does not yet know what they want, and get them to something they can react to fast.
---
<!-- The either/or directions draw on Dammyjay93/interface-design (https://github.com/Dammyjay93/interface-design), Copyright (c) 2026 Damola Akinleye, MIT, and on Anthropic's frontend-design skill, Apache-2.0. Modified. See NOTICE.md. -->

# Interview

Use this when the user does not know what they want yet ("interview me", "I'm not sure what it
should look like"). The goal is something they can react to, fast, not a complete questionnaire.

## Read first, ask second

Skim the README, any existing copy, and any styles or token config. Never ask what you can read.

## How to ask

- One question at a time. (This file overrides the router's "up to three in one message".)
- Every question carries your guess, and is a concrete either/or or a pick-one: "Calm or loud? I'd
  guess calm, since it's a clinic." Never an open "tell me about your brand".
- Never ask for hex values, font names or tokens. Translate their answers into those yourself.
- At most seven questions in total. Asking for a reaction to something you showed does not count.
- If an answer already covers a later question, skip that question.

## The questions, most valuable first

1. What it is and who it is for. Skip if you could read it.
2. What a visitor should do or believe after one minute on the page.
3. Two or three things whose look they like (sites, products, objects, places), and one they would
   hate to be mistaken for.
4. A few either/or pairs that separate directions: calm or loud, dense or airy, warm or cool,
   playful or exact, familiar or surprising. Offer named directions (editorial, utilitarian, soft,
   luxurious, raw) only as one more either/or, never as a menu to pick from.
5. Anything already fixed: a logo, a color, a font.

## Show something early

After the user's third answer, or sooner if you already have enough, show a direction in five lines, plus one rough ASCII sketch of a first
screen:

```
Personality: calm, exact, local
Ground: off-white paper, one deep green
Type: a sturdy serif for headings, plain sans for text
Signature: the week's class schedule as the hero, not a photo
Refuses: stock gym photos, neon, countdown urgency
```

The three words are yours to propose from what they said; they will tell you if one is wrong. Keep
asking only if their reaction shows a real fork. "Yes, but warmer" is an edit, not a fork.

## How it ends

A one-screen brief: subject, audience, the job, the three words, what they like, the one thing it
must not be mistaken for, what is fixed, and open questions. Then two offers in one line: save it
to DESIGN.md (see [project-rules.md](project-rules.md)), and design the first page from it (see
[make.md](make.md)).

## With no answers at all

In a run where no one can reply, answer each question yourself from what you read, mark every
answer as a guess, and produce the brief.

## Done when

The user has seen a direction and a sketch, and a brief exists that make.md could start from.

## Go deeper

Use these when the conversation needs shared vocabulary or stalls. Open the one that fits and
read the part you need.

| Reference | What is in it | Open it when |
|---|---|---|
| [Aesthetic directions](library/design-ui/aesthetic-directions.md) | A vocabulary of looks | You need words for an either/or question |
| [Brand context template](library/design-ui/brand-context-template.md) | Personality, differentiation, anti-references, emotional target | Writing the brief at the end |
| [External inspiration](library/design-ui/external-inspiration.md) | Where to find real-world references | The user cannot name anything they like |
| [Starting points](library/design-ui/starting-points.md) | A personality either/or by product type | One more way to split directions |
