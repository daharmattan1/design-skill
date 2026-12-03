---
description: Diagram grammar for system diagrams, flowcharts and funnel maps - node shape follows role, nodes and edges carry semantic kinds, feedback runs from a real source to what changes, decision exits are labelled, long returns route outside the flow, and an edge checklist is run on the render.
---
<!-- The diagram grammar adapts ideas from the flowchart skill in timscheuerai/linkedin-funnel (https://github.com/timscheuerai/linkedin-funnel), MIT. No code taken. See NOTICE.md. -->

# Diagram grammar

**The project's own rules outrank this file.** The project's rules and tokens decide colours, type,
radii and texture; this file decides only what a shape, a line or a label is allowed to *mean*. When
the project has its own diagram conventions, they win and this file fills the gaps. This is the full
version of the grammar summarised in [../../diagrams.md](../../diagrams.md). For any diagram with
four or more meaningful entities, write the meaning contract first (the short form in
`diagrams.md`, or the long form in
[visual-design-contract-protocol.md](visual-design-contract-protocol.md)); this grammar is the
vocabulary that contract draws from.

## Shape follows role

A reader should know what kind of thing a node is before reading its label. Pick the shape from the
node's job, never from what looks balanced.

| Role (`nodeKind`) | What it is | Shape |
|---|---|---|
| `source` | Evidence, a file, a dataset, a reference: read, never executed | Quiet card or compact list, no action header |
| `function` | A defined operation with an input/output contract | Square-cornered card: title band, input/work rows, a separate output strip |
| `skill` | A procedure that applies judgment or context to choose or combine functions | Rounded card with a contrasting title band |
| `decision` | A question with named outcomes | Diamond holding a short question |
| `result` | A signal, event or measured outcome | Compact result shape; a number shows unit, population and date |
| `group` | A meaningful stage or owner | Light container or shared alignment, never a box drawn only for tidiness |

Shape, label and contrast must all differ between `function` and `skill`. Color
alone never carries a role (one meaning per color still holds). A function may call a model and a
skill may be deterministic: classify by responsibility, not by whether it uses AI.

## Semantic metadata

Every node carries a `nodeKind` from the table above in the generator's data (an attribute, a data
field or a class), and every edge carries its kind (`flow`, `feedback`, `retry`, `exception`). The
metadata is what checks run against and what lets a later render change styling without re-deciding
meaning.

## Routing rules

1. **Trace the success path first**, then add exceptions, then feedback. Each nontrivial branch has
   an explicit destination; nothing ends in mid-air.
2. **Feedback starts at a real feedback source and ends at what changes.** A result can update a
   score, a rubric or a stored setting. It never points back at a raw `source` node as if immutable
   evidence were rewritten.
3. **Label every decision exit** (yes/no, pass/hold, the named outcome). A retry returns to the step
   it repeats; a hold names where the item waits.
4. **Route long returns outside the main flow**, in a gutter or margin, so they never cross cards or
   text. Connectors bind to the actual endpoints, never to a nearby unrelated shape.
5. **Position is not meaning by accident.** Two columns do not imply parallel execution, and a
   narrowing shape implies filtering. Use them only when that is true. A taxonomy is a set, not a
   sequence: do not draw arrows through it.

## Edge checklist beside the generator

For any generated diagram, keep a short structural checklist (or assertions) in the same folder as
the generator, and run it against the rendered output, not only the source data:

- [ ] Every node has a `nodeKind`, and its shape matches the table.
- [ ] Every decision has a label on each exit.
- [ ] Every feedback edge starts at a `result` or measured signal and ends at the thing it changes.
- [ ] No connector crosses a card or text; long returns run outside the flow.
- [ ] Text measured with the font actually rendered fits every card (shorten, wrap or enlarge the
      card before shrinking the type below the project's smallest readable size).
- [ ] A static screenshot still communicates the five-second takeaway from the contract.

A parse that succeeds is not a visual review. Render it, open the overview and the zoom views, and
record what was checked. Anything you could not render is "not checked".
