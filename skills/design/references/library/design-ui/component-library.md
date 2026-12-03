---
description: A catalogue of 25+ web components in HTML and Tailwind, each with variants, accessibility notes and responsive behaviour.
---
# Component Library

A library of starting structures and worked examples. Nothing here is a rule. Restyle every component to the project's own tokens and components; if the project has none, treat these as scaffolding and design from the subject.

25+ production-ready web components with Tailwind CSS. Each component includes variants, accessibility requirements, and responsive behavior.

---

## Component Architecture

All components follow this pattern:

```typescript
// Recommended: Class Variance Authority (CVA) for variants
import { cva, type VariantProps } from "class-variance-authority";

const componentVariants = cva(
  "base-classes-here",
  {
    variants: {
      variant: { default: "...", secondary: "..." },
      size: { sm: "...", md: "...", lg: "..." }
    },
    defaultVariants: { variant: "default", size: "md" }
  }
);
```

---

## Form Components

### Text Input

```html
<!-- Default -->
<div>
  <label for="email" class="block text-sm font-medium text-gray-700 mb-1">
    Email address
  </label>
  <input
    type="email"
    id="email"
    name="email"
    class="block w-full px-4 py-3 rounded-lg border border-gray-300
           focus:ring-2 focus:ring-blue-500 focus:border-blue-500
           placeholder:text-gray-400 transition-colors"
    placeholder="you@example.com"
  />
</div>

<!-- With Error -->
<div>
  <label for="email-error" class="block text-sm font-medium text-gray-700 mb-1">
    Email address
  </label>
  <input
    type="email"
    id="email-error"
    name="email"
    aria-invalid="true"
    aria-describedby="email-error-msg"
    class="block w-full px-4 py-3 rounded-lg border-2 border-red-500
           focus:ring-2 focus:ring-red-500 focus:border-red-500
           placeholder:text-gray-400 transition-colors"
    placeholder="you@example.com"
  />
  <p id="email-error-msg" class="mt-1 text-sm text-red-600">
    Please enter a valid email address.
  </p>
</div>

<!-- Disabled -->
<input
  type="email"
  disabled
  class="block w-full px-4 py-3 rounded-lg border border-gray-200
         bg-gray-50 text-gray-500 cursor-not-allowed"
  placeholder="you@example.com"
/>
```

**Accessibility:** Always pair with `<label>`, use `aria-invalid` and `aria-describedby` for errors.

---

### Textarea

```html
<div>
  <label for="message" class="block text-sm font-medium text-gray-700 mb-1">
    Message
  </label>
  <textarea
    id="message"
    name="message"
    rows="4"
    class="block w-full px-4 py-3 rounded-lg border border-gray-300
           focus:ring-2 focus:ring-blue-500 focus:border-blue-500
           placeholder:text-gray-400 resize-y transition-colors"
    placeholder="Your message..."
  ></textarea>
  <p class="mt-1 text-sm text-gray-500">Max 500 characters</p>
</div>
```

---

### Select

```html
<div>
  <label for="country" class="block text-sm font-medium text-gray-700 mb-1">
    Country
  </label>
  <select
    id="country"
    name="country"
    class="block w-full px-4 py-3 rounded-lg border border-gray-300
           focus:ring-2 focus:ring-blue-500 focus:border-blue-500
           bg-white transition-colors appearance-none
           bg-[url('data:image/svg+xml;charset=utf-8,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20fill%3D%22none%22%20viewBox%3D%220%200%2020%2020%22%3E%3Cpath%20stroke%3D%22%236B7280%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%20stroke-width%3D%221.5%22%20d%3D%22m6%208%204%204%204-4%22%2F%3E%3C%2Fsvg%3E')]
           bg-[length:1.5rem_1.5rem] bg-[right_0.5rem_center] bg-no-repeat pr-10"
  >
    <option value="">Select a country</option>
    <option value="us">United States</option>
    <option value="uk">United Kingdom</option>
    <option value="ca">Canada</option>
  </select>
</div>
```

---

### Checkbox

```html
<!-- Single Checkbox -->
<div class="flex items-start gap-3">
  <input
    type="checkbox"
    id="terms"
    name="terms"
    class="mt-1 h-5 w-5 rounded border-gray-300 text-blue-600
           focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
  />
  <label for="terms" class="text-sm text-gray-700">
    I agree to the <a href="/terms" class="text-blue-600 hover:underline">Terms of Service</a>
  </label>
</div>

<!-- Checkbox Group -->
<fieldset>
  <legend class="text-sm font-medium text-gray-700 mb-3">Notifications</legend>
  <div class="space-y-3">
    <div class="flex items-center gap-3">
      <input type="checkbox" id="email-notif" name="notifications" value="email"
             class="h-5 w-5 rounded border-gray-300 text-blue-600 focus:ring-2 focus:ring-blue-500" />
      <label for="email-notif" class="text-sm text-gray-700">Email</label>
    </div>
    <div class="flex items-center gap-3">
      <input type="checkbox" id="sms-notif" name="notifications" value="sms"
             class="h-5 w-5 rounded border-gray-300 text-blue-600 focus:ring-2 focus:ring-blue-500" />
      <label for="sms-notif" class="text-sm text-gray-700">SMS</label>
    </div>
  </div>
</fieldset>
```

---

### Radio Group

