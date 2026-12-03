# Example: a page grammar

Most projects never need this. A `DESIGN.md` with tokens and a few rules is enough. A site with
many pages and several page types can outgrow that: pages start to look alike, sections multiply,
backgrounds get used as if they were content. This is the kind of document that comes next: the
rules that sit above tokens and make separate pages one system.

**This is a template built from one project's grammar, with its names removed. The design skill
never loads this file, and nothing in it is a rule for your project.** Everything in
`<angle brackets>` is a blank. The numbered checks near the end were each written after a real
rejection on that project; yours would be different. Take the structure if it helps and delete the
rest.

**Design personality (fixed, not chosen):** `<one line>`. No page re-selects it.
_Example: "plain and exact; flat color with hairline rules; one loud accent used once per page; no decoration that isn't information."_

---

## Layer 1 — Brand foundation (the common alphabet; identical on every page)

Non-negotiable, from the token config and `DESIGN.md` (never invent):
- **Type scale:** `<the named sizes and where each is allowed>`. Never a framework default or an arbitrary px value.
- **Color:** `<the palette with roles>`. `<Any meaning a color carries, e.g. one color per tier.>`
- **Spacing:** `<the grid and the section, card and gap values>`.
- **Logo:** `<which file on which ground>`. Never baked into a generated image.
- **Voice:** `<the register>`. Audience copy goes through your copy process, never written inline while designing.

## Layer 2 — Atmosphere continuity (shared mechanism; page-specific rhythm)

The mechanism is identical site-wide; the rhythm and crops are per page.
- **Page shell:** `<the wrapper components every page uses, and how sections join>`.
- **Beat medium:** `<how a section gets its background: the component, the kind of image, the legibility wash>`. `<What is banned as a background.>`
- **Arc:** `<the tonal sequence down a page>`. _Example: one continuous warm → dark → warm arc; never three dark sections in a row._
- **Cards:** `<the card recipe on light ground and on dark ground>`. Never flat islands with no elevation.
- **Binding lessons:** `<numbered lessons learned the hard way, each one line>`. _Example: "crop bright bands of a background image away from text"; "compress every below-fold background"._

## Layer 3 — Page archetype (the density, beat and scan rules per page job)

Each page picks ONE archetype from the table below; the archetype fixes its beat budget, rhythm,
density and scan behavior. Skipping this layer is how three pages with three different jobs end up
on one interchangeable skeleton.

## Layer 4 — Signature storytelling (what makes a flagship page itself)

"One meaningful object beats six decorative cards." Every flagship page must have:
- ONE **unique hero medium** (not shared with another flagship),
- ONE **unique anchor device** (the memorable object that carries the page: a living architecture
  map, an annotated anatomy, an end-to-end path; NOT a repeated screenshot), and
- ONE **real proof object** (a real artifact, output or dataset, not decoration).

The hero medium and anchor device must be UNIQUE across the flagship set. A device that appears on
two flagships is a knockout.

**Copy ↔ object division of labor:** judge the header stack and the object as one composition. When
the object can prove the relationship, the headline names the payoff, the subhead only introduces
the object, and the object carries mechanism, sequence and breadth. Do not stack a setup clause, an
explanatory deck, a process sentence and an inventory in front of a visual that shows the same
thing. This is not a blanket short-copy rule: prose remains right when no object can carry the
argument.

### Amendments from shipped pages

Rules added after real pages shipped. They supplement the layers; they do not turn one page into a
universal template.

1. **A human composition verdict outranks aggregate automation.** Copy scores, critique scores,
   clean builds and screenshots are evidence, not approval. A human `REVISE` on silhouette,
   hierarchy, pacing or meaning keeps the gate open even when every automated check passes.
2. **Approve shape before fidelity.** For every important section: inspect real references, name the
   section's job, compare at least two genuinely different low-fidelity ASCII silhouettes, decide
   the dominant object and the mobile transformation, then produce one polished direction. Styling
   several near-identical grids, or using polished HTML as the first real composition decision, is
   not exploration.
