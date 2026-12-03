---
description: Interface text as a design dimension (error messages, buttons, form labels, empty, loading and success states, tone), with templates and before and after examples.
---
<!-- Adapted in part from Impeccable (https://github.com/pbakaus/impeccable), Copyright 2025 Paul Bakaus, Apache-2.0. Modified. See NOTICE.md. -->
# UX Writing Guide

Interface text as a design dimension. Every word in a UI is a design decision.

UX writing is not copywriting. It is structural: the words define how people navigate, understand
state and take action. Poor interface text creates the same friction as a broken button.

The code below is example structure written in Tailwind. Restyle it to the project's own tokens.
When the project has its own voice or wording rules, they win over the examples here.

---

## Core Principle

> **Invisible copy**: people shouldn't notice the words. They should just understand what to do.

If people have to stop and think about an error message, a button or a label, the writing needs
work.

---

## Error Messages

Error messages are the most neglected part of interface writing. Done badly, they frustrate people
and erode trust.

### Rules

1. **Clear**: say what happened in plain language
2. **Specific**: avoid generic phrases such as "Something went wrong" or "An error occurred"
3. **Actionable**: tell the person what to do next
4. **Blame the system, not the user**: never "You entered an invalid email"
5. **Appropriate tone**: match the tone to the severity

### Patterns

```html
<!-- Generic, unhelpful -->
<p class="text-red-600">An error occurred. Please try again.</p>

<!-- Specific, actionable -->
<div class="p-4 bg-red-50 border border-red-200 rounded-lg" role="alert">
  <p class="font-medium text-red-800">Couldn't save your changes</p>
  <p class="text-sm text-red-700 mt-1">
    Check your internet connection, then try saving again.
    If the problem continues, <a href="/support" class="underline">contact support</a>.
  </p>
</div>
```

### Error Message Templates

| Error Type | Template |
|-----------|---------|
| Network failure | "Couldn't connect. Check your internet and try again." |
| Validation failure | "Enter a valid [field name], [specific format hint]." |
| Permission denied | "You don't have access to [X]. [Contact an admin / Request access] to get it." |
| Not found | "[Thing] couldn't be found. It may have been moved or deleted." |
| Timeout | "[Action] is taking longer than expected. [Try again / Check back in a moment]." |
| Server error | "We couldn't [action] because of a problem on our end. We're looking into it. Try again in a few minutes." |

---

## Button and CTA Text

The rule: **use specific verbs that match the action**.

### Patterns

| Vague | Specific |
|---------|-----------|
| Submit | Save changes |
| OK | Got it |
| Cancel | Keep editing |
| Yes | Delete forever |
| Next | Review order |
| Click here | View details |
| Learn more | See pricing |
| Get started | Create free account |

```html
<!-- Generic -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg">Submit</button>

<!-- Specific: says exactly what happens -->
<button class="bg-blue-600 text-white px-6 py-3 rounded-lg">Save changes</button>

<!-- Destructive action: specific, with confirmation -->
<button class="bg-red-600 text-white px-6 py-3 rounded-lg">
  Delete this account
</button>
```

### Destructive Actions

Destructive actions need wording that makes the permanence clear:

```html
<!-- Confirmation for an irreversible action -->
<div class="text-center">
  <h2 class="text-lg font-semibold text-gray-900">Delete this project?</h2>
  <p class="text-gray-600 mt-2">
    This will permanently delete "Project Name" and all its files.
    This can't be undone.
  </p>
  <div class="flex gap-3 justify-center mt-6">
    <button class="px-6 py-2 text-gray-700 bg-gray-100 rounded-lg hover:bg-gray-200">
      Keep project
    </button>
    <button class="px-6 py-2 text-white bg-red-600 rounded-lg hover:bg-red-700">
      Yes, delete permanently
    </button>
  </div>
</div>
```

---

## Form Labels and Helper Text

Labels and helper text reduce form abandonment. Every input needs:
1. A visible label (what this field is)
2. Optional helper text (a format hint, why it's needed, or the validation rule)
3. If there is a placeholder, an example rather than a repeat of the label

### Patterns

```html
<!-- Label duplicates placeholder, no helper text -->
<div>
  <label class="text-sm font-medium text-gray-700">Email</label>
  <input type="email" placeholder="Email" class="...">
</div>

<!-- Label + helper text + example placeholder -->
<div class="space-y-1">
  <label class="text-sm font-medium text-gray-900" for="email">
    Work email
  </label>
  <input
    id="email"
    type="email"
    placeholder="name@example.com"
    aria-describedby="email-help"
    class="w-full px-4 py-2.5 border border-gray-300 rounded-lg
           focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
  >
  <p id="email-help" class="text-xs text-gray-500">
    We'll use this to send your invoice and account updates.
  </p>
</div>
```

### Password Field

```html
<div class="space-y-1">
  <label class="text-sm font-medium text-gray-900" for="password">
    Create a password
  </label>
  <input
    id="password"
    type="password"
    aria-describedby="password-help"
    class="w-full px-4 py-2.5 border border-gray-300 rounded-lg ..."
  >
  <p id="password-help" class="text-xs text-gray-500">
    At least 8 characters, including one number.
  </p>
</div>
```

---

## Empty States

Empty states appear when a list, table or grid has no content. They have three jobs:
1. Explain why it's empty
2. Show what belongs here
3. Offer a clear action to fill it

### Patterns

```html
<!-- Unhelpful: informs, doesn't guide -->
<div class="text-center py-12 text-gray-500">
  No items found.
</div>

<!-- Explain + guide + action -->
<div class="text-center py-16">
  <div class="mx-auto w-12 h-12 rounded-full bg-gray-100
              flex items-center justify-center mb-4">
    <!-- Icon -->
  </div>
  <h3 class="text-gray-900 font-semibold">No projects yet</h3>
  <p class="text-gray-500 text-sm mt-1 max-w-xs mx-auto">
    Projects let you organize your work and share it with teammates.
  </p>
  <button class="mt-4 px-4 py-2 bg-blue-600 text-white text-sm rounded-lg">
    Create your first project
  </button>
</div>
```

### Empty State Copy Templates

| Context | Heading | Subtext | CTA |
|---------|---------|---------|-----|
| Empty inbox | You're all caught up | New messages will appear here | (none) |
| No search results | No results for "[query]" | Try different keywords or check the spelling | Clear search |
| Empty cart | Your cart is empty | Browse products to get started | Browse products |
| No team members | Add your team | Invite teammates to work together | Invite someone |
| No notifications | No notifications | We'll let you know when something needs your attention | (none) |

---

## Loading States

Loading states set expectations and reduce perceived wait.

### Rules

1. **Be specific**: "Checking your account..." beats "Loading..."
2. **Acknowledge the wait**: past about 3 seconds, say what's happening
3. **Hold the layout**: use skeletons to prevent layout shift
4. **Show progress**: steps or a progress bar for long operations

### Patterns

```html
<!-- Generic -->
<div class="flex items-center gap-2 text-gray-500">
  <svg class="animate-spin h-4 w-4" aria-hidden="true">...</svg>
  Loading...
</div>

<!-- Specific to the action -->
<div class="flex items-center gap-2 text-gray-500" role="status">
  <svg class="animate-spin h-4 w-4" aria-hidden="true">...</svg>
  Saving your changes...
</div>

<!-- Multi-step with context -->
<div class="text-center" role="status">
  <svg class="animate-spin h-8 w-8 mx-auto text-blue-600" aria-hidden="true">...</svg>
  <p class="mt-3 font-medium text-gray-900">Setting up your account</p>
  <p class="text-sm text-gray-500 mt-1">This usually takes about 30 seconds.</p>
</div>
```

### Loading Copy Templates

| Action | Loading Text |
|--------|-------------|
| Form submit | "Saving changes..." |
| Account creation | "Setting up your account..." |
| File upload | "Uploading [filename]..." |
| Search | "Searching..." |
| Data export | "Preparing your download..." |
| Authentication | "Signing you in..." |
| Payment | "Processing payment..." (never just "Loading...") |

---

## Success States

Success states confirm the action finished and suggest what to do next.

### Patterns

```html
<!-- Incomplete: confirms but doesn't guide -->
<div class="p-4 bg-green-50 border border-green-200 rounded-lg">
  <p class="text-green-800">Saved successfully.</p>
</div>

<!-- Confirms + suggests the next action -->
<div class="p-4 bg-green-50 border border-green-200 rounded-lg flex items-start gap-3" role="status">
  <svg class="h-5 w-5 text-green-600 mt-0.5 flex-shrink-0" aria-hidden="true">...</svg>
  <div>
    <p class="font-medium text-green-800">Profile updated</p>
    <p class="text-sm text-green-700 mt-0.5">
      Your changes are saved.
      <a href="/settings/notifications" class="underline">
        Update notification preferences
      </a>
    </p>
  </div>
</div>
```

---

## Tone Calibration

Match interface tone to the product's personality (or to the project's own voice rules, when it
has them):

| Product Type | Tone | Example |
|-------------|------|---------|
| Enterprise software | Formal, precise | "Changes saved successfully." |
| Developer tools | Direct, technical | "Deployed to production in 23s." |
| Consumer app | Warm, conversational | "You're all set!" |
| Healthcare | Calm, reassuring | "Your information is secure and private." |
| Fintech | Trustworthy, clear | "Payment confirmed. Reference: TXN-1234" |
| Productivity | Efficient, affirming | "Done. 3 items moved to Done." |

---

## Anti-Patterns

| Anti-Pattern | Problem | Fix |
|-------------|---------|-----|
| "Please wait..." | Passive, sets no expectation | "Saving your changes..." |
| "Error: 404" | Jargon, not actionable | "That page doesn't exist. Go back to Home." |
| "Click here" | Meaningless out of context and to screen readers | "View details" or "Read the full report" |
| "Lorem ipsum" in wireframes | Hides writing problems | Use realistic copy in wireframes |
| All caps for emphasis | Aggressive | Use weight or colour instead |
| Passive voice | Vague about who did what | Active voice: "We couldn't find your order" |
| Walls of text in error messages | Ignored | Keep to about two sentences; link to more if needed |
| Jargon | Excludes people | Plain-language alternatives almost always exist |

---

## Related

- [hardening-patterns.md](hardening-patterns.md): edge-case resilience and error recovery
- [fatal_flaws.md](fatal_flaws.md): missing states as fatal flaws
- [validation_protocol.md](validation_protocol.md): the full review loop