```html
<fieldset>
  <legend class="text-sm font-medium text-gray-700 mb-3">Payment method</legend>
  <div class="space-y-3">
    <div class="flex items-center gap-3">
      <input type="radio" id="card" name="payment" value="card" checked
             class="h-5 w-5 border-gray-300 text-blue-600 focus:ring-2 focus:ring-blue-500" />
      <label for="card" class="text-sm text-gray-700">Credit card</label>
    </div>
    <div class="flex items-center gap-3">
      <input type="radio" id="paypal" name="payment" value="paypal"
             class="h-5 w-5 border-gray-300 text-blue-600 focus:ring-2 focus:ring-blue-500" />
      <label for="paypal" class="text-sm text-gray-700">PayPal</label>
    </div>
    <div class="flex items-center gap-3">
      <input type="radio" id="bank" name="payment" value="bank"
             class="h-5 w-5 border-gray-300 text-blue-600 focus:ring-2 focus:ring-blue-500" />
      <label for="bank" class="text-sm text-gray-700">Bank transfer</label>
    </div>
  </div>
</fieldset>
```

---

### Toggle Switch

```html
<label class="relative inline-flex items-center cursor-pointer">
  <input type="checkbox" class="sr-only peer" />
  <div class="w-11 h-6 bg-gray-200 rounded-full peer
              peer-checked:bg-blue-600 peer-focus:ring-4 peer-focus:ring-blue-300
              after:content-[''] after:absolute after:top-0.5 after:left-[2px]
              after:bg-white after:rounded-full after:h-5 after:w-5
              after:transition-all peer-checked:after:translate-x-full">
  </div>
  <span class="ml-3 text-sm font-medium text-gray-700">Dark mode</span>
</label>
```

---

## Buttons

### Button Variants

```html
<!-- Primary -->
<button class="px-6 py-3 bg-blue-600 text-white rounded-lg font-semibold
               hover:bg-blue-700 focus:ring-4 focus:ring-blue-300
               transition-colors">
  Primary Action
</button>

<!-- Secondary -->
<button class="px-6 py-3 bg-gray-100 text-gray-900 rounded-lg font-semibold
               hover:bg-gray-200 focus:ring-4 focus:ring-gray-300
               transition-colors">
  Secondary
</button>

<!-- Outline -->
<button class="px-6 py-3 bg-transparent text-gray-700 rounded-lg font-semibold
               border-2 border-gray-300 hover:border-gray-400 hover:bg-gray-50
               focus:ring-4 focus:ring-gray-300 transition-all">
  Outline
</button>

<!-- Ghost -->
<button class="px-6 py-3 text-gray-700 rounded-lg font-semibold
               hover:bg-gray-100 focus:ring-4 focus:ring-gray-300
               transition-colors">
  Ghost
</button>

<!-- Destructive -->
<button class="px-6 py-3 bg-red-600 text-white rounded-lg font-semibold
               hover:bg-red-700 focus:ring-4 focus:ring-red-300
               transition-colors">
  Delete
</button>

<!-- Disabled -->
<button disabled class="px-6 py-3 bg-gray-200 text-gray-500 rounded-lg font-semibold
                        cursor-not-allowed">
  Disabled
</button>

<!-- Loading -->
<button disabled class="px-6 py-3 bg-blue-600 text-white rounded-lg font-semibold
                        flex items-center gap-2 cursor-wait">
  <svg class="animate-spin h-5 w-5" viewBox="0 0 24 24">
    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" fill="none"/>
    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"/>
  </svg>
  Loading...
</button>
```

### Button Sizes

```html
<!-- Small -->
<button class="px-3 py-1.5 text-sm bg-blue-600 text-white rounded-md font-medium
               hover:bg-blue-700 transition-colors">
  Small
</button>

<!-- Medium (Default) -->
<button class="px-6 py-3 bg-blue-600 text-white rounded-lg font-semibold
               hover:bg-blue-700 transition-colors">
  Medium
</button>

<!-- Large -->
<button class="px-8 py-4 text-lg bg-blue-600 text-white rounded-lg font-semibold
               hover:bg-blue-700 transition-colors">
  Large
</button>

<!-- Icon Only -->
<button class="p-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
        aria-label="Settings">
  <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
          d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"/>
    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
          d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/>
  </svg>
</button>
```

---

## Feedback Components

### Alert / Banner

```html
<!-- Info -->
<div class="p-4 bg-blue-50 border border-blue-200 rounded-lg flex items-start gap-3" role="alert">
  <svg class="h-5 w-5 text-blue-600 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
    <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"/>
  </svg>
  <div>
    <p class="font-medium text-blue-800">Information</p>
    <p class="text-sm text-blue-700">A new software update is available.</p>
  </div>
</div>

<!-- Success -->
<div class="p-4 bg-green-50 border border-green-200 rounded-lg flex items-start gap-3" role="alert">
  <svg class="h-5 w-5 text-green-600 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
    <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/>
  </svg>
  <div>
    <p class="font-medium text-green-800">Success</p>
    <p class="text-sm text-green-700">Your changes have been saved.</p>
  </div>
</div>

<!-- Warning -->
<div class="p-4 bg-yellow-50 border border-yellow-200 rounded-lg flex items-start gap-3" role="alert">
  <svg class="h-5 w-5 text-yellow-600 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
    <path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/>
  </svg>
  <div>
    <p class="font-medium text-yellow-800">Warning</p>
    <p class="text-sm text-yellow-700">Your subscription expires in 3 days.</p>
  </div>
</div>

<!-- Error -->
<div class="p-4 bg-red-50 border border-red-200 rounded-lg flex items-start gap-3" role="alert">
  <svg class="h-5 w-5 text-red-600 mt-0.5 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
    <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd"/>
  </svg>
  <div>
    <p class="font-medium text-red-800">Error</p>
    <p class="text-sm text-red-700">There was an error processing your request.</p>
  </div>
</div>
```