3. **One section, one job, one dominant object.** Supporting labels and cards may exist, but they
   cannot force the reader to parse a second information architecture. If two adjacent sections make
   the same claim or use the same geometry, combine, rehome or cut one.
4. **Mobile is a composition, not a shrink.** The design gate must show how labels, connectors,
   sequence, evidence and interaction keep their meaning at 375px. A desktop radial or graph may
   become a staged sequence; it may not become an unreadable miniature.
5. **Motion explains causality once.** Use one-shot activation or scroll-linked illumination only
   when it shows how the system behaves. No perpetual dashboard theater. Reduced motion must expose
   the complete final meaning.
6. **Atmosphere must unify the section.** A background image is section ground, not a boxed card and
   not evidence. Crop, wash, text placement and neighboring section colors are judged together.
7. **System consistency is component-level.** Nav, quote treatment, CTA buttons, accordions and
   spacing primitives reuse their live canonical components. A locally similar recreation is a
   regression when a proven global component exists.
8. **Preserve displaced approved work deliberately.** When compression removes a human-approved
   composition, record its source, its reusable grammar, and who owns it next.
9. **Production truth requires deployed pixels.** Source presence and local builds prove
   implementation, not composition. Final gates need the real deployed desktop and mobile page,
   no-overflow and console checks, and a plain-language human review.

### Sketch packet

Before an important section advances to polished HTML or source, its review packet contains:

1. the exact section job and proof obligation;
2. the inspected references, with one transfer and one ban for each;
3. at least two structurally different desktop ASCII silhouettes;
4. the mobile meaning and sequence for each silhouette;
5. relative spacing, background register, dominant object, proof placement and motion endpoint;
6. a collision row naming the page's hero, anchor and proof object; and
7. the selected direction plus the human decision (or an explicit delegated one).

ASCII is a spatial decision object, not a component inventory. The packet may be compact, but it
must make the consequential composition choices visible before craft effort accumulates.

---

## Page archetypes

Rename, merge or cut rows to fit the site. The beat budgets are the point: a budget is what stops a
page from growing a ninth section because there was more to say.

