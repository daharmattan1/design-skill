---
description: Jakob Nielsen's ten usability heuristics in short paraphrase, with good and bad examples, a severity scale and a heuristic evaluation process and template.
---

# Usability Heuristics

Jakob Nielsen's ten usability heuristics, paraphrased, with examples, common violations and an
evaluation framework. Depth for this skill's structure and review work (`../../structure.md`,
`../../review.md`).

**Source:** Jakob Nielsen, "10 Usability Heuristics for User Interface Design", Nielsen Norman Group,
<https://www.nngroup.com/articles/ten-usability-heuristics/>. The heuristic names are his; the
one-line summaries, examples and checks below are our own paraphrase. Read the original for his
wording and explanation.

---

## The 10 Heuristics

### 1. Visibility of System Status

**In short:** people should always be able to tell what the interface is doing, and hear back
promptly after they act.

| Good Examples | Bad Examples |
|---------------|--------------|
| Loading spinner with progress % | No feedback during save |
| "Sending..." button state | Frozen interface |
| Breadcrumb navigation | No indication of location |
| "3 items in cart" badge | Empty cart icon only |
| Upload progress bar | "Uploading..." with no progress |

**Check:** Does the user always know what's happening?

---

### 2. Match Between System and Real World

**In short:** use the words, concepts and ordering the audience already knows, not the system's
internal names.

| Good Examples | Bad Examples |
|---------------|--------------|
| "Shopping Cart" icon | "Procurement Queue" |
| Calendar date picker | YYYYMMDD format |
| Card number grouped in fours, as printed on the card | One unbroken 16-digit field |
| "Inbox" for messages | "Message Repository" |
| "Save" and "Cancel" | "Commit" and "Abort" |

**Check:** Would a new user understand the terminology?

---

### 3. User Control and Freedom

**In short:** mistakes happen, so make leaving, cancelling and undoing easy and obvious.

| Good Examples | Bad Examples |
|---------------|--------------|
| "Undo" after delete | Permanent deletion |
| Cancel button on modals | No way to dismiss |
| Back button works | Breaking browser history |
| "Edit" after submit | One-shot submissions |
| Escape key closes dialog | Must click tiny X |

**Check:** Can users easily reverse their actions?

---

### 4. Consistency and Standards

**In short:** the same word, control or situation should mean the same thing everywhere, and follow
the conventions people know from other products and the platform.

| Good Examples | Bad Examples |
|---------------|--------------|
| Links look the same on every page | Link styling changes by section |
| Consistent button styles | Different buttons per section |
| Familiar icons with labels (gear + "Settings") | Custom icons without labels |
| "Delete" always means delete | "Remove" vs "Delete" vs "Trash" |
| Same nav position on all pages | Moving navigation |

**Check:** Are similar things done the same way everywhere?

---

### 5. Error Prevention

**In short:** better than a good error message is a design where the error cannot easily happen.

| Good Examples | Bad Examples |
|---------------|--------------|
| Confirmation before delete | One-click permanent delete |
| Input constraints (date picker) | Free-text date entry |
| Inline validation | Validation on submit only |
| Disabled submit until valid | Always-active submit |
| "Did you mean...?" suggestions | Exact match only |

**Check:** Does the design prevent mistakes before they happen?

---

### 6. Recognition Rather Than Recall

**In short:** show options, recent choices and needed information instead of making people remember
them from one screen to the next.

| Good Examples | Bad Examples |
|---------------|--------------|
| Recent searches visible | Must remember search terms |
| Filled form fields shown | Must recall previous entries |
| Autocomplete suggestions | Type from memory only |
| Visible navigation options where there is room | Every option hidden behind a menu icon on a wide screen |
| Dropdown with all options | Must know valid inputs |

**Check:** Does the user need to remember information?

---

### 7. Flexibility and Efficiency of Use

**In short:** let frequent users go faster (shortcuts, bulk actions, saved settings) without making
the product harder for newcomers.

| Good Examples | Bad Examples |
|---------------|--------------|
| Keyboard shortcuts | Mouse only |
| Bulk actions | One-at-a-time only |
| Customizable dashboard | Fixed layout |
| "Remember me" option | Login every time |
| Quick filters + advanced search | One search mode only |

**Check:** Can power users work faster?

---

### 8. Aesthetic and Minimalist Design

**In short:** keep each screen to what matters for the task at hand; anything extra pulls attention
from what does matter.

| Good Examples | Bad Examples |
|---------------|--------------|
| Focused content | Cluttered interface |
| Progressive disclosure | Everything visible at once |
| White space | Wall of information |
| Single primary CTA | Multiple competing CTAs |
| Hidden advanced options | All options always shown |

**Check:** Does every element serve a purpose?

---

### 9. Help Users Recognize, Diagnose, and Recover from Errors