---

### Toast / Notification

```html
<!-- Toast Container (fixed position) -->
<div class="fixed bottom-4 right-4 z-50 space-y-2">
  <!-- Individual Toast -->
  <div class="bg-white border border-gray-200 rounded-lg shadow-lg p-4 flex items-start gap-3 max-w-sm
              animate-in slide-in-from-right duration-300">
    <svg class="h-5 w-5 text-green-600 flex-shrink-0" fill="currentColor" viewBox="0 0 20 20">
      <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/>
    </svg>
    <div class="flex-1">
      <p class="font-medium text-gray-900">Saved successfully</p>
      <p class="text-sm text-gray-600">Your changes have been saved.</p>
    </div>
    <button class="text-gray-400 hover:text-gray-600" aria-label="Dismiss">
      <svg class="h-5 w-5" fill="currentColor" viewBox="0 0 20 20">
        <path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/>
      </svg>
    </button>
  </div>
</div>
```

---

### Badge

```html
<!-- Default -->
<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800">
  Badge
</span>

<!-- Primary -->
<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
  New
</span>

<!-- Success -->
<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
  Active
</span>

<!-- Warning -->
<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800">
  Pending
</span>

<!-- Error -->
<span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800">
  Failed
</span>

<!-- With Dot -->
<span class="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
  <span class="h-1.5 w-1.5 rounded-full bg-green-600"></span>
  Online
</span>
```

---

### Progress Bar

```html
<!-- Simple -->
<div class="w-full bg-gray-200 rounded-full h-2">
  <div class="bg-blue-600 h-2 rounded-full" style="width: 65%"></div>
</div>

<!-- With Label -->
<div>
  <div class="flex justify-between mb-1">
    <span class="text-sm font-medium text-gray-700">Progress</span>
    <span class="text-sm font-medium text-gray-700">65%</span>
  </div>
  <div class="w-full bg-gray-200 rounded-full h-2.5">
    <div class="bg-blue-600 h-2.5 rounded-full transition-all duration-300" style="width: 65%"></div>
  </div>
</div>

<!-- Indeterminate -->
<div class="w-full bg-gray-200 rounded-full h-2 overflow-hidden">
  <div class="bg-blue-600 h-2 rounded-full w-1/3 animate-[indeterminate_1.5s_ease-in-out_infinite]"></div>
</div>
```

---

## Navigation Components

### Tabs

```html
<div>
  <!-- Tab List -->
  <div class="border-b border-gray-200" role="tablist">
    <nav class="flex gap-8">
      <button role="tab" aria-selected="true" aria-controls="panel-1"
              class="py-4 px-1 border-b-2 border-blue-600 text-blue-600 font-medium text-sm">
        Account
      </button>
      <button role="tab" aria-selected="false" aria-controls="panel-2"
              class="py-4 px-1 border-b-2 border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 font-medium text-sm transition-colors">
        Notifications
      </button>
      <button role="tab" aria-selected="false" aria-controls="panel-3"
              class="py-4 px-1 border-b-2 border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 font-medium text-sm transition-colors">
        Security
      </button>
    </nav>
  </div>

  <!-- Tab Panels -->
  <div id="panel-1" role="tabpanel" class="py-6">
    Account settings content...
  </div>
</div>
```

---

### Breadcrumbs

```html
<nav aria-label="Breadcrumb">
  <ol class="flex items-center gap-2 text-sm">
    <li>
      <a href="/" class="text-gray-500 hover:text-gray-700 transition-colors">Home</a>
    </li>
    <li class="text-gray-400">/</li>
    <li>
      <a href="/products" class="text-gray-500 hover:text-gray-700 transition-colors">Products</a>
    </li>
    <li class="text-gray-400">/</li>
    <li>
      <span class="text-gray-900 font-medium" aria-current="page">Product Name</span>
    </li>
  </ol>
</nav>
```

---

### Pagination

```html
<nav aria-label="Pagination" class="flex items-center gap-1">
  <!-- Previous -->
  <button class="p-2 rounded-lg text-gray-500 hover:bg-gray-100 disabled:opacity-50 disabled:cursor-not-allowed"
          aria-label="Previous page">
    <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"/>
    </svg>
  </button>

  <!-- Page Numbers -->
  <button class="px-4 py-2 rounded-lg bg-blue-600 text-white font-medium" aria-current="page">1</button>
  <button class="px-4 py-2 rounded-lg text-gray-700 hover:bg-gray-100 font-medium">2</button>
  <button class="px-4 py-2 rounded-lg text-gray-700 hover:bg-gray-100 font-medium">3</button>
  <span class="px-2 text-gray-500">...</span>
  <button class="px-4 py-2 rounded-lg text-gray-700 hover:bg-gray-100 font-medium">10</button>

  <!-- Next -->
  <button class="p-2 rounded-lg text-gray-500 hover:bg-gray-100" aria-label="Next page">
    <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
    </svg>
  </button>
</nav>
```

---

## Overlay Components

### Modal / Dialog

