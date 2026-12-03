---
description: How to choose a UX deliverable (flow, wireframe, site map, research summary, usability review), the usual norms by product type, and a checklist for catching incomplete UX deliverables before handing them over.
---

# UX methods

Depth for [structure.md](../../structure.md), opened when choosing which deliverable answers a
request, or when checking a flow, wireframe, structure, research summary or usability review
before handing it over. structure.md's short method (pick the deliverable, the completeness
rules, wireframes stay rough) governs; this file adds the decision aids and the longer checklist.

Everything here is starting guidance. A project's own rules, research and conventions replace it
wherever they say something different.

---

## Choosing the deliverable

### Quick decision tree

```
What needs to be communicated?
├── How people move through a task      → User flow
├── What goes on a screen               → Wireframe
├── How content is organised and found  → Information architecture (site map)
├── What people said or did             → Research synthesis
└── What is getting in people's way     → Usability review
```

### Deliverable by context

| Deliverable | Best for | Usual audience | Fidelity |
|---|---|---|---|
| User flow | Mapping a task and its logic | Product owners, developers | Low |
| Wireframe | Layout and structure | Designers, developers | Low to mid |
| Information architecture / site map | Navigation and structure | Stakeholders | Low |
| Research synthesis | Insights and direction | Leadership | Medium |
| Usability review | Finding problems | The product team | Medium |

Fidelity levels for wireframes:

| Level | Use when | Looks like |
|---|---|---|
| Low | Early exploration | Grey boxes and labels, no styling |
| Mid | Reviewing with stakeholders | Basic structure, some type |
| High | Ready to build | That is a design, not a wireframe: move to [make.md](../../make.md) |

Depth on each deliverable: [user-flows.md](../ux/user-flows.md),
[wireframe-patterns.md](../ux/wireframe-patterns.md),
[information-architecture.md](../ux/information-architecture.md),
[research-synthesis.md](../ux/research-synthesis.md),
[usability-heuristics.md](../ux/usability-heuristics.md).

---

## Norms by product type

How a UX deliverable usually leans in four common kinds of product. These are starting points
for a project with nothing of its own to go on. A project's own rules, research and the way its
people actually work replace them. Heuristic numbers refer to Nielsen's ten in
[usability-heuristics.md](../ux/usability-heuristics.md).

### Work tool for heavy daily use (business software)

```
Focus:      efficiency, frequent users, dense data
Flows:      deep, many decision points, bulk actions
Wireframes: dense but organised, table-heavy
Research:   jobs to be done, observing real workflows
Heuristics: 7 Flexibility and efficiency, 6 Recognition over recall usually matter most
```

### Consumer app

```
Focus:      first-run experience, ease, reasons to come back
Flows:      short, as little friction as possible, clear rewards
Wireframes: generous spacing, room for moments that matter
Research:   journey mapping, how people feel at each step
Heuristics: 3 User control and freedom, 8 Aesthetic and minimalist design usually matter most
```

### Developer tool

```
Focus:      flexibility, documentation, command line and API alongside the interface
Flows:      several paths to the same result, advanced options visible
Wireframes: information-dense, keyboard shortcuts shown
Research:   watching real work, frequent users first
Heuristics: 7 Flexibility and efficiency, 10 Help and documentation usually matter most
```

### Online shop

```
Focus:      conversion, trust, speed
Flows:      checkout-centred, recovering abandoned baskets
Wireframes: product comparison, trust signals
Research:   where people drop out of the funnel, why baskets are abandoned
Heuristics: 5 Error prevention, 1 Visibility of system status usually matter most
```

---

## Checking a UX deliverable before handing it over

Incomplete UX work tends to fail in the same few ways: a flow with only the happy path, a screen
nobody can reach or leave, a wireframe showing only its default state, a persona with no evidence
behind it, placeholder text where the words should be, a journey map without the painful moments,
an affinity map that clusters notes but draws no conclusion. The checklist catches these.

### User flows

- [ ] Entry and exit points shown
- [ ] Every decision point has both its yes and no paths
- [ ] Error states documented for each action, with a recovery path
- [ ] No orphan screens (disconnected from the flow)
- [ ] Edge cases addressed (zero, the maximum, a timeout)
- [ ] The reason for each decision point is noted

### Wireframes

- [ ] Every interactive element's states documented where they apply: default, hover, active or
      selected, disabled, error, loading, empty
- [ ] Real microcopy, not placeholder text
- [ ] Loading, error and empty states shown
- [ ] Responsive behaviour noted
- [ ] Accessibility requirements listed where relevant

### Research synthesis

- [ ] Every insight backed by evidence
- [ ] Real quotes from the people studied
- [ ] Jobs to be done, if used, follow "When I [situation], I want to [motivation], so I can
      [outcome]"
- [ ] Implications are actionable

### Usability reviews

- [ ] All ten heuristics checked; a heuristic with no problems is reported clean
- [ ] Every finding has a severity rating and a recommendation
- [ ] Priority is clear

A review with no problems on some heuristics, or none at all, is a valid result. Do not invent a
problem to fill the list.
