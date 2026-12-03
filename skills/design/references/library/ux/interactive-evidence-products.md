---
description: Structure and state rules for research hubs, trackers, market maps and interactive reports that must serve both a casual reader and an analyst.
---

# Interactive Evidence Product UX

Use this reference for research hubs, trackers, market maps, and interactive reports that must serve
both a casual reader and an analyst. It is the long form of "Interactive research and data products"
in this skill's structure work (`../../structure.md`).

## Information Architecture

A shape that works:

```text
thesis or reader's question
  -> proof-bearing overview
  -> guided question preset
  -> shared cohort state
  -> coordinated map / distribution / results
  -> entity or item evidence
  -> peers and return to cohort
  -> method, limits, citation, download
```

The report and explorer must not behave like separate products. A guided finding should hand its
selected cohort into the explorer, and an entity drilldown must retain the context that produced it.

## Primary User Jobs

1. **Skimmer:** understand the main finding in under 30 seconds.
2. **Operator:** answer a consequential question using a guided preset.
3. **Analyst:** filter, compare, change views, and inspect denominators without losing state.
4. **Entity seeker:** find an entity or item, understand its evidence, compare peers, and return to
   the cohort.
5. **Skeptic:** inspect sources, definitions, unknowns, limitations, and the research method.

## Shared-State Contract

Preserve these dimensions when the user changes views:

- active question or preset
- selected cohort and filters
- selected metric and unit
- selected entity or item
- evidence version or as-of date
- result count and unknown count

Use URL-bound state for meaningful filtered views when it can be done without creating an indexable
faceted-search explosion.

## View Contract

Each view must answer a distinct question while operating on the same selected state:

| View | User question |
|---|---|
| Overall architecture (map) | Where does this cohort sit in the system? |
| Distribution | How common or exceptional is it? |
| Comparison | What differs across segments or peers? |
| Results/table | Which exact records produce the count? |
| Entity drawer/profile | What is true about this item, and what supports it? |
| Evidence rail | What are the scope, source, confidence, unknowns, and limits? |

## Interaction Test

Every interaction should produce one of these outcomes: predict, localize, filter, compare, change
lens, inspect evidence, select an entity, or share a state. If it does none of those, it is
decoration.

## States to Draw

Document default, active, loading, empty, no-evidence, unknown, partial-coverage,
detail-not-available-yet, error, and mobile-overflow behavior. Unknown is not the same as negative
evidence. An unbuilt entity page is not a disabled link.

## Visual-Reference Questions

When studying reference products (screenshots of trackers, explorers and interactive reports you
admire), answer:

1. What owns the first viewport: thesis, visualization, search, or controls?
2. What is the first meaningful action?
3. How does the product show active analytical state?
4. How does a user descend from overview to entity and return?
5. Which consent, paywall, loading, or access layer competes with the intended experience?

Borrow the architecture, not the skin.

## AI-Assisted Analysis Boundary

Add conversational analysis only after deterministic state, metrics, and evidence traces work.
Prefer `Ask this data` on an existing chart or `Explain this point` on a selected mark over a global
chatbot.

- The interface supplies the current view, cohort, metric, filters, selected mark, data version, and
  source set.
- The model may interpret intent and select from allowed analytical operations; deterministic code
  computes every aggregate.
- Ambiguous requests pause on editable interpretation chips rather than silently guessing.
- Every result contains a claim, visual/table, count and denominator, calculation trace,
  sources/freshness, and an explicit result status.
- Accepted results become normal, shareable explorer state. Chat history is never the only durable
  record.
- `Unknown`, `insufficient data`, `unsupported`, and `interpretive hypothesis` remain distinct
  states.

Treat open-ended `Ask anything` chat, generated charts without manipulable state, causal-sounding
explanations, and confidence badges without a defined method as failure modes.
