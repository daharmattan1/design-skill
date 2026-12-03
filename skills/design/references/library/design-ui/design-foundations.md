---
description: Universal design theory (Gestalt principles, visual hierarchy, typography systems, colour theory, layout fundamentals and design personalities) for any web or UI work.
---
<!-- The personality directions draw on Dammyjay93/interface-design (https://github.com/Dammyjay93/interface-design), Copyright (c) 2026 Damola Akinleye, MIT. Modified. See NOTICE.md. -->
# Design Foundations

Universal design theory for visual design work. The numbers here (spacing values, scales, ratios)
are common starting points for a project with no rules of its own; when the project has its own
scale, palette or type stack, those win.

---

## 1. Gestalt Principles

People organise visual elements into patterns. Knowing these principles lets you group and
separate on purpose.

### 1.1 Proximity

**Principle:** elements close together are perceived as related.

**Application:**
- Group related items with tight spacing (for example 8–24px)
- Separate unrelated groups with looser spacing (for example 48–64px or more)
- The space BETWEEN elements communicates relationship

```
Related items: tight spacing
[Label] [Input]  ← 8px gap = clearly paired

Unrelated sections: loose spacing
[Form Group 1]
                 ← 48px gap = separate sections
[Form Group 2]
```

### 1.2 Similarity

**Principle:** elements that look alike are perceived as having the same function.

**Application:**
- Same colour = same type of action (all primary CTAs share a colour)
- Same size = same importance level
- Same shape = same category of element

```
Consistent similarity
[Primary Button] [Primary Button]  ← Same colour, same function
[Secondary Link] [Secondary Link]  ← Same style, same function

Broken similarity
[Blue Button] [Green Button]  ← Different colours suggest different functions
```

### 1.3 Common Region

**Principle:** elements within a bounded area are perceived as grouped.

**Application:**
- Cards, containers and backgrounds create visual groups
- Borders and backgrounds define boundaries
- Use sparingly: too many containers create visual noise

### 1.4 Figure-Ground

**Principle:** we perceive elements as either foreground (figure) or background (ground).

**Application:**
- Modals must clearly separate from page content
- Important elements need contrast against their background
- Use shadows, overlays or contrast to establish layers

### 1.5 Continuity

**Principle:** the eye follows lines and curves naturally.

**Application:**
- Align elements along invisible lines
- Create visual flow through consistent alignment
- Break alignment deliberately to draw attention

### 1.6 Focal Point

**Principle:** distinct elements attract attention first.

**Application:**
- Usually one focal point per section
- Use size, colour or position to create focus
- Not everything can be important: prioritise

### 1.7 Closure

**Principle:** the brain completes incomplete shapes.

**Application:**
- Partial borders can suggest containment
- Implied shapes need less visual weight
- Negative space is a design element

---

## 2. Visual Hierarchy

Guide the eye through content in order of importance.

### 2.1 Hierarchy Tools

| Tool | Effect | Usage |
|------|--------|-------|
| **Size** | Larger = more important | Headlines > body > captions |
| **Weight** | Bolder = more important | Titles bold, body regular |
| **Colour** | Saturated = more attention | CTAs coloured, text neutral |
| **Contrast** | Higher = more visible | Key actions high contrast |
| **Position** | Top-left = read first | Primary content upper-left |
| **Whitespace** | More space = more prominence | Hero sections breathe |

### 2.2 Reading Patterns

**F-Pattern (text-heavy content)**
```
████████████████████
████████████████
████████████
████████
```
- Eyes scan horizontally across the top
- Then down the left side
- Typical for articles and documentation

**Z-Pattern (sparse content)**
```
████████────────████
        ╲
         ╲
████────────────████
```
- Eyes move top-left → top-right → bottom-left → bottom-right
- Typical for landing pages and marketing

### 2.3 Information Architecture

**Hierarchy levels:**
1. **Primary:** one thing, the main action or message
2. **Secondary:** supporting information that serves the primary
3. **Tertiary:** nice-to-have context, often de-emphasised

**Rule:** if everything is important, nothing is.

---

## 3. Typography Systems

Typography carries most of a page. Get it right early.

### 3.1 Type Scale (Modular)

Mathematical ratios give harmonious sizing:

| Ratio | Name | Scale Example (from 12) |
|-------|------|---------------|
| 1.200 | Minor Third | 12, 14, 17, 21, 25, 30 |
| 1.250 | Major Third | 12, 15, 19, 23, 29, 37 |
| 1.333 | Perfect Fourth | 12, 16, 21, 28, 38, 51 |
| 1.414 | Augmented Fourth | 12, 17, 24, 34, 48, 68 |
| 1.500 | Perfect Fifth | 12, 18, 27, 41, 61, 91 |

Values are rounded. A Perfect Fourth (1.333) is a common middle ground between contrast and
harmony. In practice most systems round to friendly values:

```
Display:  48px  (≈ 16 × 1.333^4 ≈ 50.5, rounded)
H1:       36px  (≈ 16 × 1.333^3 ≈ 37.9, rounded)
H2:       28px  (≈ 16 × 1.333^2 ≈ 28.4)
H3:       21px  (≈ 16 × 1.333)
Body:     16px  (base)
Small:    12px  (≈ 16 ÷ 1.333)
```

### 3.2 Vertical Rhythm

**Principle:** a consistent baseline unit creates visual harmony.

**Application:**
- Line heights as multiples of a base unit (typically 4px or 8px)
- Margins and padding on the same grid
- Creates an invisible structure that feels "right"

```
Base unit: 8px
Line height: 24px (3 × 8px)
Paragraph margin: 16px (2 × 8px)
Section margin: 48px (6 × 8px)
```

### 3.3 Font Pairing

**Common pairings:**
1. **Serif + sans-serif:** classic contrast (e.g. Playfair Display + Source Sans)
2. **Geometric + humanist:** modern contrast (e.g. Futura + Freight Text)
3. **One family:** different weights and styles (e.g. a superfamily with display and text cuts)

**Rules of thumb, when the project has no type rules of its own:**
- Two families is usually plenty; more needs a reason
- Contrast in style, harmony in x-height
- Display faces for headlines, used sparingly

### 3.4 Readability

| Factor | Common Range | Why |
|--------|---------------|-----|
| **Line length** | 45–75 characters | Prevents eye fatigue |
| **Line height** | 1.4–1.6× font size for body text | Helps the eye find the next line |
| **Paragraph spacing** | 0.75–1× line height | Separates thoughts |
| **Font size (body)** | 16–18px on the web | Readable at arm's length |

---

## 4. Colour Theory

Colour communicates emotion, hierarchy and meaning.

### 4.1 Colour Associations

| Colour | Association | Often Used For |
|-------|-------------|---------|
| **Blue** | Trust, calm, professionalism | Corporate, finance, tech |
| **Green** | Growth, health, success | Environment, health, confirmation |
| **Red** | Urgency, danger, passion | Errors, warnings, sales |
| **Orange** | Energy, warmth, creativity | CTAs, highlights |
| **Yellow** | Optimism, caution, attention | Warnings, accents |
| **Purple** | Luxury, creativity, mystery | Premium, creative |
| **Black** | Sophistication, power | Luxury, editorial |
| **White** | Clarity, simplicity, space | Minimalist, clean |

### 4.2 The 60-30-10 Rule

A balanced colour distribution:

```
60% - Dominant colour (background, large areas)
30% - Secondary colour (containers, cards)
10% - Accent colour (CTAs, highlights, links)
```

**Example:**
- 60% white or light gray backgrounds
- 30% dark gray text and containers
- 10% a brand colour for CTAs and links

### 4.3 Contrast Ratios (Accessibility)

| Content Type | Minimum Ratio | WCAG Level |
|--------------|---------------|------------|
| Body text | 4.5:1 | AA |
| Large text (at least 24px, or about 18.7px bold) | 3:1 | AA |
| UI components | 3:1 | AA |
| Body text (enhanced) | 7:1 | AAA |

**Tools:** check palettes with a contrast checker before settling them.

### 4.4 Semantic Colour

Colours should mean the same thing everywhere:

| Semantic | Colour | Usage |
|----------|-------|-------|
| **Primary** | Brand colour | Main CTAs, key actions |
| **Secondary** | Complement | Secondary actions |
| **Success** | Green | Confirmations, completed states |
| **Warning** | Yellow/orange | Cautions, pending states |
| **Error** | Red | Errors, destructive actions |
| **Info** | Blue | Informational messages |
| **Neutral** | Gray scale | Text, borders, backgrounds |

---

## 5. Layout Fundamentals

Structure creates clarity and guides attention.

### 5.1 Grid Systems

**Purpose:** grids create consistency and alignment.

**Common grids:**
- **12-column:** most flexible (divides by 2, 3, 4, 6)
- **8-column:** simpler, still flexible
- **4-column:** mobile and constrained layouts

**Typical gutters:**
- Desktop: 24–32px
- Tablet: 16–24px
- Mobile: 16px

### 5.2 Whitespace

**Principle:** space is not empty; it is a design element.

**What whitespace does:**
1. **Grouping:** related items have less space between them
2. **Emphasis:** important elements get more surrounding space
3. **Breathing room:** prevents overload
4. **Quality:** generous space often reads as care

**Rule of thumb:** when a layout feels cramped, add space before adding anything else. Dense
product UI is the exception: there, density is often the point.

### 5.3 Alignment

**Types:**
- **Edge alignment:** elements share a common edge
- **Center alignment:** elements share a center axis
- **Baseline alignment:** text shares a common baseline

**Rules:**
- Pick one alignment per section and keep it
- Left-align body text (easier to read)
- Center short headings and CTAs when it suits the layout
- Break alignment deliberately to create focal points

### 5.4 Visual Balance

**Symmetrical balance:**
- Equal weight on both sides
- Formal, stable, traditional
- Often used for: landing pages, formal documents

**Asymmetrical balance:**
- Unequal but balanced through contrast
- Dynamic, modern
- Often used for: marketing, portfolios, creative work

---

## 6. Design Personalities

Different contexts call for different visual approaches. These are shorthand for describing a
direction, not a menu; a project's existing look outranks them.

| Personality | Characteristics | Often Fits |
|-------------|-----------------|---------|
| **Precision** | Dense, monospace, minimal decoration | Developer tools, technical docs |
| **Warmth** | Spacious, soft shadows, rounded corners | Consumer apps, collaboration tools |
| **Sophistication** | Cool palette, layered depth, subtle gradients | Finance, enterprise, luxury |
| **Boldness** | High contrast, dramatic spacing, strong colours | Dashboards, marketing |
| **Utility** | Muted colours, functional density | Admin tools, utilities |
| **Data** | Chart-optimised, numbers first, clean tables | Analytics, reporting |

Other files in this library list a slightly different six (Function and Expression in place of
Utility and Data). They are the same kind of shorthand; use whichever words describe the
direction best.

---

## 7. Common Problems

### 7.1 Mistakes

| Mistake | Problem | Fix |
|---------|---------|-----|
| **Everything bold** | Nothing stands out | Reserve bold for hierarchy |
| **Rainbow colours** | No coherent palette | Stick to 60-30-10 |
| **Tiny body text** | Hard to read | Body text around 16px or larger on the web |
| **No whitespace** | Overwhelming | Increase spacing along the scale |
| **Center everything** | Hard to scan | Left-align body content |
| **Too many fonts** | Chaotic | Usually two families at most, unless the project says otherwise |

### 7.2 Defaults Nobody Chose

These read as machine-made when they appear because nothing else was decided. Each is fine when
the project or the subject calls for it.
- Inter, Roboto or Arial as the primary font on a project with no type rules
- Purple gradients on white backgrounds
- The predictable hero → 3-column features layout, whatever the content
- Generic stock photography
- Rounded rectangles for everything

**Instead:** make deliberate choices that serve the content.

---

## Quick Reference

These are common starting values for a project with no scale of its own.

### Spacing Scale (4px base)
```
4px   - Tight (inline elements)
8px   - Compact (related items)
16px  - Standard (default spacing)
24px  - Comfortable (between groups)
32px  - Spacious (section padding)
48px  - Generous (between sections)
64px  - Dramatic (major divisions)
```

### Typography Quick Scale
```
12px  - Caption, metadata
14px  - Small text, labels
16px  - Body text (base)
20px  - H3, lead text
24px  - H2
32px  - H1
48px  - Display, hero
```

### Colour Quick Rules
- 4.5:1 contrast minimum for normal text; 3:1 for large text
- 3:1 contrast minimum for UI elements
- Semantic colours for states (green = success, red = error)
- A deliberate distribution such as 60-30-10

