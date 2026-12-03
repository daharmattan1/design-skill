---
description: User flow notation, decision points, swimlanes, error and edge states, entry and exit points, and a template for writing a flow down.
---

# User Flow Notation System

Depth for this skill's structure work (`../../structure.md`): standard notation, swimlanes, decision
points, and error states.

---

## Standard Shape Notation

Flowchart shapes follow ISO 5807 conventions, widely used in Lucidchart, Figma, and Miro.

### Shape Reference

| Shape | Name | Meaning | When to Use |
|-------|------|---------|-------------|
| ⬭ Oval | Terminator | Start or end of flow | Entry/exit points |
| ▭ Rectangle | Process | Action or step | Screens, user actions |
| ◇ Diamond | Decision | Yes/No question | Branching logic |
| ▱ Parallelogram | Data | Input/output | Form submissions, data entry |
| → Arrow | Connector | Flow direction | Link steps |
| ○ Circle | Connector | Jump point | Connect separate sections |
| 📄 Document | Document | File/document | Exported files, reports |
| ⬡ Hexagon | Preparation | Setup step | Data loading, initialization |

### ASCII Representation for Text-Based Flows

```
[Oval]       (Start/End)
[Rectangle]  Process step
<Diamond>    Decision point
{Data}       Input/output
-->          Flow direction
(Circle)     Jump connector
```

---

## Decision Point Notation

### Binary Decision Pattern

```
                    ┌──────────────┐
                    │   Condition  │
                    │   <Diamond>  │
                    └──────┬───────┘
                           │
              ┌────────────┴────────────┐
              │                         │
          [Yes/True]               [No/False]
              │                         │
              ▼                         ▼
       ┌──────────┐              ┌──────────┐
       │  Path A  │              │  Path B  │
       └──────────┘              └──────────┘
```

### Multi-Branch Decision

```
                    ┌──────────────┐
                    │ User Role?   │
                    └──────┬───────┘
                           │
         ┌─────────────────┼─────────────────┐
         │                 │                 │
      [Admin]          [Editor]          [Viewer]
         │                 │                 │
         ▼                 ▼                 ▼
   ┌──────────┐     ┌──────────┐     ┌──────────┐
   │ Admin    │     │ Editor   │     │ View-only│
   │ Dashboard│     │ Dashboard│     │ Dashboard│
   └──────────┘     └──────────┘     └──────────┘
```

### Decision Label Conventions

| Label Style | When to Use | Example |
|-------------|-------------|---------|
| Yes/No | Binary conditions | "Is logged in?" |
| True/False | Boolean checks | "Has permission?" |
| Specific values | Multi-way branch | "Admin/Editor/Viewer" |
| Conditions | Complex logic | "Cart > $100", "First visit" |

---

## Swimlane Patterns

### Two-Actor Swimlane (User + System)

```
┌──────────────────────┬──────────────────────┐
│        USER          │        SYSTEM        │
├──────────────────────┼──────────────────────┤
│                      │                      │
│  (Start)             │                      │
│     │                │                      │
│     ▼                │                      │
│  [Click Login]       │                      │
│     │                │                      │
│     │────────────────┼──────────▶           │
│                      │  [Show Login Form]   │
│                      │         │            │
│                      ◀─────────┤            │
│  [Enter Credentials] │                      │
│     │                │                      │
│     │────────────────┼──────────▶           │
│                      │  [Validate]          │
│                      │      │               │
│                      │  <Valid?>            │
│                      │      │               │
│              ┌───────┼──────┴───────┐       │
│              │       │              │       │
│          [Yes]       │          [No]        │
│              │       │              │       │
│  [See Dashboard] ◀───┤              │       │
│                      │  [Show Error]────▶   │
│                      │              │       │
│  [Correct & Retry] ◀─┼──────────────┤       │
│                      │                      │
└──────────────────────┴──────────────────────┘
```

### Three-Actor Swimlane (User + System + Admin)

