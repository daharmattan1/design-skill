---
description: The method for a full interface-wording pass, with the order to work through text types, five clarity tests, rewrite tables for jargon, passive and vague text, and a report format.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->

# Copy and clarity

Depth for the wording pass in [improve.md](../../improve.md), opened when a page or flow needs all
of its interface text reviewed and rewritten. improve.md's loop and report still govern. The short
rules are in [checks.md](../../checks.md#interface-wording); templates and code for each kind of
text (errors, buttons, forms, empty, loading, success, tone by product) are in
[ux-writing.md](../design-ui/ux-writing.md). This file adds the method for testing and rewriting.

**The test of success: invisible copy.** People understand at once without noticing the words. If
someone has to read a line twice, or notices the copy instead of the task, it needs work.

**Scope:** all user-facing text: error messages, button labels, form labels, empty states, loading
states, success messages, helper text, tooltips and navigation labels.

---

## The workflow

```
INVENTORY → CATEGORISE → TEST → REWRITE → VALIDATE
```

1. **Inventory.** List all user-facing text in the target component or page.
2. **Categorise.** Give each item its type (table below).
3. **Test.** Run the five clarity tests on each item.
4. **Rewrite.** Apply the rewrite rules for each type.
5. **Validate.** Run the invisible-copy test: does it work without being noticed?

## Work through text types in this order

Most impact first:

| Order | Text type | Why it comes here |
|---|---|---|
| 1 | Error messages | The most neglected text and the biggest source of frustration |
| 2 | Destructive confirmations | Irreversible actions need unmistakable copy |
| 3 | Empty states | They define the first-time experience |
| 4 | Buttons and calls to action | Direct effect on whether people act |
| 5 | Form labels and helper text | A main cause of abandoned forms |
| 6 | Loading states | Good loading copy shortens the perceived wait |
| 7 | Success messages | Confirm the action and guide the next step |
| 8 | Navigation labels | Findability |
| 9 | Tooltips and inline help | Discoverability |

## The five clarity tests

| Test | The question | Fails | Passes |
|---|---|---|---|
| **Jargon** | Does it use technical terms the person may not know? | "Authentication failed" | "Sign-in failed" |
| **Voice** | Is the subject of the action clear? | "Something went wrong" | "Your payment failed" |
| **Specificity** | Does it say exactly what happened or what to do? | "Error" | "Payment declined. Try a different card" |
| **Action** | For buttons and links: does the verb say what will happen? | "Submit" | "Save your preferences" |
| **Blame** | Does it imply the person did something wrong? | "You entered an invalid email" | "Enter a valid email, like name@example.com" |

## Rewrite tables

### Jargon to plain words

| Technical | Plain |
|---|---|
| Authentication failed | Sign-in failed |
| 404 Not Found | That page doesn't exist |
| Session expired | You were signed out |
| Invalid credentials | Wrong email or password |
| Unauthorized | You don't have access |
| Request timeout | This is taking too long. Try again |

### Passive to active

| Passive | Active |
|---|---|
| Your changes could not be saved | We couldn't save your changes |
| An error occurred | We couldn't load your files |
| The file was deleted | File deleted |
| Form submission failed | We couldn't send your form |

### Vague to specific

| Vague | Specific |
|---|---|
| OK | Got it |
| Submit | Save changes |
| Next | Review your order |
| Error | Payment declined |
| Success | Your profile is updated |
| Try again | Check your connection and try again |

## Report format

```
## Wording pass: <page or flow>
Inventory: N items. Rewrites: N (critical: errors and destructive copy N; high: buttons and empty
states N; medium: labels, loading and success N).

| # | Type | Where | Was | Now | Why |
|---|---|---|---|---|---|
| 1 | Error | Sign-in form | "Invalid credentials" | "Wrong email or password. Try again or reset your password." | Active, specific, gives a way to recover |
| 2 | Button | Hero | "Get started" | "Create a free account" | Says exactly what will happen |
```

## Pitfalls

- **Rewriting for the sake of it.** If text already passes all five tests, leave it.
- **Adding words to sound helpful.** Shorter is almost always better.
- **Cutesy or very casual phrasing**, unless it matches the product's tone.
- **Changing the meaning.** Clarify, do not reframe.
- **Neglecting destructive-action copy.** It is the highest-stakes text type.
