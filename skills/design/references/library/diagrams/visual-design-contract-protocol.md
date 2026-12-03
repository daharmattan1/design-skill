---
description: The long form of the visual design contract - fourteen sections that fix what every object, line, colour and state in a complex visual means before anything is drawn.
---

# Visual Design Contract Protocol

This is the long form of the contract in [../../diagrams.md](../../diagrams.md). Use it instead of
the short form when the visual is consequential and several of the triggers below are true; for a
simple diagram, the short contract in `diagrams.md` is enough.

Use this protocol before building any complex visual whose meaning depends on relationships between
parts: infographics, system diagrams, architecture schematics, data stories, interactive canvases,
multi-stage workflows, knowledge graphs, or layered illustrations.

Do not use it for a simple photograph, decorative texture, single-icon illustration, or one-message
social card.

## Trigger threshold

Write a full visual design contract before design begins when any two are true:

- the visual contains four or more meaningful entities;
- lines, proximity, depth, color, or motion carry semantic meaning;
- the visual must explain hierarchy, flow, selection, causality, feedback, or ownership;
- desktop and mobile need different compositions;
- the user supplied several references and wants selected mechanics combined;
- a mistake in the metaphor would misrepresent the underlying system;
- the visual requires a human decision before implementation.

## Core rule

**Meaning precedes geometry.** Define what every object, layer, relationship, color, and state means
before placing it on a canvas or writing an image prompt.

The contract is the semantic authority for the visual. If feedback changes the meaning, hierarchy, or
metaphor, update the contract before changing the render.

## Contract location

Update an existing design brief or visual specification when one exists. Otherwise create
`visual-design-contract.md` beside the working file, or in the project's existing design notes (a
`_workspace/` folder, if the project uses one).

Do not create a second competing contract for the same visual.

## The contract

### 1. Five-second takeaway

Write the one sentence a first-time viewer should be able to say after five seconds. Make it a
consequence for the viewer, not a description of the diagram.

Add a static-screenshot failure test: if the visual cannot communicate this without explanatory
prose or interaction, it fails.

### 2. Purpose and boundary

State:

- what this visual must prove;
- what the preceding section already proved;
- what the following section will explain;
- what this visual must not become.

This prevents one diagram from trying to explain the entire product.

### 3. Source and truth manifest

List the authoritative data, copy, system behavior, screenshots, and design-system sources. Mark
illustrative examples and unverified integrations explicitly.

No visual element may imply a real result, integration, permission, or automated learning behavior
without evidence.

### 4. Semantic inventory

Inventory every meaningful entity before drawing it.

| ID | Entity | What it means | Permanent visual address | Default visibility |
|---|---|---|---|---|
| V-01 | Example | Exact semantic role | Layer/object/edge | Primary/secondary/focus-only |

Give each concept one permanent visual address. Repeated representations require a deliberate reason.

### 5. Hierarchy and spatial grammar

Define what position means before using it:

- vertical depth may mean dependency, abstraction, maturity, or time, but only one;
- horizontal position may mean sequence, comparison, ownership, or nothing semantic;
- proximity may mean shared domain or active selection;
- elevation may mean capability projected from a substrate;
- scale may mean importance, scope, volume, or permanence.

Explicitly state where the metaphor stops being literal.

### 6. Relationship grammar

Define every connector type in a table:

| Relationship | Visual treatment | Meaning | Start/end rule |
|---|---|---|---|
| Structural | Fine neutral line | Stable dependency | Named origin and destination |
| Active | Color/light change | Current selection or execution | Never decorative |

Every visible connector must have a named origin and destination. No line may disappear into
whitespace, cross legible text, or carry several incompatible meanings.

Prefer proximity, shared material, color, illumination, and selective emphasis when a literal route
would overstate sequence.

### 7. Activation and motion grammar

Separate the permanent architecture from the temporary state.

Define:

- what is visible at rest;
- what changes when the visual activates;
- whether motion reveals selection, causality, progress, or return;
- which elements move, brighten, connect, lift, or resolve;
- the reduced-motion and static fallback.

Motion may reveal meaning. It may not decorate an unclear structure or turn an architecture diagram
into an unintended workflow.

### 8. Color and material grammar

Assign each semantic color one job. Define permanent materials separately from temporary state
colors.

Do not use a brand color merely because it is available. If two colors mean the same thing, combine
them. If one color means two things, split the meanings. Colours come from the project's own palette
when it has one.

### 9. Population and density budget

Set explicit limits before layout:

- primary labels visible by default;
- secondary labels shown on activation;
- open detail surfaces;
- simultaneous active colors;
- maximum comparable objects;
- minimum whitespace around major groups.

The system may be sophisticated without making every component equally loud.

### 10. Responsive recomposition

Specify desktop and mobile independently.

Mobile may stack, crop, sequence, disclose, or change viewpoint. It may not merely shrink a dense
desktop schematic. No meaning may depend on hover, micro-text, or horizontal panning unless the
interaction itself is the product being demonstrated.

### 11. Interaction and accessibility

Define keyboard, pointer, touch, focus, contrast, and reduced-motion behavior. Interaction discloses
depth; it cannot rescue a static first read.

Meaning carried by color or motion must also be available through shape, label, endpoint, or
position.

### 12. Reference extraction

For every inspiration, write:

- **borrow:** the exact mechanic or design quality;
- **translate:** how it becomes native to the project's look and subject;
- **reject:** what must not be copied.

Do not combine references by averaging their visual styles. Assign each reference a bounded role.

### 13. Failure tests

Write visual-specific rejection tests before building, as the builder's own checks. Cover:

- metaphor failure;
- hierarchy failure;
- detached or duplicated entity failure;
- broken connector failure;
- density/overlap failure;
- generic-template or default-look failure;
- mobile-shrink failure;
- truth-boundary failure;
- five-second takeaway failure.

Revise the design before presenting it if any test fails. A test you could not run (for example,
the render would not load) is reported as not checked, never as passed.

### 14. Human approval boundary

Record what the user has approved:

- premise;
- semantic inventory;
- visual metaphor;
- composition;
- copy;
- responsive behavior;
- production implementation.

Approval of one boundary never implies approval of the next.

## Contract-first workflow

1. **Gather:** inspect the current artifact, the project's rules and tokens, the references the user
   pointed at, and the truth sources.
2. **Clarify:** following the router's rule, ask at most three questions in one message (each with
   your guess) only where the answer materially changes the metaphor or hierarchy; otherwise state
   assumptions and proceed.
3. **Inventory:** list entities, levels, relationships, states, outputs, and returns.
4. **Contract:** write the fourteen sections above in plain language.
5. **Approve or proceed:** if the user requested collaboration, stop at the stated human gate;
   otherwise surface assumptions and proceed within scope.
6. **Build:** derive geometry, SVG, CSS, motion, or an image brief directly from the contract.
7. **Render:** capture the exact target sizes, including native mobile and reduced motion.
8. **Inspect:** view the rendered pixels, not only the source; check connectors, overlap, contrast,
   and the five-second read. If you could not render, say "judged from source, not rendered".
9. **Reconcile:** when feedback changes semantics, update the contract first; when feedback is
   cosmetic, preserve the contract and alter only the render.
10. **Lock:** record the approved visual and implementation boundary.

## Medium decision

Choose the medium after the contract:

- **HTML/CSS/SVG or canvas:** precise labels, real relationships, responsive states, interaction, or
  animation.
- **Generated raster image:** atmosphere, illustration, texture, metaphorical art, or a static visual
  where exact relationships are not load-bearing.
- **Hybrid:** generated material/illustration beneath coded labels, connectors, states, and
  accessibility.

Do not use a generative raster model as the source of truth for dense text, exact topology, connector
endpoints, or responsive behavior.

## Handing the contract to an image generator

When a generated image is the selected medium, hand the contract to whatever generates or renders
the image, translated into four parts:

- **Content:** only approved entities, text, and states;
- **Style:** the project's own material and typographic character;
- **Composition:** the locked hierarchy, spatial grammar, and density budget;
- **Constraints:** truth limits, exclusions, legibility, and failure tests, stated positively where
  the generator works better with positive instructions.

The generated image still must pass rendered inspection against the original contract.

## Compact contract template

```markdown
# Visual Design Contract: [Name]

## Five-second takeaway
[One sentence]

## Purpose and boundary
- Must prove:
- Already established:
- Next section owns:
- Must not become:

## Sources and truth
[Manifest]

## Semantic inventory
[Table]

## Hierarchy and spatial grammar
[Rules]

## Relationship grammar
[Table]

## Activation and motion
[Rest / active / return / reduced motion]

## Color and material
[Semantic palette]

## Population budget
[Limits]

## Responsive recomposition
[Desktop / tablet / mobile]

## Interaction and accessibility
[Rules]

## Reference extraction
[Borrow / translate / reject]

## Failure tests
[Numbered list]

## Approval boundary
[Approved / open / prohibited]
```
