---
description: Diagrams, flowcharts, funnels, charts, infographics, data stories and interactive canvases, where meaning depends on how the parts relate.
---
<!-- The diagram grammar adapts ideas from the flowchart skill in timscheuerai/linkedin-funnel (https://github.com/timscheuerai/linkedin-funnel), MIT. No code taken. See NOTICE.md. -->

# Diagrams

Use for any visual whose meaning depends on relationships between parts: system diagrams,
flowcharts, funnels, charts, infographics, data stories, interactive canvases. Not for a single photo, a
decorative texture or a card with one message.

The look comes from the project's rules and tokens if it has them; otherwise from the subject.
This file decides only what a shape, a line or a colour is allowed to mean. Where the project has
its own diagram conventions, they win.

## 1. Meaning first, then geometry

Before placing anything, write the contract. Keep it beside the working file, or in the project's
existing design notes; one contract per visual. When the visual is consequential (it explains how a
real system works, it goes in front of customers, or a wrong metaphor would mislead), show the
contract to the user before drawing. Otherwise state it in a few lines and proceed.

```
Claim:         <the one sentence a newcomer can say after five seconds>
Entities:      <name> = <what it is and its role>, one line each
Relationships: <from> -> <to> : <what the arrow means>
Encodings:     position = <...>  size = <...>  colour = <...>  shape = <...>
               line style = <...>  order = <...>   (or "means nothing")
Real data:     <which numbers and labels are real, and their source>; illustrative: <...>
On a phone:    <what must still be true, and how the layout changes>
```

Each encoding means one thing or is declared meaningless. Each entity appears once; draw it twice
only for a stated reason. If feedback changes the meaning, update the contract before the render.

## 2. Grammar

- **Shape follows role.** Pick a node's shape from what it is (a source of evidence, an operation,
  a judgment, a decision, a result, a stage) and give the same role the same shape everywhere. Never
  let colour alone carry a role.
- **A colour means one thing everywhere.** Two colours meaning the same thing: merge them. One
  colour meaning two things: split them.
- **Arrows run from cause to effect.** Trace the main path first, then exceptions, then feedback.
- **Feedback starts at the real source of feedback** (a result, a measured signal) **and ends at the
  thing that changes** (a score, a rule, a stored setting). It never points back at raw evidence as
  if the evidence were rewritten.
- **Every decision is a short question, and every exit is labelled** (yes/no, pass/hold, the named
  outcome). A retry returns to the step it repeats; a hold says where the item waits.
- **Long return paths route around the flow,** in a margin, never through cards or text.
- **An idea that is the loop is not a box inside the loop.** If the point is "this cycle compounds",
  make the cycle itself the subject (its title, its centre, its path), not one more node on it.
- **Position only means what you declared.** Two columns do not imply parallel work; a narrowing
  shape implies filtering; a set of categories is not a sequence, so no arrows through it.
- **No baked-in numbers or labels that will go stale.** A number shows its unit, population and
  date, and comes from data, not from the drawing.
- Never imply a real result, integration or behaviour the project cannot show evidence for.

## 3. Edge checklist

Run it on the rendered output when you can render, not only on the source:

- [ ] Every arrow has a source and a target, both of which exist and are the right nodes.
- [ ] No orphan nodes: everything connects or sits in a labelled group for a reason.
- [ ] No encoding carries two meanings; every decision exit is labelled.
- [ ] No connector crosses a card or text.
- [ ] Labels are readable at the smallest size it will be shown, using the font actually rendered
      (shorten or enlarge the card before shrinking the type).
- [ ] The legend matches what is drawn, and lists nothing that is not.
- [ ] A static screenshot still makes the claim without extra prose or interaction.

Mark anything you could not render as "not checked".

## 4. Charts

- **The finding is the title,** in words someone would say out loud. The topic goes in the axis
  labels.
- **The chart gets the room.** It is the biggest thing on its screen. Keep what sits under it to one
  short line (the count, such as "N = 460", or nothing).
- **Sources, dates, base and caveats are said once,** in a methods note or behind a toggle, linked
  from the chart. A paragraph of them under every chart buries the chart. If a caveat changes how
  the finding should be read, it belongs in the title or on the chart.
- **Each series can be told apart.** Many lines in shades of one colour cannot. Give each its own
  colour and a label at the end of the line, or grey out all but the ones the finding is about.
- **A percentage shows its base.** "40%" of ten people and of ten thousand are different claims.
- **Say what is missing.** A gap in the data is a gap in the line, not a zero.

## 5. On a phone

Design the phone version separately. A wide radial or graph may become a staged sequence, a
stacked list or a step-by-step reveal. It may not become an unreadable miniature, and no meaning may
depend on hover, tiny text or sideways scrolling. Reduced motion must still show the complete
meaning; motion may reveal meaning, never carry it alone. Meaning carried by colour also needs a
label, shape or position.

## 6. Handing off to a renderer

Choose the medium after the contract. Code (HTML, SVG, canvas) suits exact labels, real
connections, responsive layouts and interaction. An image generator suits atmosphere and
illustration where exact connections are not load-bearing; never trust it with dense text, exact
topology or arrow endpoints. A hybrid puts generated material under coded labels and lines.

Pass the contract, not adjectives:

- **Content:** only the approved entities, labels and states.
- **Composition:** the hierarchy, what position and size mean, how dense it may get.
- **Style:** the project's look, or the subject's.
- **Constraints:** what must stay true and legible, stated positively.

Whatever renders it, inspect the result against the contract.

## Done when

The contract is written (and approved, when it needed to be), the render matches it, the edge
checklist passes on the rendered output or its unchecked items are named, and the phone version
keeps the full meaning.

## Go deeper

Use these. For anything beyond a simple diagram, open the reference below that fits before you
place geometry, and say which you used.

| Reference | What is in it | Open it when |
|---|---|---|
| [Visual design contract protocol](library/diagrams/visual-design-contract-protocol.md) | The full contract: every entity, relationship and encoding | A consequential or complex visual |
| [Diagram grammar](library/diagrams/diagram-grammar.md) | Shapes by role, arrows, decisions, the edge checklist | Flowcharts, system diagrams, funnels |
| [Interactive evidence products](library/ux/interactive-evidence-products.md) | Data stories people can explore | The visual is interactive |