```html
<!-- Backdrop -->
<div class="fixed inset-0 bg-black/50 z-40" aria-hidden="true"></div>

<!-- Modal -->
<div role="dialog" aria-modal="true" aria-labelledby="modal-title"
     class="fixed inset-0 z-50 flex items-center justify-center p-4">
  <div class="bg-white rounded-xl shadow-xl max-w-md w-full max-h-[90vh] overflow-auto">
    <!-- Header -->
    <div class="flex items-center justify-between p-6 border-b border-gray-200">
      <h2 id="modal-title" class="text-xl font-semibold text-gray-900">Modal Title</h2>
      <button class="p-2 text-gray-400 hover:text-gray-600 rounded-lg hover:bg-gray-100"
              aria-label="Close modal">
        <svg class="h-5 w-5" fill="currentColor" viewBox="0 0 20 20">
          <path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/>
        </svg>
      </button>
    </div>

    <!-- Body -->
    <div class="p-6">
      <p class="text-gray-600">Modal content goes here...</p>
    </div>

    <!-- Footer -->
    <div class="flex justify-end gap-3 p-6 border-t border-gray-200">
      <button class="px-4 py-2 text-gray-700 hover:bg-gray-100 rounded-lg font-medium">
        Cancel
      </button>
      <button class="px-4 py-2 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700">
        Confirm
      </button>
    </div>
  </div>
</div>
```

**Accessibility:** Trap focus within modal, restore focus on close, handle Escape key.

---

### Dropdown Menu

```html
<div class="relative inline-block">
  <!-- Trigger -->
  <button class="flex items-center gap-2 px-4 py-2 bg-white border border-gray-300 rounded-lg
                 hover:bg-gray-50 focus:ring-2 focus:ring-blue-500"
          aria-haspopup="true" aria-expanded="false">
    Options
    <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/>
    </svg>
  </button>

  <!-- Dropdown -->
  <div class="absolute right-0 mt-2 w-56 bg-white rounded-lg shadow-lg border border-gray-200 z-10"
       role="menu">
    <div class="py-1">
      <a href="#" role="menuitem" class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100">
        Edit
      </a>
      <a href="#" role="menuitem" class="block px-4 py-2 text-sm text-gray-700 hover:bg-gray-100">
        Duplicate
      </a>
      <hr class="my-1 border-gray-200">
      <a href="#" role="menuitem" class="block px-4 py-2 text-sm text-red-600 hover:bg-red-50">
        Delete
      </a>
    </div>
  </div>
</div>
```

---

### Tooltip

```html
<div class="relative inline-block group">
  <button class="p-2 text-gray-500 hover:text-gray-700">
    <svg class="h-5 w-5" fill="currentColor" viewBox="0 0 20 20">
      <path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-8-3a1 1 0 00-.867.5 1 1 0 11-1.731-1A3 3 0 0113 8a3.001 3.001 0 01-2 2.83V11a1 1 0 11-2 0v-1a1 1 0 011-1 1 1 0 100-2zm0 8a1 1 0 100-2 1 1 0 000 2z" clip-rule="evenodd"/>
    </svg>
  </button>

  <!-- Tooltip -->
  <div role="tooltip"
       class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 px-3 py-2
              bg-gray-900 text-white text-sm rounded-lg whitespace-nowrap
              opacity-0 invisible group-hover:opacity-100 group-hover:visible
              transition-all duration-200">
    Helpful information here
    <!-- Arrow -->
    <div class="absolute top-full left-1/2 -translate-x-1/2 border-4 border-transparent border-t-gray-900"></div>
  </div>
</div>
```

---

## Data Display

### Data Table

```html
<div class="overflow-x-auto">
  <table class="min-w-full divide-y divide-gray-200">
    <thead class="bg-gray-50">
      <tr>
        <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
          Name
        </th>
        <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
          Status
        </th>
        <th scope="col" class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
          Role
        </th>
        <th scope="col" class="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider">
          Actions
        </th>
      </tr>
    </thead>
    <tbody class="bg-white divide-y divide-gray-200">
      <tr class="hover:bg-gray-50">
        <td class="px-6 py-4 whitespace-nowrap">
          <div class="flex items-center gap-3">
            <img class="h-10 w-10 rounded-full" src="avatar.jpg" alt="">
            <div>
              <div class="text-sm font-medium text-gray-900">Jane Cooper</div>
              <div class="text-sm text-gray-500">jane@example.com</div>
            </div>
          </div>
        </td>
        <td class="px-6 py-4 whitespace-nowrap">
          <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
            Active
          </span>
        </td>
        <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
          Admin
        </td>
        <td class="px-6 py-4 whitespace-nowrap text-right text-sm">
          <button class="text-blue-600 hover:text-blue-800 font-medium">Edit</button>
        </td>
      </tr>
    </tbody>
  </table>
</div>
```

---

### Avatar

```html
<!-- Sizes -->
<img class="h-8 w-8 rounded-full" src="avatar.jpg" alt="User name">
<img class="h-10 w-10 rounded-full" src="avatar.jpg" alt="User name">
<img class="h-12 w-12 rounded-full" src="avatar.jpg" alt="User name">

<!-- With Status -->
<div class="relative inline-block">
  <img class="h-10 w-10 rounded-full" src="avatar.jpg" alt="User name">
  <span class="absolute bottom-0 right-0 h-3 w-3 rounded-full bg-green-500 ring-2 ring-white"></span>
</div>

<!-- Placeholder -->
<div class="h-10 w-10 rounded-full bg-blue-600 flex items-center justify-center">
  <span class="text-sm font-medium text-white">JC</span>
</div>

<!-- Avatar Group -->
<div class="flex -space-x-2">
  <img class="h-8 w-8 rounded-full ring-2 ring-white" src="avatar1.jpg" alt="">
  <img class="h-8 w-8 rounded-full ring-2 ring-white" src="avatar2.jpg" alt="">
  <img class="h-8 w-8 rounded-full ring-2 ring-white" src="avatar3.jpg" alt="">
  <div class="h-8 w-8 rounded-full bg-gray-200 ring-2 ring-white flex items-center justify-center">
    <span class="text-xs font-medium text-gray-600">+5</span>
  </div>
</div>
```