**In short:** when something fails, say what happened in plain words, where, and what to do next.

| Good Examples | Bad Examples |
|---------------|--------------|
| "Password needs 8+ characters" | "Invalid password" |
| Inline field-specific errors | Generic form error |
| Suggested corrections | Error code only |
| Clear recovery action | Just "Error occurred" |
| Specific what went wrong | "Something went wrong" |

**Check:** Can users understand and fix errors easily?

---

### 10. Help and Documentation

**In short:** the best product needs little explanation, but where help is needed, put it next to
the task, keep it short and make it findable.

| Good Examples | Bad Examples |
|---------------|--------------|
| Contextual tooltips | Dense manual |
| Searchable help center | Feature-organized docs |
| Task-based guides | System-organized docs |
| Inline hints | Separate help section only |
| Video walkthroughs with a text version | Video only, or a wall of text only |

**Check:** Is help available when and where users need it?

---

## Severity Rating Scale

Use this scale when documenting heuristic violations. It follows the 0 to 4 scale Nielsen describes
in "Severity Ratings for Usability Problems" (nngroup.com); the wording here is ours.

| Rating | Severity | Description | Action |
|--------|----------|-------------|--------|
| 0 | None | Not a usability problem | No action |
| 1 | Cosmetic | Fix only if time allows | Low priority backlog |
| 2 | Minor | A low-priority fix | Schedule for future |
| 3 | Major | Important to fix, high priority | Fix before next release |
| 4 | Catastrophic | Must be fixed before release | Stop and fix now |

### Severity Factors

Consider these when rating:
- **Frequency:** How often does the problem occur?
- **Impact:** How hard is it to overcome?
- **Persistence:** One-time or recurring problem?

The rating orders findings by urgency. It does not approve or fail a page on its own.

---

## Heuristic Evaluation Process

### Setup (Before Evaluation)

1. **Select evaluators** - several independent evaluators find more than one; 3-5 is the usual
   advice.
2. **Define scope** - Which screens/flows to evaluate
3. **Prepare scenarios** - User tasks to walk through
4. **Create template** - Consistent documentation format

### Evaluation (Individual)

1. Walk through interface twice
   - First pass: Get familiar with flow
   - Second pass: Document issues
2. For each issue, document:
   - Where (screen, component)
   - What (heuristic violated)
   - Why (explanation)
   - Severity (0-4 rating)
   - Recommendation (how to fix)

Report only what you can point at. A screen with no violations is a valid result. Anything you could
not test (a state you could not trigger, a page that would not render) is "not checked", not a
violation.

### Debrief (Team)

1. Compile all findings
2. Remove duplicates
3. Discuss disagreements
4. Agree on severity ratings
5. Prioritize fixes

---

## Heuristic Evaluation Template

```
## Heuristic Evaluation: [Feature/Flow Name]

**Evaluator:** [Name]
**Date:** [Date]
**Scope:** [Screens evaluated]

### Summary

| Severity | Count |
|----------|-------|
| 4 - Catastrophic | [#] |
| 3 - Major | [#] |
| 2 - Minor | [#] |
| 1 - Cosmetic | [#] |
| **Total** | [#] |

### Findings

#### Issue #1
- **Location:** [Screen > Component]
- **Heuristic:** [#] [Name]
- **Severity:** [0-4]
- **Description:** [What the problem is]
- **Evidence:** [Screenshot or description]
- **Recommendation:** [How to fix]

#### Issue #2
[Same format]

### Not checked
- [State or screen you could not reach, and why]

### Priority Recommendations

1. **[Highest priority issue]** - [Quick description]
2. **[Second priority]** - [Quick description]
3. **[Third priority]** - [Quick description]
```

---

## Quick Reference Card

| # | Heuristic | Key Question |
|---|-----------|--------------|
| 1 | Visibility of status | Does user know what's happening? |
| 2 | Real world match | Would a novice understand? |
| 3 | User control | Can user undo/escape? |
| 4 | Consistency | Same things work same way? |
| 5 | Error prevention | Does design prevent mistakes? |
| 6 | Recognition | Do users need to remember? |
| 7 | Flexibility | Can experts work faster? |
| 8 | Minimalist design | Every element earns its place? |
| 9 | Error recovery | Can users fix errors easily? |
| 10 | Help & docs | Is help available in context? |

---

## Common Violations by Heuristic

### Most Frequent Violations

| Heuristic | Common Violation |
|-----------|------------------|
| #1 Status | No loading indicator |
| #3 Control | No undo after destructive action |
| #5 Prevention | No confirmation on delete |
| #6 Recognition | Primary navigation hidden behind a menu icon when there is room to show it |
| #9 Error recovery | Generic "Error" message |

### Red Flags to Watch

- Form submits without feedback
- No way to cancel or go back
- Inconsistent button placement
- Jargon in error messages
- Features hidden behind icons only
