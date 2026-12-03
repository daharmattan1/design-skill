---
description: The step-by-step method for a harden pass, covering the five categories to test, the acceptance criteria, the hardening report format, and the pitfalls.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->

# Hardening method

Depth for [improve.md](../../improve.md), opened on a harden pass: making a design survive real
content and conditions (long text, empty and huge lists, other languages, failures, odd devices).
improve.md's short method governs (name the pass, keep the look, split the report into changed
and verified); this file holds the full workflow, the acceptance criteria and the report format.
The fix code for each case is in [hardening-patterns.md](../design-ui/hardening-patterns.md).

The project's own rules come first: if it already has a truncation helper, an empty-state
component or an error pattern, use it rather than the generic fixes named here.

---

## Core principle

**List the assumptions, break them, fix them, verify the fix.**

Every interface makes implicit assumptions about its data, its people and its context. List them
explicitly, then test each one.

---

## Workflow

```
LIST ASSUMPTIONS → BREAK THEM → FIX → VERIFY
```

1. **List assumptions.** For the target component, write out every data and context assumption.
2. **Break them.** For each assumption, define the test case that violates it.
3. **Fix.** Apply the matching pattern from
   [hardening-patterns.md](../design-ui/hardening-patterns.md), in the project's own tokens,
   classes and components.
4. **Verify.** Confirm the fix handles all the test cases without introducing new assumptions.

---

## The five categories

Work through all five; each one reveals different failures.

### 1. Text overflow

Test with:
- A string three times the designed length (a name like "Maximiliana Oyelaran-Whitcombe")
- An email with a subdomain and a tag (first.last+orders@mail.example.com)
- A number with many digits (1,234,567,890)
- The same content in a longer language (German often runs about 30% longer than English)

Typical fixes:
- `truncate` or `line-clamp-N` on all text in bounded containers
- `min-w-0` on flex children that should shrink
- `overflow-wrap: break-word` on user-generated content
- A max width plus `break-all` for email addresses and URLs

Patterns: [hardening-patterns.md](../design-ui/hardening-patterns.md#text-overflow).

### 2. Layout resilience

Test with:
- 0 items (the empty state)
- 1 item (a grid with one card)
- 2 items in a grid designed for 3 columns
- 100 or more items (tables, dropdowns, lists)
- Missing images (a null avatar, a card image that fails to load)
- Very long content in a card or row

Typical fixes:
- An empty state for every collection
- A max width on a lone card
- Pagination or virtualisation for large counts
- Image fallbacks (initials, an icon, a placeholder)

Patterns: [hardening-patterns.md](../design-ui/hardening-patterns.md#layout-resilience).

### 3. Internationalisation and right-to-left

Test with:
- A German translation (often 30 to 40% longer)
- Arabic or Hebrew (right-to-left)
- Japanese (may be shorter: check the layout does not feel empty)
- Numbers in another locale's format (1.000,00 against 1,000.00)
- Dates in ISO and in local format

Typical fixes:
- Buttons that grow with their label (no fixed `w-32` on a call to action)
- Logical properties (`ps-4` rather than `pl-4` for padding-inline-start)
- `rtl:rotate-180` on directional icons (chevrons, arrows)
- `Intl.NumberFormat` and `Intl.DateTimeFormat` for dynamic values

Patterns: [hardening-patterns.md](../design-ui/hardening-patterns.md#internationalization-i18n).

### 4. Error handling

Test every action that can fail:
- A network request fails (offline, timeout, server error)
- A form submission fails (validation, server error)
- A file upload fails (too large, wrong type)
- Authentication fails (expired session, wrong credentials)
- An action is no longer allowed (permissions changed)

Every error needs:
- A clear explanation (plain language, no codes)
- A primary recovery action
- An escape route if the recovery fails (where do they go next?)

Copy: [ux-writing.md](../design-ui/ux-writing.md#error-messages).

### 5. Edge cases

Run the full matrix in
[hardening-patterns.md](../design-ui/hardening-patterns.md#edge-case-checklist):

- **Data:** empty, single item, large count, long strings, special characters, missing fields,
  null values
- **Interaction:** double submit, concurrent edits, stale data, session expiry, going offline
- **Device:** slow connection, mobile keyboard, landscape phone, high-density screens, 320px width

---

## Acceptance criteria

The pass is complete when:

- All five categories have been reviewed.
- Every assumption is written down.
- Each test case either passes or has a fix applied.
- Nothing breaks at 375 and 1440 wide, or at 320 as the extra overflow check.
- Every error state has a recovery path.
- Text overflow is handled in every bounded container.

---

## Report format

Open with the pass name and what did not change (improve.md's rule), then one entry per
vulnerability found:

```
### [Category]: [Vulnerability name]

Assumption being broken: [what the design assumed]
Test case: [the input or state that breaks it]
Severity: blocks use / hurts / polish

Current behaviour: [what breaks]

Fix:
[the code change, in the project's own classes or tokens]

Changed in code: [file:line]
Verified by rendering: [what was seen working] or not checked: [why]
```

Severity uses review.md's labels.

---

## Pitfalls

- **Hardening impossible cases.** Focus on real production edge cases. A pure server-side
  constraint does not need client error handling nobody can trigger.
- **Changing the look during a harden pass.** Fix the resilience problem; leave the aesthetic
  alone.
- **Skipping the 0-item and 1-item cases.** These are the cases most often missed in review.

---

## Related

- [hardening-patterns.md](../design-ui/hardening-patterns.md): fix code for every category
- [ux-writing.md](../design-ui/ux-writing.md): error message copy
- [fatal_flaws.md](../design-ui/fatal_flaws.md): failures that sink a page
- [accessibility-guide.md](../design-ui/accessibility-guide.md): where hardening meets WCAG
- [checks.md](../../checks.md#states-and-edge-cases): the short list of states and edge cases