---

## State Components

### Skeleton Loader

```html
<!-- Text Skeleton -->
<div class="animate-pulse space-y-3">
  <div class="h-4 bg-gray-200 rounded w-3/4"></div>
  <div class="h-4 bg-gray-200 rounded"></div>
  <div class="h-4 bg-gray-200 rounded w-5/6"></div>
</div>

<!-- Card Skeleton -->
<div class="animate-pulse">
  <div class="bg-gray-200 h-48 rounded-t-lg"></div>
  <div class="p-4 space-y-3">
    <div class="h-4 bg-gray-200 rounded w-1/4"></div>
    <div class="h-6 bg-gray-200 rounded w-3/4"></div>
    <div class="h-4 bg-gray-200 rounded"></div>
    <div class="h-4 bg-gray-200 rounded w-2/3"></div>
  </div>
</div>

<!-- Avatar + Text Skeleton -->
<div class="animate-pulse flex items-center gap-4">
  <div class="h-12 w-12 bg-gray-200 rounded-full"></div>
  <div class="flex-1 space-y-2">
    <div class="h-4 bg-gray-200 rounded w-1/3"></div>
    <div class="h-3 bg-gray-200 rounded w-1/2"></div>
  </div>
</div>
```

---

### Empty State

```html
<div class="text-center py-12">
  <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"
          d="M9 13h6m-3-3v6m-9 1V7a2 2 0 012-2h6l2 2h6a2 2 0 012 2v8a2 2 0 01-2 2H5a2 2 0 01-2-2z"/>
  </svg>
  <h3 class="mt-4 text-lg font-medium text-gray-900">No projects</h3>
  <p class="mt-2 text-sm text-gray-500">Get started by creating a new project.</p>
  <div class="mt-6">
    <button class="px-4 py-2 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700">
      New Project
    </button>
  </div>
</div>
```

---

### Error State

```html
<div class="text-center py-12">
  <svg class="mx-auto h-12 w-12 text-red-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5"
          d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/>
  </svg>
  <h3 class="mt-4 text-lg font-medium text-gray-900">Something went wrong</h3>
  <p class="mt-2 text-sm text-gray-500">We couldn't load the data. Please try again.</p>
  <div class="mt-6">
    <button class="px-4 py-2 bg-gray-100 text-gray-700 rounded-lg font-medium hover:bg-gray-200">
      Try Again
    </button>
  </div>
</div>
```

---

## Accordion

```html
<div class="divide-y divide-gray-200 border border-gray-200 rounded-lg">
  <!-- Item 1 (Open) -->
  <div>
    <button class="flex items-center justify-between w-full px-6 py-4 text-left"
            aria-expanded="true" aria-controls="accordion-1">
      <span class="font-medium text-gray-900">What is your refund policy?</span>
      <svg class="h-5 w-5 text-gray-500 rotate-180 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/>
      </svg>
    </button>
    <div id="accordion-1" class="px-6 pb-4">
      <p class="text-gray-600">
        We offer a 30-day money-back guarantee on all purchases...
      </p>
    </div>
  </div>

  <!-- Item 2 (Closed) -->
  <div>
    <button class="flex items-center justify-between w-full px-6 py-4 text-left"
            aria-expanded="false" aria-controls="accordion-2">
      <span class="font-medium text-gray-900">How do I cancel my subscription?</span>
      <svg class="h-5 w-5 text-gray-500 transition-transform" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/>
      </svg>
    </button>
    <div id="accordion-2" class="hidden px-6 pb-4">
      <p class="text-gray-600">
        You can cancel your subscription at any time from your account settings...
      </p>
    </div>
  </div>
</div>
```

---

## Modern Components (2025-2026)

### Command Palette (⌘K Search)

```html
<!-- Trigger button -->
<button class="px-4 py-2 border border-gray-300 rounded-lg text-sm text-gray-600
               hover:border-gray-400 transition-colors flex items-center justify-between gap-8">
  <span class="flex items-center gap-2">
    <svg class="w-4 h-4"><!-- Search icon --></svg>
    Search...
  </span>
  <kbd class="px-2 py-1 bg-gray-100 rounded text-xs font-mono">⌘K</kbd>
</button>

<!-- Modal (shown when active) -->
<div class="fixed inset-0 bg-black/50 flex items-start justify-center p-4 pt-[10vh] z-modal">
  <div class="bg-white rounded-xl shadow-2xl w-full max-w-2xl">
    <!-- Search input -->
    <div class="p-4 border-b border-gray-200">
      <input type="search" placeholder="Search..."
             class="w-full text-lg border-0 focus:ring-0 focus:outline-none"
             autofocus />
    </div>

    <!-- Results -->
    <div class="max-h-96 overflow-y-auto p-2">
      <!-- Result item -->
      <a href="#" class="flex items-center gap-3 px-4 py-3 rounded-lg
                        hover:bg-gray-100 transition-colors">
        <svg class="w-5 h-5 text-gray-400"><!-- Icon --></svg>
        <div class="flex-1">
          <p class="font-medium text-gray-900">Result title</p>
          <p class="text-sm text-gray-500">Description or path</p>
        </div>
        <kbd class="px-2 py-1 bg-gray-100 rounded text-xs">Enter</kbd>
      </a>
      <!-- More results -->
    </div>

    <!-- Footer hints -->
    <div class="px-4 py-3 border-t border-gray-200 flex items-center gap-6 text-xs text-gray-500">
      <span><kbd class="px-1.5 py-0.5 bg-gray-100 rounded">↑↓</kbd> Navigate</span>
      <span><kbd class="px-1.5 py-0.5 bg-gray-100 rounded">Enter</kbd> Select</span>
      <span><kbd class="px-1.5 py-0.5 bg-gray-100 rounded">Esc</kbd> Close</span>
    </div>
  </div>
</div>
```

