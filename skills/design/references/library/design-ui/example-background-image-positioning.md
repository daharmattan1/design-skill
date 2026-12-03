---
description: Worked example of moving a background image, not the text, so a line in the image sits under a hero subheadline, with the full calibration log and the CSS that worked.
---
# Worked example: positioning a background image to make an underline

This is a worked example from a real project, with its names, assets and copy changed. The job
file that sends an agent here is [improve.md](../../improve.md): a polish pass where something in
an image has to line up with foreground text.

The code below is an example structure in Tailwind and React. Restyle it to the project's own
tokens, classes and components.

## The problem

A product landing page had a hero section with a background image (here called
`hero-crates.jpg`) showing a stack of shipping crates. Across the stack ran one bright orange
horizontal line. The aim was to place that line so it read as an underline for the subheadline,
an invented stand-in for which is: "Pick the route. The crew does the hauling. You check the load."

At the start, the orange line sat about 80px below the subheadline: too far away to read as an
intentional underline.

## What was tried, and why it failed

### Attempt 1: change the text

The agent's first instinct was to work on the text: change font sizes, add text shadows, adjust
the subheadline's position.

**Why it failed:** the owner pointed out that the image was the thing to move, not the text. Text
changes would have made the hero inconsistent with the design system.

### Attempt 2: reach for `object-position` without thinking it through

Once told to move the image, the agent went straight to `object-position`.

**Why it failed:** the owner asked it to consider what that would do to the horizontal centring
first. `object-position` changes which part of the image is visible and can shift the apparent
horizontal position of the crate stack.

## What worked: a CSS transform on the image container

The owner's direction was `transform: translateY()`, because:

1. **It keeps the horizontal centring.** The crate stack stays where it was across the width.
2. **It does not change the crop.** Unlike `object-position`, a transform moves the whole image.
3. **It is predictable.** The relationship between the value and the visual result is linear.
4. **It works with the mask.** The radial-gradient mask moves with the container.

### Implementation (final value)

```tsx
<div
  className="absolute inset-0 hidden lg:block"
  style={{
    maskImage: 'radial-gradient(ellipse at center, black 0%, black 40%, transparent 75%)',
    WebkitMaskImage: 'radial-gradient(ellipse at center, black 0%, black 40%, transparent 75%)',
    transform: 'translateY(-95px)',
  }}
>
  <Image
    src="/images/hero-crates.jpg"
    alt=""
    fill
    className="object-cover opacity-50"
    priority
  />
</div>
```

## Calibration: the step-by-step log

The agent made a serious mistake on the way: it jumped from -40px straight to about -150px in one
move. That overshot badly and put the orange line between the headline and the subheadline, under
the wrong element entirely. It also did not take a screenshot before reporting the change as done.

Redone properly, one move at a time:

| Value | Result | Reading |
|-------|--------|---------|
| `-40px` | Line about 80px below the subheadline | First test; barely moved |
| `-120px` | Line about 50px below the subheadline | Closer |
| `-150px` | Line between the headline and the subheadline | **Overshot** |
| `-105px` | Line about 16-20px below the subheadline | Good, a little loose |
| `-110px` | Line cutting through the subheadline | **Reads as strikethrough: too high** |
| `-95px` | Line about 8-12px below the subheadline | **Final: a clean underline under the text** |

## Key learnings

### 1. Think before executing

The owner's interventions forced proper analysis at two points:

- The first: move the image, not the text.
- The second: consider the horizontal centring impact before rushing to execute.

### 2. Use the appropriate CSS property

| Property | Use it for | Cost |
|----------|-----------|------|
| `transform: translateY()` | Moving a whole image or container | Best for positional shifts; preserves other properties |
| `object-position` | Choosing which part of the image shows | Changes the crop; can shift the composition |
| Margin or padding on the text | Moving the text inside its container | Breaks the design system; affects other elements |

### 3. Verify before claiming success

Verify every iteration with a screenshot before moving on. The iteration that was not checked was
the one reported as a success while broken.

### 4. Small steps near the target

- Far from the target, bigger jumps are fine (-40px to -120px).
- Close to the target, move 5-10px at a time.
- Never jump through the target in one move.

## Code pattern

For a background image where one feature (a line, a shape, an edge) has to line up with
foreground text:

```tsx
// Container with mask and transform
<div
  className="absolute inset-0"
  style={{
    // Vignette or fade, if wanted
    maskImage: 'radial-gradient(ellipse at center, black 0%, black 40%, transparent 75%)',
    WebkitMaskImage: 'radial-gradient(ellipse at center, black 0%, black 40%, transparent 75%)',
    // Vertical position: a negative value moves the image up
    transform: 'translateY(-95px)',
  }}
>
  <Image
    src="/path/to/image.jpg"
    alt=""
    fill
    className="object-cover opacity-50"
    priority
  />
</div>
```

## Summary

The agent's instinct was to change the most obvious element (the text), or to rush to execution
without weighing the impact. The owner redirected it to the right approach (a transform) and
enforced stepwise iteration with verification.

**The result:** the orange line sits about 8-12px below the subheadline, not through it, creating
a natural underline that ties the crate imagery to the text hierarchy.
