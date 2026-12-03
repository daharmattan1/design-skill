---
description: WCAG 2.2 AA requirements, contrast, keyboard, ARIA patterns by component, screen-reader utilities, reduced motion and a testing checklist for web UI.
---
# Accessibility Guide

WCAG 2.2 AA requirements and ARIA patterns for web components, so designs work for everyone who
uses them.

The code below is example structure written in Tailwind. Restyle it to the project's own tokens
and classes; the colours and class names here are not a look to adopt.

---

## Core Requirements (WCAG 2.2 AA)

### 1. Perceivable

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| **Text contrast** | 4.5:1 minimum | Use a contrast checker |
| **Large text contrast** | 3:1 minimum (18pt/24px+, or 14pt/about 18.7px bold) | Applies to headings |
| **UI component contrast** | 3:1 minimum against adjacent colours | Buttons, inputs, icons |
| **Non-text content** | Alt text required | `alt=""` for decorative images |
| **Audio/video** | Captions required | Provide transcripts |

### 2. Operable

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| **Keyboard navigation** | All functions keyboard-accessible | Tab order, Enter/Space activation |
| **Focus visible** | Clear focus indicators | e.g. `focus-visible:ring-2 focus-visible:ring-blue-500` |
| **No keyboard traps** | Users can navigate away | Test Tab and Shift+Tab |
| **Skip links** | Skip to main content | First focusable element |
| **Touch targets** | 24×24 CSS px minimum (AA); 44×44px recommended | Adequate tap areas |
| **Timing** | Adjustable or extendable | No strict time limits |

### 3. Understandable

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| **Language** | Declare page language | `<html lang="en">` |
| **Consistent navigation** | Same location across pages | Header, footer, nav consistent |
| **Error identification** | Clear error messages | Describe what went wrong |
| **Labels** | All inputs have labels | `<label for="id">` |

### 4. Robust

| Requirement | Standard | Implementation |
|-------------|----------|----------------|
| **Valid HTML** | Parseable markup | Close tags, unique IDs |
| **Name, Role, Value** | Assistive tech compatibility | Semantic HTML + ARIA |

---

## Color Contrast

### Checking Contrast

