---
description: Worked example of three rounds of iterating a code-block colour palette on tired-eye feedback, ending by matching the owner's real editor theme instead of designing one.
---
# Worked example: iterating a code-block colour system

This is a worked example from a real project, with its palette, names and dates changed. The job
file that sends an agent here is [improve.md](../../improve.md): changing the colours of an
existing component after the owner says they are not working.

The palette values below are invented for this example, apart from the Solarized Dark values,
which come from that public editor theme. Use the project's own tokens, not these.

**The component:** a marketing site's code block (syntax highlighting).
**The site's brand palette (invented for this example):** warm. A light warm neutral called
parchment (`#ECE5D6`), a warm green called sage (`#A3B489`), a cool light blue called mist
(`#9FC0D4`), a warm light grey called pebble (`#CFC9BC`), an orange-pink called apricot
(`#F2895A`), and a near-black called ink (`#1A1917`). The code block sat on a warm charcoal
(`#1F1E1C`).
**Outcome:** three rounds. The final decision was to match the owner's real editor theme,
Solarized Dark, literally.

---

## The iteration process

This is a real design iteration where the first designed palette (the "signature palette")
needed refinement after tired-eye usability testing.

---

## Round 1: the first designed palette

**What was built:**

| Element | Colour | Value |
|---------|--------|-------|
| Headers | Solarized Yellow | `#b58900` |
| Bullets | Apricot | `#F2895A` |
| Inline code | Solarized Cyan | `#2aa198` |
| Tables | Pebble | `#CFC9BC` |
| Body text | Parchment 90% | `rgba(236,229,214,0.9)` |
| ASCII diagrams | Mist 60% | `rgba(159,192,212,0.6)` |

**The owner's feedback (paraphrased):** the pebble and the cyan are too alike on a monitor when
your eyes are tired, and the near-white body text is almost too bright.

**Analysis:**

- Pebble and Solarized Cyan are both muted mid-tones.
- On tired eyes, saturation differences blur.
- Parchment at 90% causes eye strain over time.

---

## Round 2: design analysis (three options presented)

### Option A: "Solarized authentic"

- Switch the background to Solarized Dark's own `#002b36`.
- Use the full Solarized palette.
- **Trade-off:** the background leaves the brand palette, but it says "this is my editor".

### Option B: "Warm differentiation" (selected)

- Keep the warm charcoal `#1F1E1C`.
- Use colour **temperature** to separate element types: warm for code, cool for structure.
- Sage (a warm green) for inline code, mist (a cool blue) for tables.
- **Trade-off:** sage had been rejected for headers, but it works for semantic code.

### Option C: "Maximum contrast"

- Use Solarized Blue for code (the furthest hue from the yellow and apricot).
- Pebble at 60% for tables.
- **Trade-off:** the blue feels less like the brand.

**The owner's decision:** try Option B, with a fallback noted. Paraphrased: if this does not
work, work out the exact colours the owner's own notes files have in their editor, because those
already look good.

### Round 2 changes

| Element | Round 1 | Round 2 | Reason |
|---------|---------|---------|--------|
| Inline code | Cyan `#2aa198` | **Sage `#A3B489`** | Warm, from the brand, clearly different |
| Tables | Pebble `#CFC9BC` | **Mist 50%** | Cool, recedes, cannot be confused with code |
| Body text | Parchment 90% | **Parchment 70%** | 20 points down for eye comfort |
| ASCII diagrams | Mist 60% | **Mist 40%** | Pushed further back as structure |

**Round 2 palette:**

```typescript
// ATTENTION tier (unchanged)
Headers: '#b58900'        // Solarized Yellow
Bullets: '#F2895A'        // Apricot

// SEMANTIC tier (separated by temperature)
Inline code: '#A3B489'    // Sage: warm, alive
Tables: 'rgba(159,192,212,0.5)'  // Mist 50%: cool, recedes

// CONTENT tier (softer)
Body text: 'rgba(236,229,214,0.7)'  // Parchment 70%
Bold: 'rgba(236,229,214,0.9)'       // Parchment 90%

// STRUCTURAL tier (well back)
ASCII: 'rgba(159,192,212,0.4)'      // Mist 40%
Code fences: 'rgba(236,229,214,0.5)' // Parchment 50%
```