| # | Archetype | Job | Beat budget | Rhythm | Density | Proof-object rule | Signature device |
|---|-----------|-----|-------------|--------|---------|-------------------|------------------|
| A | **Flagship narrative** (`<routes>`) | Take a visitor through one argument to one action | **≤7 primary beats** | the full tonal arc; at least one "engine" beat and one "proof" beat; one closing CTA | medium; each beat = 1 idea + 1 object | ≥1 REAL proof object, unique per page | 1 unique hero medium + 1 unique anchor device |
| B | **System / catalog hub** (`<routes>`) | Orient, then hand off to deep pages | **≤6** | hero → one system beat → light clearings | lower; teaches ONE example in full, links the rest | 1 living system object | 1 architecture map (not a card grid) |
| C | **Publication / editorial** (`<routes>`) | Reading and scanning; earn the next read or a subscribe | **≤6** (masthead + content clearings) | mostly the light reading register | high text density is FINE here (it's reading) | the content IS the proof | 1 masthead |
| D | **Decision** (`<pricing, compare>`) | Compare and decide → buy or book | **≤5** | tight; frame → one comparison beat → CTA | high information density, low decoration | real numbers, tiers, comparisons; no vague claims | 1 comparison object (table, tier cards, fork) |
| E | **Trust / utility** (`<about, contact, faq>`) | Build trust, or complete a task | **≤5** | calm; restful clearings | low; whitespace is the point | credibility, real answers | 1 human object, or a clean form |
| F | **Detail template** (`<[slug] routes>`) | Family resemblance at scale from one shell | **≤4** | lightweight; templates must NOT carry flagship-weight imagery | high; the specimen's content is the page | the specimen itself | shared shell + a per-type accent |

**Cross-archetype rule:** the flagship pages must each read as a DIFFERENT page: unique hero medium
plus unique anchor device. If you can swap the headlines and not tell the pages apart, REJECT.

---

## The four visual asset ROLES (one can NEVER substitute for another)

| Role | What it is | What it may do | What it may NOT do |
|------|-----------|----------------|--------------------|
| **Atmosphere** | a background image or treatment | be the GROUND a beat sits on; set the tonal register | be the FIGURE; occupy a viewport alone; satisfy a proof or device requirement |
| **Evidence** | a real artifact, output, screenshot or dataset | be the proof object; carry the argument | be decorative or generic; be a stock or mock screenshot; recur as wallpaper |
| **Diagram** | a code-native architecture, flow or before/after | be the anchor device; explain structure | be a raster export with baked-in counts, logos or stale labels |
| **Film** | a real product or motion recording | be a proof object mapped to a specific beat's job | repeat across beats without a new purpose; autoplay with sound |

**The substitution rule (blocking):** an **atmosphere** image cannot satisfy a **proof** or **device**
requirement. A beat that needs evidence must carry evidence; a page's anchor device must be evidence
or a diagram, never atmosphere and never a repeated screenshot.

---

## The conversion spine (orthogonal to all four layers — every route carries it)

Every route has exactly ONE conversion job and ONE primary CTA. A beautiful, conversion-dead page
fails its gate.

| Archetype | Conversion job | Primary CTA rule | Analytics event |
|-----------|----------------|------------------|-----------------|
| A Flagship | `<book / subscribe / read next>` | 1 primary CTA in the hero + 1 in the closing beat; ≤2 total | `<event name>` |
| B Hub | read next → deep page | primary = "go deeper"; 1 soft CTA at the close | `<event name>` |
| C Editorial | read next / subscribe | inline "read next" + 1 subscribe unit; no hard sell mid-article | `<event name>` |
| D Decision | buy / book | 1 dominant CTA per option; the comparison IS the persuasion | `<event name>` |
| E Trust / utility | book, or task complete | 1 CTA; on a utility page the form IS the CTA | `<event name>` |
| F Detail | try → book | 1 contextual CTA to the parent flagship | `<event name>` |

Every flagship's primary CTA must fire its event, verified on the deployed page.

---

## The performance and accessibility budget (numeric; measured on the deployed URL)

| Metric | Threshold | How measured |
|--------|-----------|--------------|
| **LCP** | `<≤ 2.5s>` | Lighthouse, mobile emulation, production URL |
| **Above-fold image payload** | `<≤ 1.0 MB mobile / ≤ 1.5 MB desktop>` | sum of hero and any above-fold images |
| **Below-fold images** | lazy-loaded | `loading="lazy"` on every one |
| **Text contrast** | WCAG AA 4.5:1 (3:1 UI) | checked where text meets the lightest AND darkest band of the image behind it |
| **Reduced motion** | honored | `prefers-reduced-motion` stops motion; meaning stays |
| **Touch targets** | ≥ 44×44px | interactive elements |
| **No horizontal scroll** | none at 375px and 1440px | screenshot check |

---

## The knockout gate

Pass/fail checks run against a brief, a prototype or a build. **A blocking knockout is an automatic
REJECT**; the design is not shippable until it clears. Non-blocking means REVISE.

Write each check after a real rejection, and keep the rejection itself in your `DESIGN.md`. The
rows below are the kind of thing that belongs here.

| KO | Check | Why it exists | Blocking? |
|----|-------|---------------|-----------|
| **KO-1** | `<A device you overused>`. _Example: at most one terminal/CLI object per page, only where the rendered interface itself is the proof; the same device on more than one flagship fails._ | repeated decorative device | **BLOCKING** |
| **KO-2** | Every primary beat carries a proof or content object; no beat is atmosphere alone (less than about one viewport of substance over more than one viewport of image) | atmosphere used as content | **BLOCKING** |
| **KO-3** | `<A motif you banned>`. _Example: no contour-line or diagrammatic line art in any background image._ | banned motif | **BLOCKING** |
| **KO-4** | Each flagship has a UNIQUE hero medium and a UNIQUE anchor device | pages with no thesis | **BLOCKING** |
| **KO-5** | A catalog is a scannable clearing AFTER the story, with hierarchy (grouping plus one lead example shown in full); a raw uniform N-card wall as primary content fails | catalog used as story | REVISE |
| **KO-6** | The archetype's beat budget is respected | beat overrun | **BLOCKING** |
| **KO-7** | WCAG AA where text meets the lightest and darkest image band | low contrast | REVISE |
| **KO-8** | The design gate uses side-by-sides against gold references and an independent review BEFORE the owner sees it; "renders, compiles, copy present" is never sufficient | presence mistaken for composition | **BLOCKING (gate design)** |
| **KO-9** | No page is CTA-dead: every route has its conversion job's primary CTA present and its event firing | conversion spine | **BLOCKING** |
| **KO-10** | `<Your background rule>`. _Example: no flat CSS gradient or banded color as a section background; use the sanctioned background component._ | the brand's depth register | **BLOCKING** |
| **KO-11** | No budget-busting hero: above-fold payload within budget; LCP within budget | performance budget | REVISE (BLOCKING well past budget) |

KO-4 is not self-certifiable. Judge the flagship anchors in ONE side-by-side on the literal question
"do these read as different OBJECTS, or as relabelings of one flow diagram?" Distinct geometries are
required (a stack, a ring, a path), and each anchor must embed at least one real artifact.

---

## Compact ASCII archetype examples (the shape each archetype should scan as)

**A — Flagship narrative** (≤7 beats):
```
┌──────────────────────────────────────────┐
│ HERO (unique medium)              [CTA]   │
├──────────────────────────────────────────┤
│ FIRST PROOF: the core claim, shown        │  ← the "engine" beat
│  [the anchor device]                      │
├──────────────────────────────────────────┤
│ SUPPORT: only what clarifies the anchor   │
├──────────────────────────────────────────┤
│ RETURN PROOF: a real artifact or result   │  ← the "proof" beat
├──────────────────────────────────────────┤
│ CLOSING CTA                       [book]  │
└──────────────────────────────────────────┘   5 beats ≤7 ✓
```

**B — System / catalog hub** (≤6 beats; the anchor is a map, not a card wall):
```
┌──────────────────────────────────────────┐
│ HERO "the system"        [see the system] │
├──────────────────────────────────────────┤
│ ARCHITECTURE MAP  (ONE object)            │
├──────────────────────────────────────────┤
│ PILLAR 1 taught in ONE full example  →deep│
│ PILLAR 2 one example  →deep               │   (the hub links; it doesn't reproduce the catalog)
│ PILLAR 3 one example  →deep               │
├──────────────────────────────────────────┤
│ CLOSE  [go deeper / book]                 │
└──────────────────────────────────────────┘
```

**D — Decision** (≤5 beats; the anchor is the comparison object):
```
┌──────────────────────────────────────────┐
│ FRAME "which path"   tight                │
├──────────────────────────────────────────┤
│ COMPARISON OBJECT (tiers / fork / table)  │
│  [Option A [buy]] [Option B [book]] real $│  ← the comparison IS the persuasion
├──────────────────────────────────────────┤
│ CLOSING CTA  [book]                       │
└──────────────────────────────────────────┘
```

---

## How this grammar is used

- **Briefs** declare their archetype, name their hero medium, anchor device and proof object, and
  pass every relevant knockout by construction.
- **Prototypes and builds** are run against the knockout gate as pass/fail, side by side with gold
  references.
- **A reviewer** reads this file and cites it by rule.
- **After each shipped page**, add what it taught to the amendments, and any new rejection to the
  checks and to your rejections list.

Automated scores cannot close a human visual gate.
