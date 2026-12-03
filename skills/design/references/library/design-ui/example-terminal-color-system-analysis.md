---
description: Worked example of analysing why a code-block colour system collapsed, studying a working reference, and arriving at a literal editor-theme match whose cool tones contrast with a warm brand.
---
# Worked example: analysing a code-block colour system

This is a worked example from a real project, with its palette, names and dates changed. The job
file that sends an agent here is [make.md](../../make.md): designing the colour roles for a new or
rebuilt component that has to carry a recognisable signature.

The brand palette values below are invented for this example; the Solarized Dark values come from
that public editor theme. Use the project's own tokens, not these.

**The component:** a marketing site's code block that displays real source and notes files from
the owner's project.
**The brand (invented for this example):** warm. Parchment `#ECE5D6` (light warm neutral), kiln
`#D2602E` (orange accent), sage `#A3B489` (warm green), mist `#9FC0D4` (cool light blue), ink
`#1A1917` (near-black).
**Outcome:** after several rounds of designed palettes, the final choice was to match the owner's
real editor theme, Solarized Dark, exactly.

---

## The problem

The code block's headers had been changed from kiln (orange) to sage (green). After that, the
block "blurred together": there was not enough difference between the types of element in it.

**The owner's insight (paraphrased):** perhaps it is the set of slightly-off colours seen together
that makes the signature. The secondary palette itself becomes the cue that says "this is real code
from the system".

---

## Analysis

### 1. Name what is wrong with the current state

| Element | Current colour | Problem |
|---------|----------------|---------|
| Headers (`##`) | Sage `#A3B489` | Same as inline code |
| Inline code | Sage `#A3B489` | Same as headers |
| ASCII diagrams | Mist `#9FC0D4` | The only element that stands apart |

**The core issue:** two important semantic elements, headers and code, share one colour. The
hierarchy collapses into one green.

### 2. Study a reference that already works

Elsewhere on the site there was a hand-built walkthrough panel, styled by hand rather than by the
generic code block, that read well. It used **four distinct colour roles**, each with one meaning:

- Commands: mist
- File paths: sage
- Attention and numbers: kiln
- Structure: muted white

**What it taught:** the structural elements (ASCII) were *muted*, not highlighted.

### 3. Try designed palettes

- **Round 1 (the "signature palette"):** yellow headers, apricot (orange-pink) bullets, cyan code, warm grey
  tables.
- **Round 2 (temperature):** warm-versus-cool separation of element types, softer body text.

Both separated the element types better. Both still felt *designed* rather than *authentic*.

### 4. The breakthrough: match the real thing

The owner supplied screenshots of their own notes files open in their editor, which uses the
Solarized Dark theme. The decision was to **stop designing** and **start matching**.

**What it taught:** a signature that claims "this is the real terminal" works best when it *is*
the real terminal, not an interpretation of one.

---

## What worked: literal Solarized Dark

### The principle

**Do not design the terminal colours. Match them.** The cool Solarized Dark palette set inside a
warm brand creates a temperature contrast that reads as "this is the real code, not marketing".

### Complete colour map

**Backgrounds:**

| Element | Solarized name | Value |
|---------|---------------|-------|
| Editor background | Base03 | `#002b36` |
| Header bar | Base02 | `#073642` |

**Syntax colours:**

| Element | Solarized name | Value |
|---------|---------------|-------|
| Headers (`##`, `###`) | Cyan | `#2aa198` |
| Bold (`**text**`) | Yellow | `#b58900` |
| Italic (`*text*`) | Magenta | `#d33682` |
| Inline code (`` `code` ``) | Cyan | `#2aa198` |
| List bullets | Green | `#859900` |
| Tables (`|`) | Base01 | `#586e75` |
| ASCII diagrams (`├└│─`) | Base01 60% | `rgba(88,110,117,0.6)` |
| Code fences (` ``` `) | Base01 | `#586e75` |
| Body text | Base0 | `#839496` |
| Line numbers | Base01 | `#586e75` |
| Filename tab | Base0 | `#839496` |
| Caption | Base01 | `#586e75` |

---

## Why it works

### The temperature contrast

The brand is warm: parchment `#ECE5D6`, kiln `#D2602E`, ink `#1A1917`.
Solarized Dark is cool: blue-grey `#002b36`, cyan `#2aa198`, magenta `#d33682`.

That mismatch is the signal. Visitors read, without thinking about it:

- warm = marketing, brand, designed
- cool = code, terminal, real

### The recognition effect

When a visitor meets the Solarized block across several pages:

1. **First time:** that code block looks like a real editor, not a styled box.
2. **Second time:** the same distinctive blue-grey; this connects.
3. **Third time:** this *is* the system; I am looking at their actual terminal.

### Why literal beats designed

| Designed palette | Literal Solarized |
|------------------|-------------------|
| Says "we styled our code blocks nicely" | Says "this is our actual terminal" |
| Warm tones blend into the brand | Cool tones stand out against the brand |
| Could be any website | Recognisable as Solarized Dark |
| A generic dark code block | A specific editor theme |

---

## The general lesson

1. **Literal beats designed when authenticity is the goal.** Matching the real terminal is more
   convincing than designing a nice palette that resembles one.
2. **Temperature contrast is the signature.** A cool Solarized block in a warm brand is
   recognised at once.
3. **The background matters as much as the syntax colours.** A theme's background is its
   fingerprint, not only its text colours.
4. **Do not design what you can screenshot.** Screenshots of the real thing became the spec.
5. **Each semantic type needs its own colour, or another cue.** Headers, code, bold and italic
   should differ (Solarized mostly provides this; its headers and inline code share Cyan).

---

## Decision history

| Round | Approach | Outcome |
|-------|----------|---------|
| Round 1 | Every element in sage green | Blurred together |
| Round 2 | Designed alternate palette | Better, but still felt designed |
| Round 3 | Warm-versus-cool separation | Improved, but not authentic |
| **Round 4** | **Match the real editor theme** | **Final: the most authentic** |