---

## Key design principles demonstrated

### 1. Temperature as a differentiation tool

When two colours blur together, don't just adjust saturation: use **warm versus cool**.

- Warm colours (sage, apricot, yellow) = semantic, active, "does something".
- Cool colours (mist, blue) = structural, passive, organises.

### 2. Opacity for hierarchy

Instead of finding new hues, use **opacity levels** to create tiers:

- 90% = high emphasis (bold, headers)
- 70% = comfortable reading (body)
- 50% = secondary (tables)
- 40% = structural (ASCII)

### 3. Tired-eye testing

Test colour palettes with:

- reduced screen brightness;
- end-of-day fatigue;
- a quick glance (can you tell the elements apart in half a second?).

### 4. Fallback strategy

The owner's fallback was the right one: when custom palettes struggle, **reference the actual
source** (here, the owner's editor theme, Solarized Dark). Authenticity often beats custom design.

---

## Contrast check (Round 2)

Against the charcoal `#1F1E1C`, with the translucent colours measured as they render over it:

| Element | Colour | Contrast | Result |
|---------|--------|----------|--------|
| Headers | `#b58900` | 5.2:1 | Passes 4.5:1 for normal text |
| Bullets | `#F2895A` | 6.7:1 | Passes |
| Inline code | `#A3B489` | 7.5:1 | Passes |
| Tables | Mist 50% | 3.2:1 | Fails 4.5:1 for normal text; passes 3:1 only for large text |
| Body | Parchment 70% | 7.1:1 | Passes |
| ASCII diagrams | Mist 40% | 2.5:1 | Fails 4.5:1 and 3:1 |

---

## Round 3 (final): match the real editor, literally

Round 2's fallback turned out to be the answer. The owner supplied screenshots of their own notes
files open in their editor, which uses the Solarized Dark theme. The decision was: **stop
designing, start matching.**

### What changed

| Element | Round 2 (designed) | Round 3 (literal) |
|---------|-------------------|-------------------|
| Background | `#1F1E1C` (warm charcoal) | **`#002b36`** (Solarized Base03) |
| Header bar | `#272624` | **`#073642`** (Solarized Base02) |
| Headers | Yellow `#b58900` | **Cyan `#2aa198`** |
| Bold | Parchment 90% | **Yellow `#b58900`** |
| Italic | Not styled | **Magenta `#d33682`** (new) |
| Inline code | Sage `#A3B489` | **Cyan `#2aa198`** |
| Body text | Parchment 70% | **Base0 `#839496`** |
| Bullets | Apricot `#F2895A` | **Green `#859900`** |
| Tables | Mist 50% | **Base01 `#586e75`** |
| ASCII diagrams | Mist 40% | **Base01 60%** |

### Why this was the right call

Four variants were A/B tested on a throwaway page:

- **A:** charcoal code block on a dark page. The terminal disappears; no signature.
- **B:** Solarized code block on a dark page. The blue-grey shift creates recognition.
- **C:** charcoal code block on the light parchment page. A generic dark code block.
- **D:** **Solarized code block on the light parchment page. Distinctive, authentic, unmistakable.**

The temperature contrast (a cool Solarized block on a warm brand page) *is* the signature. The
designed palettes tried to be warm. The real editor is cool. That difference is the signal.

---

## Lessons for future colour work

1. **The first implementation is rarely right.** Plan for iteration.
2. **User feedback beats theory.** "Tired eyes" is a valid test criterion.
3. **Temperature differentiation** is a powerful tool when hue and saturation fail.
4. **Reference the source.** When in doubt, copy what already works.
5. **Literal beats designed for authenticity.** Matching the real editor is more convincing than
   designing a "nice" palette.
6. **A/B test in context.** Seeing the variants on real page backgrounds revealed what theory
   could not.
7. **Document the journey.** Future designers learn from the iterations.