```
┌────────────────┬────────────────┬────────────────┐
│      USER      │     SYSTEM     │     ADMIN      │
├────────────────┼────────────────┼────────────────┤
│                │                │                │
│  [Submit Form] │                │                │
│       │        │                │                │
│       │────────┼───────▶        │                │
│                │  [Validate]    │                │
│                │      │         │                │
│                │  <Approved?>   │                │
│                │      │         │                │
│            ┌───┼──────┴─────────┼───┐            │
│            │   │                │   │            │
│        [Yes]   │            [No]│   │            │
│            │   │                │   │            │
│  [Confirmed]◀──┤                │   │            │
│                │  [Flag for     │   │            │
│                │   Review] ─────┼───┼──▶         │
│                │                │   │ [Review]   │
│                │                │   │    │       │
│                │                │   │ <Approve?> │
│                │                │   │    │       │
│                │           ┌────┼───┼────┴───┐   │
│                │           │    │   │        │   │
│                │       [Yes]    │   │    [No]│   │
│                │           │    │   │        │   │
│  [Notified] ◀──┼───────────┤    │   │        │   │
│                │  [Rejected] ◀──┼───┼────────┤   │
│                │                │                │
└────────────────┴────────────────┴────────────────┘
```

### Swimlane Best Practices

**DO:**
- Label each lane clearly
- Show cross-lane interactions with arrows
- Include timing notes for async processes
- Document handoff points explicitly

**DON'T:**
- Create more than 4 lanes (becomes unreadable)
- Leave handoffs implicit
- Skip system responses

---

## Error State Documentation

### Error State Pattern

Every error state must document:
1. **Trigger** - What causes the error
2. **Display** - What user sees
3. **Recovery** - How to fix it
4. **Prevention** - How to avoid it

```
┌───────────────┐     ┌───────────────┐
│    Action     │────▶│   <Error?>    │
└───────────────┘     └───────┬───────┘
                              │
              ┌───────────────┴───────────────┐
              │                               │
          [No Error]                     [Error]
              │                               │
              ▼                               ▼
       ┌──────────┐              ┌────────────────────┐
       │ Success  │              │    Error Screen    │
       │ Screen   │              │                    │
       └──────────┘              │ • Error message    │
                                 │ • Recovery action  │
                                 │ • Support contact  │
                                 └────────┬───────────┘
                                          │
                                          ▼
                                 ┌────────────────────┐
                                 │   <Can Retry?>     │
                                 └────────┬───────────┘
                                          │
                              ┌───────────┴───────────┐
                              │                       │
                          [Yes]                    [No]
                              │                       │
                              ▼                       ▼
                       ┌──────────┐          ┌────────────┐
                       │ [Action] │          │ [Exit/Help]│
                       │ (Retry)  │          │            │
                       └──────────┘          └────────────┘
```

### Error Documentation Template

```markdown
## Error: [Error Name]

**Trigger:** [What causes this error]
**Frequency:** [Common/Rare/Edge case]

**User sees:**
- Error message: "[Exact message text]"
- Visual indicator: [Red banner/Inline/Modal]
- Location: [Where on screen]

**Recovery path:**
1. [Step 1]
2. [Step 2]
3. [Return to flow at: [step name]]

**Prevention:**
- [Validation that prevents this]
- [UX pattern that guides away from error]
```

### Common Error Types to Document

| Error Type | Example | Must Include |
|------------|---------|--------------|
| Validation | Invalid email format | Inline error, correct format example |
| Permission | Not authorized | Explanation, request access path |
| Not found | 404 page | Search, navigation options |
| Timeout | Request failed | Retry button, contact support |
| Conflict | Already exists | View existing, rename option |
| System | Server error | Apology, status page link |

---

## Edge Case Documentation

### Edge Case Categories

| Category | Examples |
|----------|----------|
| **Empty state** | No data, first-time user, search with no results |
| **Maximum state** | Max items reached, storage full, rate limited |
| **Permission** | Unauthorized, expired session, role mismatch |
| **Timing** | Timeout, concurrent edit, stale data |
| **Data** | Missing required, invalid format, duplicate |

