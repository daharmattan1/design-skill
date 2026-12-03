# Example: a rejections list

This is what a project's list of rejected designs looks like after a few months of use. Each entry
is a design that was sent back: what was built, what the owner said, and what replaced it.

**These are one project's records, with names removed. They are not rules for your project.** The
design skill never loads this file. It is here to show the form, because a list like this is the
most useful thing a project can keep: "you already rejected exactly this" steers the next design
better than any general advice. Your own entries go in your project's `DESIGN.md`, under Do's and
Don'ts (the skill offers to add them when you send something back).

Some entries here are one owner's taste (the banned background motif, the limit on terminal
screenshots). Others are closer to general lessons (a self-score is not approval; checks that test
presence do not test composition). Both kinds belong in a list like this. Only the owner can say
which is which.

---

## Pairs with the owner's verbatim verdict

### 1. Flat, borderless product cards
- **BAD:** product-page prototype v1 cards: plain rectangles, no depth treatment.
- **Owner (verbatim):** *"graphically the cards are flat, no borders nothing especially great."*
- **GOOD:** locked onto a card recipe that had already shipped and been approved elsewhere on the site: a colored rail per card, real surface depth (translucent fill, blur, shadow and ring), colored hover glow, dot headers. It became the card standard.

### 2. A concept rendered as a literal UI box
- **BAD:** the diagram's central idea drawn as one more labeled node inside a ring diagram.
- **Owner (verbatim):** *"[that] thing doesnt need to be a box in the loop it IS the loop so we can replace that."*
- **GOOD:** removed the box; the returning arrow of the ring carries the meaning structurally, with one short label at the hub, not a labeled component.

### 3. AI-slop card copy — the copy process skipped
- **BAD:** product-page card copy written inline while designing.
- **Owner (verbatim):** *"the copywriting [process was] clearly not run on the cards because...its ai slop."*
- **GOOD:** the copy went back through the project's copywriting and editing process and came out at the standard of the rest of the page. Design constrains copy, but copy still runs its own process.

### 4. The "meh" centerpiece — 20/25 self-score, owner-rejected
- **BAD:** a deployed centerpiece section pairing a terminal with a dashboard. The generating agent's self-critique scored it **20/25, "SHIP, gate-eligible."**
- **Owner (verbatim):** *"frankly i dont think its that great. the spacing is off ... the terminal doesnt show anything especially amazing and overall i dont feel like its telling the end all be all amazing story ... the background is kind of flat. its just meh overall although i like the box design and layout on the right side except for the weird spacing against the terminal on the left."*
- **GOOD:** put on HOLD for rework, preserving only the right-side KPI-tile layout. **The lesson is the point: a numeric self-score of 20/25 does NOT equal owner approval.** The ship gate is the owner's eye plus rendered evidence, never a self-rubric.

### 5. Contour lines as generic texture
- **BAD:** explicit topographic contour-line textures used as generic background atmosphere, including a hero with contour-line art behind the H1.
- **Owner:** banned from all generated backgrounds, in rather stronger words. Nuance (verbatim): *"a deliberate map is different than a contour line background"*. A named map metaphor stays; lazy generic line texture doesn't.
- **GOOD:** painterly, foggy, dissolved background fields with no diagrammatic line work, unless it is a deliberate named map.

## Pairs backed by a scored knockout test + named gate

### 6. The same terminal device repeated across pages
- **BAD:** the same dark terminal screenshot as the primary device on three different pages, four to six times each, showing generic prompt text and not proof.
- **Verdict:** REJECT. Knockout: "≤1 terminal/CLI object per flagship page; two or more on one page, OR the same device on more than one flagship = automatic REJECT."
- **GOOD:** at most one terminal per flagship, only where the rendered interface itself IS the proof.

### 7. Atmosphere occupying the content slot
- **BAD:** the upper third of a hub page: a full-viewport foggy gradient and two lines of text. About 1,800px of scroll carrying almost no information.
- **Verdict:** REJECT. Knockout: "every primary beat must carry a proof or content object; less than about one viewport of substance over more than one viewport of image = REJECT."
- **GOOD:** atmosphere breathes BETWEEN figures (a diagram, real-copy cards, named pull-quotes) but is never itself the figure.

### 8. Verification rewarded presence, not composition
- **BAD:** a page's build gate PASSED (15 of 15 text-presence checks, build green) on a render.
- **Verdict:** the owner then called the same page, visually, a four-letter word. Every check tested existence; none tested rhythm, density or originality.
- **GOOD:** the design gate now requires side-by-sides against gold references, the knockout set, and an adversarial review BEFORE the owner sees it. "Renders, compiles, copy present" is necessary and never sufficient. **This anti-example is the reason the ship step ends in rendered evidence plus independent review, not a checkbox.**

### 9. Centerpiece v1 — the flat spreadsheet table
- **BAD:** the original deployed centerpiece: a plain `<table>` on a grey-green wash. **Scored 7/25.**
- **Verdict:** RETHINK. Four knockouts: muddy same-tone background; flat depth (1 plane where 3 or more are needed); "styled box, not a product object"; desktop shrunk onto mobile (columns clipped off-screen at 375px).
- **GOOD:** rebuilt as an integrated terminal-plus-dashboard object with at least three depth planes and a genuine single-column recompose on mobile. (That rebuild is pair 4: better, and still sent back.)

### 10. Structural-template repetition down a whole page
- **BAD:** after the hero and the architecture section, every idea on the page was re-expressed as tabs, cards or inventories, restarting the reading model each time. **Scored 12/25 → creative-direction reset.**
- **Verdict:** the emotional curve ran "intrigue → comprehension → **administration**" when it should have kept building toward wanting the thing.
- **GOOD:** preserve the two signature objects; make every following section perform a distinct causal job. Never "make the cards prettier." Stop converting every idea into a mini product interface.

### 11. Four peer tabs where one object was needed
- **BAD:** a section showing a finished piece of work and the three things that produced it as four equal browser tabs, with count clutter and flat nested repetition. **Scored 11/25.**
- **Verdict (verbatim):** *"the surface is busy and flat"*; the inputs did not visibly cause the result, and the reader had to click through tabs to infer the flow.
- **GOOD:** the inputs recomposed as CAUSES feeding one visible result; the least important one demoted to a lighter section after it. A removal ledger listed the retired copy and tab types, each of which had to grep to zero after the fix.

---

**Writing an entry.** Record what was built, the verdict in the owner's own words, what replaced
it, and the date. If you look for a rumored rejection and cannot find where it was said, do not
write the entry.