**Accessibility:** `role="dialog"`, `aria-label="Search"`, keyboard shortcuts

---

### Multi-Select Tags Input

```html
<div class="w-full">
  <label class="block text-sm font-medium text-gray-700 mb-1">Tags</label>

  <div class="flex flex-wrap gap-2 p-3 border border-gray-300 rounded-lg focus-within:ring-2 focus-within:ring-blue-500">
    <!-- Selected tags -->
    <span class="inline-flex items-center gap-1 px-2 py-1 bg-blue-100 text-blue-700 rounded-md text-sm">
      React
      <button type="button" class="hover:text-blue-900" aria-label="Remove React">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
        </svg>
      </button>
    </span>

    <span class="inline-flex items-center gap-1 px-2 py-1 bg-blue-100 text-blue-700 rounded-md text-sm">
      Tailwind
      <button type="button" class="hover:text-blue-900" aria-label="Remove Tailwind">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
        </svg>
      </button>
    </span>

    <!-- Input for new tags -->
    <input type="text" placeholder="Add tag..."
           class="flex-1 min-w-[120px] border-0 p-0 focus:ring-0 focus:outline-none text-sm" />
  </div>
</div>
```

---

### File Upload (Drag & Drop)

```html
<div class="w-full">
  <label class="block text-sm font-medium text-gray-700 mb-1">Upload files</label>

  <!-- Drop zone -->
  <div class="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center
              hover:border-gray-400 transition-colors cursor-pointer
              focus-within:ring-2 focus-within:ring-blue-500">
    <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
            d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"/>
    </svg>
    <p class="mt-2 text-sm font-medium text-gray-700">
      Drop files here or <span class="text-blue-600">browse</span>
    </p>
    <p class="mt-1 text-xs text-gray-500">
      PNG, JPG, PDF up to 10MB
    </p>
    <input type="file" class="sr-only" id="file-upload" multiple accept=".png,.jpg,.pdf" />
  </div>

  <!-- File list (after upload) -->
  <ul class="mt-4 space-y-2">
    <li class="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
      <div class="flex items-center gap-3">
        <svg class="w-5 h-5 text-gray-400"><!-- File icon --></svg>
        <div>
          <p class="text-sm font-medium text-gray-900">document.pdf</p>
          <p class="text-xs text-gray-500">2.4 MB</p>
        </div>
      </div>
      <button type="button" class="text-gray-400 hover:text-red-600">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
        </svg>
      </button>
    </li>
  </ul>
</div>
```

---

### Stepper/Wizard Navigation

```html
<nav aria-label="Progress">
  <ol class="flex items-center justify-between">
    <!-- Step 1: Complete -->
    <li class="flex-1 flex items-center">
      <div class="flex items-center gap-3">
        <div class="flex items-center justify-center w-10 h-10 bg-blue-600 text-white rounded-full font-semibold">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/>
          </svg>
        </div>
        <span class="text-sm font-medium text-gray-900">Account</span>
      </div>
      <div class="flex-1 h-0.5 bg-blue-600 ml-3"></div>
    </li>

    <!-- Step 2: Current -->
    <li class="flex-1 flex items-center">
      <div class="flex items-center gap-3">
        <div class="flex items-center justify-center w-10 h-10 border-2 border-blue-600 text-blue-600 rounded-full font-semibold">
          2
        </div>
        <span class="text-sm font-medium text-blue-600">Profile</span>
      </div>
      <div class="flex-1 h-0.5 bg-gray-200 ml-3"></div>
    </li>

    <!-- Step 3: Upcoming -->
    <li class="flex items-center">
      <div class="flex items-center gap-3">
        <div class="flex items-center justify-center w-10 h-10 border-2 border-gray-300 text-gray-400 rounded-full font-semibold">
          3
        </div>
        <span class="text-sm font-medium text-gray-500">Complete</span>
      </div>
    </li>
  </ol>
</nav>
```

---

### Sidebar Navigation (Collapsible)