**Tools:**
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [Colour Contrast Analyser](https://www.tpgi.com/color-contrast-checker/)
- Browser DevTools (Lighthouse audit)

### Example Combinations

Ratios below are computed from Tailwind v3's hex values and rounded; Tailwind v4's OKLCH palette
shifts them a little.

```css
/* Text on white */
--text-primary: #111827;    /* gray-900 on white: about 17.7:1 (AAA) */
--text-secondary: #4B5563;  /* gray-600 on white: about 7.6:1 (AAA) */
--text-muted: #6B7280;      /* gray-500 on white: about 4.8:1 (AA for normal text) */

/* Button combinations */
--btn-primary-bg: #2563EB;   /* blue-600 */
--btn-primary-text: #FFFFFF; /* about 5.2:1 */

/* Danger combinations */
--btn-danger-bg: #DC2626;    /* red-600 */
--btn-danger-text: #FFFFFF;  /* about 4.8:1 */
```

### Tailwind Example Combinations

| Background | Text | Ratio (about) | Level |
|------------|------|-------|-------|
| `white` | `gray-900` | 17.7:1 | AAA |
| `white` | `gray-700` | 10.3:1 | AAA |
| `white` | `gray-600` | 7.6:1 | AAA |
| `white` | `gray-500` | 4.8:1 | AA |
| `blue-600` | `white` | 5.2:1 | AA |
| `gray-900` | `white` | 17.7:1 | AAA |
| `gray-100` | `gray-900` | 16.1:1 | AAA |

---

## Keyboard Navigation

### Focus Order

```html
<!-- Natural tab order follows DOM order -->
<header><!-- Tab 1: Logo link --></header>
<nav><!-- Tab 2-5: Nav links --></nav>
<main>
  <!-- Tab 6+: Main content -->
  <button>First action</button>
  <button>Second action</button>
</main>
<footer><!-- Last: Footer links --></footer>
```

### Focus Indicators

```html
<!-- Always visible focus ring (keyboard focus) -->
<button class="px-4 py-2 bg-blue-600 text-white rounded-lg
               focus:outline-none focus-visible:ring-2 focus-visible:ring-blue-500 focus-visible:ring-offset-2">
  Click me
</button>

<!-- Custom focus for dark backgrounds -->
<button class="px-4 py-2 bg-gray-900 text-white rounded-lg
               focus:outline-none focus-visible:ring-2 focus-visible:ring-white focus-visible:ring-offset-2 focus-visible:ring-offset-gray-900">
  Dark button
</button>
```

### Skip Link

```html
<!-- First element in body -->
<a href="#main-content"
   class="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4
          focus:z-50 focus:px-4 focus:py-2 focus:bg-blue-600 focus:text-white focus:rounded-lg">
  Skip to main content
</a>

<!-- Main content target -->
<main id="main-content" tabindex="-1">
  <!-- Content here -->
</main>
```

### Keyboard Interactions

| Component | Keys | Action |
|-----------|------|--------|
| **Button** | Enter, Space | Activate |
| **Link** | Enter | Navigate |
| **Checkbox** | Space | Toggle |
| **Radio** | Arrow keys | Select option |
| **Select** | Arrow keys, Enter | Navigate and select |
| **Tab** | Arrow keys | Switch tabs |
| **Modal** | Escape | Close |
| **Menu** | Arrow keys, Enter, Escape | Navigate, select, close |

---

## ARIA Patterns by Component

### Buttons

```html
<!-- Standard button -->
<button type="button">Click me</button>

<!-- Icon button (needs label) -->
<button type="button" aria-label="Close dialog">
  <svg aria-hidden="true">...</svg>
</button>

<!-- Toggle button -->
<button type="button" aria-pressed="false">
  Bold
</button>

<!-- Loading button -->
<button type="button" aria-busy="true" aria-live="polite">
  <span class="sr-only">Loading</span>
  <svg class="animate-spin" aria-hidden="true">...</svg>
  Saving...
</button>
```

### Form Inputs

```html
<!-- Required field -->
<label for="email">Email <span aria-hidden="true">*</span></label>
<input
  type="email"
  id="email"
  name="email"
  required
  aria-required="true"
/>

<!-- Field with error -->
<label for="password">Password</label>
<input
  type="password"
  id="password"
  name="password"
  aria-invalid="true"
  aria-describedby="password-error"
/>
<p id="password-error" class="text-red-600 text-sm" role="alert">
  Password must be at least 8 characters.
</p>

<!-- Field with description -->
<label for="username">Username</label>
<input
  type="text"
  id="username"
  name="username"
  aria-describedby="username-help"
/>
<p id="username-help" class="text-gray-500 text-sm">
  Only letters, numbers, and underscores.
</p>
```

### Modal / Dialog

```html
<!-- Modal structure -->
<div
  role="dialog"
  aria-modal="true"
  aria-labelledby="modal-title"
  aria-describedby="modal-description"
>
  <h2 id="modal-title">Confirm Delete</h2>
  <p id="modal-description">
    Are you sure you want to delete this item? This action cannot be undone.
  </p>

  <button type="button">Cancel</button>
  <button type="button">Delete</button>
</div>

<!-- Focus trap (JS required) -->
<!-- On open: Focus first focusable element -->
<!-- Tab cycles within modal only -->
<!-- On close: Return focus to trigger element -->
```

### Tabs

```html
<div>
  <!-- Tab list -->
  <div role="tablist" aria-label="Account settings">
    <button
      role="tab"
      id="tab-1"
      aria-selected="true"
      aria-controls="panel-1"
      tabindex="0"
    >
      Profile
    </button>
    <button
      role="tab"
      id="tab-2"
      aria-selected="false"
      aria-controls="panel-2"
      tabindex="-1"
    >
      Security
    </button>
  </div>

  <!-- Tab panels -->
  <div
    role="tabpanel"
    id="panel-1"
    aria-labelledby="tab-1"
    tabindex="0"
  >
    Profile content...
  </div>
  <div
    role="tabpanel"
    id="panel-2"
    aria-labelledby="tab-2"
    tabindex="0"
    hidden
  >
    Security content...
  </div>
</div>
```

### Accordion

```html
<div>
  <h3>
    <button
      type="button"
      id="accordion-button-1"
      aria-expanded="true"
      aria-controls="accordion-content-1"
      class="w-full text-left"
    >
      Section 1
    </button>
  </h3>
  <div
    id="accordion-content-1"
    role="region"
    aria-labelledby="accordion-button-1"
  >
    Content for section 1...
  </div>
</div>
```

### Menu / Dropdown

```html
<div>
  <button
    type="button"
    aria-haspopup="true"
    aria-expanded="false"
    aria-controls="dropdown-menu"
  >
    Options
  </button>

  <ul
    id="dropdown-menu"
    role="menu"
    aria-orientation="vertical"
    hidden
  >
    <li role="none">
      <a href="/edit" role="menuitem">Edit</a>
    </li>
    <li role="none">
      <a href="/delete" role="menuitem">Delete</a>
    </li>
  </ul>
</div>
```

### Alert / Notification

```html
<!-- Static alert -->
<div role="alert">
  <strong>Error:</strong> Please fix the errors below.
</div>

<!-- Dynamic, non-urgent update (appears after action) -->
<div
  role="status"
  aria-live="polite"
  aria-atomic="true"
>
  <!-- Content inserted dynamically -->
</div>

<!-- Urgent alert -->
<div
  role="alert"
  aria-live="assertive"
>
  Your session will expire in 2 minutes.
</div>
```

### Progress

```html
<!-- Determinate progress -->
<div
  role="progressbar"
  aria-valuenow="65"
  aria-valuemin="0"
  aria-valuemax="100"
  aria-label="Upload progress"
>
  <div style="width: 65%"></div>
</div>

<!-- Indeterminate progress -->
<div
  role="progressbar"
  aria-label="Loading"
>
  <!-- Spinner animation -->
</div>
```

### Data Table

```html
<table>
  <caption class="sr-only">User accounts</caption>
  <thead>
    <tr>
      <th scope="col">Name</th>
      <th scope="col">Email</th>
      <th scope="col">Role</th>
      <th scope="col">
        <span class="sr-only">Actions</span>
      </th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Jane Cooper</th>
      <td>jane@example.com</td>
      <td>Admin</td>
      <td>
        <button aria-label="Edit Jane Cooper">Edit</button>
      </td>
    </tr>
  </tbody>
</table>
```

---

## Screen Reader Utilities

### Visually Hidden Content

```html
<!-- Screen reader only text -->
<span class="sr-only">Opens in new tab</span>
```

```css
/* What Tailwind's sr-only class does */
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border-width: 0;
}
```

### Hide from Screen Readers

```html
<!-- Decorative images -->
<img src="decoration.svg" alt="" aria-hidden="true">

<!-- Icon with visible label -->
<button>
  <svg aria-hidden="true">...</svg>
  Delete
</button>
```

### Live Regions

```html
<!-- Polite: Announced at next opportunity -->
<div aria-live="polite">
  <!-- Dynamic content updates -->
</div>

<!-- Assertive: Announced immediately -->
<div aria-live="assertive">
  <!-- Urgent messages -->
</div>

<!-- Status role (implicit polite) -->
<div role="status">
  3 items in cart
</div>
```

---

## Reduced Motion

### Respecting User Preferences

```css
/* Default: animations enabled */
.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}

/* Reduced motion: disable or simplify */
@media (prefers-reduced-motion: reduce) {
  .animate-fade-in {
    animation: none;
  }

  /* Or use instant transitions */
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

### Tailwind Implementation

```html
<!-- Motion-safe animations (only animate if user allows) -->
<div class="motion-safe:animate-bounce">
  Bounces only if reduced motion is not preferred
</div>

<!-- Motion-reduce animations (animate when reduced motion preferred) -->
<div class="motion-reduce:animate-none">
  No animation when reduced motion is preferred
</div>
```

---

## Testing Checklist

Mark each item pass, fail or not checked. An item you could not test is "not checked", never a
fail.

### Manual Testing

- [ ] **Keyboard only:** Navigate entire page with Tab, Shift+Tab, Enter, Space, Escape
- [ ] **Focus visible:** All focusable elements have visible focus indicators
- [ ] **Skip link:** Skip to main content link works
- [ ] **Screen reader:** Test with VoiceOver (Mac) or NVDA (Windows)
- [ ] **Zoom:** Content readable at 200% zoom
- [ ] **Color contrast:** Normal text at least 4.5:1; large text and non-text UI at least 3:1
- [ ] **Reduced motion:** Animations respect `prefers-reduced-motion`

### Automated Testing

- [ ] **Lighthouse:** Run accessibility audit
- [ ] **axe DevTools:** Install browser extension and scan
- [ ] **WAVE:** Run WAVE evaluation tool

### Screen Reader Commands

**VoiceOver (Mac):**
- `Cmd + F5` - Toggle VoiceOver
- `Ctrl + Option + Arrow keys` - Navigate
- `Ctrl + Option + Space` - Activate

**NVDA (Windows):**
- `Insert + Space` - Toggle forms mode
- `Tab` - Navigate focusable elements
- `Arrow keys` - Browse content

---

## Common Mistakes to Avoid

| Mistake | Problem | Fix |
|---------|---------|-----|
| Missing alt text | Images not announced | Add descriptive `alt` |
| `tabindex > 0` | Disrupts tab order | Use 0 or -1 only |
| Click handlers on divs | Not keyboard accessible | Use `<button>` |
| Color-only meaning | Colorblind users miss info | Add icons or text |
| Auto-playing media | Disorienting | User-initiated only |
| Low contrast text | Hard to read | Meet 4.5:1 (3:1 for large text) |
| Missing form labels | Inputs not announced | Use `<label for>` |
| Removing focus outline | Users lose position | Style it, don't remove it |

---

## Quick Reference

### Essential ARIA States

| Attribute | Purpose | Example |
|-----------|---------|---------|
| `aria-expanded` | Toggle state | Accordion, dropdown |
| `aria-selected` | Selection state | Tabs, listbox |
| `aria-checked` | Check state | Checkbox, switch |
| `aria-pressed` | Toggle button | Bold button |
| `aria-invalid` | Validation state | Form errors |
| `aria-disabled` | Disabled state | Disabled button |
| `aria-hidden` | Hide from AT | Decorative icons |
| `aria-busy` | Loading state | Async operations |

### Essential ARIA Properties

| Attribute | Purpose | Example |
|-----------|---------|---------|
| `aria-label` | Accessible name | Icon buttons |
| `aria-labelledby` | Reference visible label | Modal title |
| `aria-describedby` | Reference description | Error messages |
| `aria-controls` | Reference controlled element | Tab panels |
| `aria-live` | Dynamic content | Notifications |
| `aria-haspopup` | Popup indicator | Dropdown trigger |