### Edge Case Flow Pattern

```
┌─────────────┐
│   Start     │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│  <Has Data?>    │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
  [Yes]      [No]
    │         │
    ▼         ▼
┌────────┐  ┌────────────────┐
│ Normal │  │   Empty State  │
│  Flow  │  │                │
└────────┘  │ • Explanation  │
            │ • CTA to add   │
            │ • Example data │
            └────────────────┘
```

### Edge Case Documentation Template

```markdown
## Edge Case: [Name]

**Scenario:** [When this occurs]
**Likelihood:** [Common/Rare/Edge]

**User context:**
- [What user was trying to do]
- [What they expected]

**System state:**
- [Data state]
- [Permission state]

**Display:**
- [What user sees]
- [Screen/component affected]

**User options:**
1. [Option 1]
2. [Option 2]

**Flow continues at:** [Step name]
```

---

## Entry/Exit Point Rules

### Entry Points

Every flow must document:
- **Primary entry** - Main way users arrive
- **Secondary entries** - Deep links, bookmarks, redirects
- **Return entries** - Coming back from other flows

```
Entry Points for Checkout Flow:
─────────────────────────────────
┌───────────────┐
│  "Buy Now"    │──────────▶ [Product Page Entry]
│   button      │
└───────────────┘

┌───────────────┐
│  Cart icon    │──────────▶ [Cart Entry]
│               │
└───────────────┘

┌───────────────┐
│  /checkout    │──────────▶ [Direct Link Entry]
│  URL          │            (Validate cart first)
└───────────────┘
```

### Exit Points

Every flow must document:
- **Success exit** - Flow completed successfully
- **Abandon exit** - User leaves intentionally
- **Error exit** - Flow cannot continue
- **Redirect exit** - Sent to different flow

```
Exit Points for Checkout Flow:
─────────────────────────────────

┌───────────────┐
│ [Order        │
│  Confirmation]│──────────▶ Success Exit
└───────────────┘            → Email confirmation sent
                             → Redirect to order history

┌───────────────┐
│ [X] Close     │──────────▶ Abandon Exit
│               │            → Save cart
└───────────────┘            → Return to shopping

┌───────────────┐
│ Payment       │──────────▶ Error Exit
│ Declined      │            → Show retry options
└───────────────┘            → Save cart for later
```

---

## Flow Documentation Checklist

Before considering a flow complete:

### Structure
- [ ] Start point clearly marked
- [ ] All end points documented
- [ ] Every screen/step connected (no orphans)
- [ ] Decision points have all branches

### States
- [ ] Happy path documented
- [ ] Error states for each action
- [ ] Empty states where applicable
- [ ] Maximum/edge states

### Transitions
- [ ] All arrows labeled with triggers
- [ ] Conditional logic documented
- [ ] Timing considerations noted
- [ ] Data passed between steps listed

### Completeness
- [ ] Entry points documented
- [ ] Exit points documented
- [ ] Edge cases identified
- [ ] Multi-actor handoffs clear

---

## Output Format Template

When specifying user flows:

```markdown
## Flow: [Flow Name]

### Overview
**Purpose:** [What user accomplishes]
**Actors:** [User roles involved]
**Entry points:** [How users enter]
**Success criteria:** [What defines completion]

### Flow Diagram
[ASCII diagram or description]

### Steps

#### Step 1: [Step Name]
**Actor:** [Who performs]
**Action:** [What they do]
**System response:** [What happens]
**Branches:** [If applicable]
**Errors:** [Possible errors]

#### Step 2: [Step Name]
...

### Error States
| Error | Trigger | Display | Recovery |
|-------|---------|---------|----------|
| [Name] | [Cause] | [Message] | [How to fix] |

### Edge Cases
| Case | Condition | Handling |
|------|-----------|----------|
| [Name] | [When] | [What happens] |
```