```html
<aside class="@container w-64 bg-gray-900 text-white min-h-screen">
  <!-- Logo / header -->
  <div class="p-4 border-b border-gray-800">
    <div class="flex items-center justify-between">
      <span class="text-xl font-bold @lg:block hidden">App Name</span>
      <span class="text-xl font-bold @lg:hidden">A</span>
    </div>
  </div>

  <!-- Navigation -->
  <nav class="p-4 space-y-1">
    <!-- Active item -->
    <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg bg-gray-800 text-white">
      <svg class="w-5 h-5 flex-shrink-0"><!-- Icon --></svg>
      <span class="@lg:block hidden">Dashboard</span>
    </a>

    <!-- Inactive item -->
    <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg text-gray-400
                       hover:bg-gray-800 hover:text-white transition-colors">
      <svg class="w-5 h-5 flex-shrink-0"><!-- Icon --></svg>
      <span class="@lg:block hidden">Projects</span>
    </a>

    <!-- With badge -->
    <a href="#" class="flex items-center gap-3 px-3 py-2 rounded-lg text-gray-400
                       hover:bg-gray-800 hover:text-white transition-colors">
      <svg class="w-5 h-5 flex-shrink-0"><!-- Icon --></svg>
      <span class="@lg:flex hidden flex-1 justify-between items-center">
        Messages
        <span class="px-2 py-0.5 bg-red-600 text-white text-xs rounded-full">3</span>
      </span>
    </a>
  </nav>
</aside>
```

**Note:** Uses container queries (`@lg`) to collapse sidebar responsively.

---

### Data Visualization Placeholder

```html
<!-- Bar chart placeholder -->
<div class="space-y-3">
  <div class="flex items-end gap-2 h-40">
    <div class="flex-1 bg-blue-600 rounded-t" style="height: 45%">
      <div class="text-xs text-white text-center mt-2">45</div>
    </div>
    <div class="flex-1 bg-blue-600 rounded-t" style="height: 78%">
      <div class="text-xs text-white text-center mt-2">78</div>
    </div>
    <div class="flex-1 bg-blue-600 rounded-t" style="height: 62%">
      <div class="text-xs text-white text-center mt-2">62</div>
    </div>
    <div class="flex-1 bg-blue-600 rounded-t" style="height: 90%">
      <div class="text-xs text-white text-center mt-2">90</div>
    </div>
    <div class="flex-1 bg-blue-600 rounded-t" style="height: 55%">
      <div class="text-xs text-white text-center mt-2">55</div>
    </div>
  </div>
  <div class="flex justify-between text-xs text-gray-500">
    <span>Jan</span>
    <span>Feb</span>
    <span>Mar</span>
    <span>Apr</span>
    <span>May</span>
  </div>
</div>

<!-- Line chart placeholder -->
<div class="h-40 relative">
  <svg class="w-full h-full" viewBox="0 0 400 160" fill="none">
    <polyline points="0,120 80,80 160,100 240,40 320,60 400,20"
              stroke="#3b82f6" stroke-width="3" fill="none" />
    <circle cx="0" cy="120" r="4" fill="#3b82f6"/>
    <circle cx="80" cy="80" r="4" fill="#3b82f6"/>
    <circle cx="160" cy="100" r="4" fill="#3b82f6"/>
    <circle cx="240" cy="40" r="4" fill="#3b82f6"/>
    <circle cx="320" cy="60" r="4" fill="#3b82f6"/>
    <circle cx="400" cy="20" r="4" fill="#3b82f6"/>
  </svg>
</div>
```

---

### Cookie Consent Banner

```html
<div class="fixed bottom-0 left-0 right-0 bg-gray-900 text-white p-4 z-sticky">
  <div class="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4">
    <p class="text-sm">
      We use cookies to enhance your experience. By continuing to visit this site you agree to our use of cookies.
      <a href="/privacy" class="underline hover:no-underline">Learn more</a>
    </p>
    <div class="flex gap-3">
      <button class="px-4 py-2 bg-white text-gray-900 rounded-lg text-sm font-medium hover:bg-gray-100 transition-colors">
        Accept
      </button>
      <button class="px-4 py-2 border border-white/30 text-white rounded-lg text-sm font-medium hover:border-white/50 transition-colors">
        Decline
      </button>
    </div>
  </div>
</div>
```

---

### Announcement Bar

```html
<div class="bg-blue-600 text-white text-center py-2 px-4 text-sm">
  <div class="flex items-center justify-center gap-2">
    <span>🎉 New feature launch: AI-powered search is now available</span>
    <a href="#" class="underline font-medium hover:no-underline">Learn more →</a>
  </div>
</div>
```

---

### Onboarding Tooltip/Popover

```html
<div class="relative inline-block">
  <!-- Target element -->
  <button class="px-4 py-2 bg-blue-600 text-white rounded-lg">
    New Feature
  </button>

  <!-- Tooltip/Popover -->
  <div class="absolute bottom-full left-0 mb-2 w-72 bg-gray-900 text-white rounded-lg p-4 shadow-xl">
    <div class="flex items-start justify-between gap-2 mb-2">
      <h4 class="font-semibold">Try our new feature!</h4>
      <button class="text-gray-400 hover:text-white" aria-label="Close">×</button>
    </div>
    <p class="text-sm text-gray-300 mb-3">
      This feature helps you accomplish tasks faster. Click to get started.
    </p>
    <div class="flex items-center justify-between">
      <span class="text-xs text-gray-400">1 of 3</span>
      <div class="flex gap-2">
        <button class="text-sm text-gray-400 hover:text-white">Skip</button>
        <button class="px-3 py-1 bg-blue-600 text-white rounded text-sm hover:bg-blue-700">
          Next →
        </button>
      </div>
    </div>

    <!-- Arrow pointer -->
    <div class="absolute top-full left-4 border-4 border-transparent border-t-gray-900"></div>
  </div>
</div>
```

---

### Collapsible Sidebar Navigation (Full Pattern)

