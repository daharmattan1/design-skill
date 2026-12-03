---
description: "The work before pixels: user flows, wireframes, site or app structure, and reading research the user supplies."
---

# Structure

Use when the user asks how something should work or be organised, not how it looks.

## Pick the deliverable

| Request | Deliverable | Done looks like |
|---|---|---|
| "How does someone do X" | Flow | Steps, branches, failures and exits in one diagram |
| "What goes on this screen" | Wireframe | Labelled boxes in priority order, wide and phone |
| "What pages do we need", "where does X live" | Site map | A tree of pages with the navigation marked |
| "Here are our interviews / survey / tickets" | Findings summary | A few findings, each with evidence and a change |

Flow, in text:

```
(Pricing page) -> [Sign up form] -> <Email valid?> -no-> [Inline error, keep input] -> back to form
                                         |yes
                                         v
                             [Check inbox] -> <Link clicked within 24h?> -no-> [Resend link]
                                         |yes
                                         v
                             [First-run: empty workspace + "Create your first project"] -> (Dashboard)
```

Wireframe, in text:

```
Wide                                   Phone (top to bottom)
+------------------------------------+ 1. Title + Search
| Title                [Search]      | 2. [New invoice]  <- primary
| [Filters]   | Invoice list         | 3. Invoice list
|             |  row  row  row       | 4. Filters (behind a button)
|             | [New invoice] <- primary
+------------------------------------+
Empty: "No invoices yet" + [New invoice]
```

## Completeness rules

- Every flow names its entry points (link, deep link, return from another flow).
- Every action that can fail has its error and the way to recover, ending back in the flow.
- Empty and first-run states are drawn: no data yet, no search results, a brand-new account.
- Every screen has a way back or out, and every flow lists its exits: done, abandoned, failed.
- Every decision is a question, and every branch leaving it is labelled.
- Every wireframe screen names its one primary action.
- Draw nothing the project's data cannot fill. If a box needs data that does not exist, cut it or
  mark it as an open question.

## Wireframes stay rough

Boxes, labels and priority only; no colour or type choices. Use real words, never placeholder
text. Show the phone order beside the wide layout: the order on a phone is a decision too.

## Site and app structure

- Group by what the visitor is trying to do, not by how the organisation is arranged. "Get help"
  beats "Customer Success Department".
- Name things in the visitor's words (from their research, searches or support questions), not
  internal product names. Each item lives in one place; keep it shallow.
- Sanity check: could a newcomer predict what is under each top-level label? For five common
  tasks, would they pick the right label first? Fix the labels that fail.
- Include utility pages: search, not found, sign in.

## Research the user supplies

- Keep what was observed (a quote, a behaviour, a count) apart from what you infer from it.
- Quote exactly. Do not paraphrase a quote into a stronger claim, and say how many people said it.
- Each finding ends in a change to the design: observed, so what, so change this.
- Never invent users, quotes or numbers. Say when evidence is thin.

## Checklist for a flow

After Jakob Nielsen's ten usability heuristics (nngroup.com).

1. Show what is happening: feedback after every action.
2. Speak the visitor's language.
3. Let them undo, cancel and leave.
4. Same thing, same word, same behaviour.
5. Prevent errors before they happen.
6. Show options rather than asking people to remember them.
7. Shortcuts for frequent users.
8. Nothing on screen that does not earn its place.
9. Errors in plain words, with the fix.
10. Help where the task is.

## Interactive research and data products

For trackers, explorers and reports with filters:

- Changing views, or going into one record and back, keeps the selection (filters, item,
  metric). Put meaningful filtered views in the URL so they can be shared.
- "Unknown", "no data" and "zero" are three different states; draw each one.
- Every control must filter, compare, change the view, show evidence or select something. If it
  does none of these, cut it.

## Done when

The deliverable fits the request, passes the completeness rules, and states its assumptions and
open questions. Hand it to [make.md](make.md) to become a design.

## Go deeper

Use these. For any flow, wireframe, site structure or research task, open the one or two
references below that fit before you draft, and say which you used. In a large file, find the heading you need and read that section, not the whole file.

| Reference | What is in it | Open it when |
|---|---|---|
| [UX methods](library/methods/ux-methods.md) | Which deliverable fits which request, norms by product type, a checklist for UX deliverables | Choosing a deliverable, or checking one before handing it over |
| [User flows](library/ux/user-flows.md) | Flow notation, entry points, error and recovery paths | Mapping a flow |
| [Wireframe patterns](library/ux/wireframe-patterns.md) | Low-fidelity layouts for common screens | Drawing wireframes |
| [Information architecture](library/ux/information-architecture.md) | Grouping, labelling, navigation, how to test a structure | Site or app structure |
| [Usability heuristics](library/ux/usability-heuristics.md) | Nielsen's ten, with what to look for | Checking a flow you just drew |
| [Research synthesis](library/ux/research-synthesis.md) | From raw notes to findings | The user hands you research |
| [Interactive evidence products](library/ux/interactive-evidence-products.md) | Trackers, maps and reports with filters | A research or data product |
