---
description: A template for writing down a product's brand context (identity, surface type, personality, differentiation, anti-references, emotional target) so reviews and new designs can judge brand fit.
---
# Brand Context Template

A template for capturing a product's brand context: its personality, what sets it apart, and the
feeling it should leave. Tokens and implementation rules answer HOW it looks; this answers WHY and
for WHOM.

Use it when the owner wants the brand written down as well as the tokens, or when a review needs
something concrete to judge brand fit against. The answers belong in the project's own
`DESIGN.md` (in its Overview section, with any hard rules also listed under Do's and Don'ts), not
in a second file and never in the skill folder; see [../../project-rules.md](../../project-rules.md).

---

## Template

```markdown
## Overview

_Written down on [date] from [interview / existing site / owner's notes]. Update when the
positioning changes._

### Product Identity

**Product:** [One line: what it does, not what it is]
**Audience:** [Primary audience, specific: "owners of independent bike shops with 1-5 staff",
not "small businesses"]
**Surface type:** [Brand Marketing / Product UI / Hybrid]

Surface type guide:
- **Brand Marketing**: the design IS the product impression. Landing pages, campaigns, editorial.
  Push the look, break patterns where it helps, create desire.
- **Product UI**: the design SERVES the task. App interfaces, dashboards, tools. Optimise for
  usability, reduce friction, respect cognitive load.
- **Hybrid**: marketing pages are Brand Marketing, the app is Product UI. Say which pages fall
  where.

### Brand Personality

**In three words:** [e.g. "Unhurried, exact, neighbourly"]
**Voice:** [One sentence, from the owner or existing copy]
**Aesthetic direction:** [A named direction from aesthetic-directions.md as shorthand, e.g.
"Editorial / Magazine" or "Industrial / Utilitarian", or the owner's own words]

### Differentiation

What makes this feel like this product (not generic):
- [Specific design choice 1 that a visitor would notice]
- [Specific design choice 2]
- [Specific design choice 3]

Anti-references (must NOT look like):
- [Competitor or style 1], because [specific reason]
- [Competitor or style 2], because [specific reason]
- [Generic pattern to avoid], because [specific reason]

The one memorable element:
[What should someone describe when telling a friend about this site? The design's signature;
where effort is concentrated.]

### Emotional Target

**First 3 seconds:** [What should the visitor FEEL? Not think: feel.]
**After reading:** [What should they believe about the product?]
**Anti-emotion:** [What must this design NOT evoke? "Corporate", "desperate", "amateur", etc.]
```

---

## Usage Notes

- **Separate the why from the how.** This section captures WHY and WHO. The rest of `DESIGN.md`
  (colours, typography, spacing, components) captures HOW. Keep them in separate sections so a
  token change never buries a positioning decision.
- **Stability:** brand context changes slowly (when positioning changes). Tokens change with every
  design iteration.
- **Anti-references do real work.** They prevent the most common review failure: saying "this is
  generic" without being able to say what "not generic" means for this product. Anti-references
  make it concrete.
- **Surface type changes the review.** A Brand Marketing review weighs emotional impact and
  memorability. A Product UI review weighs clarity and task efficiency. Getting the surface type
  wrong produces the wrong review.
- **Sources:** an interview (see [../../interview.md](../../interview.md)), the existing site, or
  the owner's own notes.