```html
<div class="flex">
  <!-- Sidebar: toggle data-collapsed="true"/"false" from the button (and update aria-expanded);
       children read the state through group-data-* variants -->
  <aside id="sidebar" data-collapsed="false"
         class="group bg-gray-900 text-white w-64 data-[collapsed=true]:w-16
                transition-[width] duration-300 motion-reduce:transition-none">
    <div class="p-4 border-b border-gray-800">
      <div class="flex items-center justify-between">
        <span class="font-bold group-data-[collapsed=true]:hidden">App Name</span>
        <button type="button" class="p-2.5 hover:bg-gray-800 rounded"
                aria-label="Collapse sidebar" aria-expanded="true" aria-controls="sidebar">
          <svg class="w-5 h-5" aria-hidden="true"><!-- Menu icon --></svg>
        </button>
      </div>
    </div>

    <nav class="p-4 space-y-1">
      <a href="#" aria-current="page" class="flex items-center gap-3 px-3 py-2 rounded-lg bg-gray-800">
        <svg class="w-5 h-5 flex-shrink-0" aria-hidden="true"><!-- Icon --></svg>
        <!-- sr-only rather than hidden when collapsed, so the link keeps its name -->
        <span class="group-data-[collapsed=true]:sr-only">Dashboard</span>
      </a>
      <!-- More nav items -->
    </nav>
  </aside>

  <!-- Main content -->
  <main class="flex-1 p-8">
    Content
  </main>
</div>
```

---

## Container Query Variants

### Responsive Card (Container-Based)

```html
<div class="@container">
  <div class="bg-white rounded-xl border border-gray-200 overflow-hidden
              flex flex-col @md:flex-row">
    <!-- Image: full-width on small, fixed on medium -->
    <img src="/image.jpg" alt=""
         class="w-full @md:w-48 @lg:w-64 h-48 @md:h-auto object-cover" />

    <!-- Content adapts to container size -->
    <div class="p-4 @md:p-6">
      <span class="text-sm @lg:text-base text-blue-600">Category</span>
      <h3 class="text-lg @md:text-xl @lg:text-2xl font-bold text-gray-900 mt-1">
        Card Title
      </h3>
      <p class="text-gray-600 mt-2 @lg:text-lg">
        Description that adjusts based on container width.
      </p>
    </div>
  </div>
</div>
```

**Why container queries:**
- Components respond to their container, not viewport
- Truly reusable (works in sidebar or main content)
- Better for component libraries

---

## Dark Mode Variants

### Component with Dark Mode

```html
<div class="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-700 rounded-xl p-6">
  <h2 class="text-2xl font-bold text-gray-900 dark:text-white">
    Title
  </h2>
  <p class="text-gray-600 dark:text-gray-400 mt-2">
    Description text that adapts to theme.
  </p>
  <!-- White on blue-500/400 fails 4.5:1, so dark mode flips to a light button with dark text -->
  <button class="mt-4 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700
                 dark:bg-blue-400 dark:text-gray-950 dark:hover:bg-blue-300 transition-colors">
    Action
  </button>
</div>
```

### CSS Variables Approach (Preferred)

```html
<!-- In HTML -->
<div class="bg-surface text-text-primary border-border rounded-xl p-6">
  <h2 class="text-2xl font-bold">Title</h2>
  <p class="text-text-secondary mt-2">Description</p>
</div>

<style>
  /* In CSS */
  :root {
    --color-surface: #ffffff;
    --color-text-primary: #111827;
    --color-text-secondary: #6b7280;
    --color-border: #e5e7eb;
  }

  .dark {
    --color-surface: #111827;
    --color-text-primary: #f9fafb;
    --color-text-secondary: #9ca3af;
    --color-border: #374151;
  }
</style>

<!-- In Tailwind config -->
<script>
  tailwind.config = {
    theme: {
      extend: {
        colors: {
          surface: 'var(--color-surface)',
          'text-primary': 'var(--color-text-primary)',
          'text-secondary': 'var(--color-text-secondary)',
          border: 'var(--color-border)',
        },
      },
    },
  };
</script>
```

---

## CSS Subgrid Patterns

### Card Grid with Aligned Content

```html
<div class="grid grid-cols-1 md:grid-cols-3 gap-6">
  <!-- Each card uses subgrid to align content -->
  <div class="bg-white rounded-xl border border-gray-200 p-6
              grid grid-rows-subgrid row-span-4">
    <div class="aspect-square bg-gray-100 rounded-lg"></div>
    <h3 class="text-xl font-bold text-gray-900 mt-4">Card Title</h3>
    <p class="text-gray-600">
      Description that might be different lengths but buttons align.
    </p>
    <button class="mt-4 px-4 py-2 bg-gray-900 text-white rounded-lg">
      Learn More
    </button>
  </div>

  <!-- More cards with aligned elements -->
</div>
```

**Browser support:** 97% global coverage (Chrome 117+, Safari 16+, Firefox 71+)

---

## Component Checklist

For every component, verify:

- [ ] **Semantic HTML** - Correct elements and roles
- [ ] **Keyboard accessible** - Tab navigation works
- [ ] **Focus visible** - Clear focus indicators
- [ ] **ARIA attributes** - Labels, descriptions, states
- [ ] **Color contrast** - 4.5:1 for normal text; 3:1 for large text (24px, or about 18.7px bold) and for UI components and graphics
- [ ] **Responsive** - Works at all breakpoints
- [ ] **States covered** - Default, hover, focus, active, disabled
- [ ] **Dark mode ready** - Uses CSS variables or dark: prefix
