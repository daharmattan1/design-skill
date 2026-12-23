# Example: a review of a crowded events page

This is what a full review looks like on a real page. The page is "This weekend" on
[Bmore Families](https://bmorefamilies.com/events/this-weekend), a family events site I run. The
skill had the live page, its source and the site's `DESIGN.md`. It was asked one question:

> The events list feels busy on a crowded weekend, what's wrong with it?

The reply below is from 5 December 2026. File paths, component names and line numbers are taken out,
because the site's code is private, and some findings are shortened. The numbers are as it gave them.

## The page then, and now

| 8 December | 23 December |
|---|---|
| ![Three columns of event cards, each with a two-line title, a summary and three to five coloured labels](images/weekend-before.png) | ![Two columns of short rows, each with a title, one type label, the time, the place and the price](images/weekend-after.png) |

Both pictures show the "Also open this weekend" block, at the same scale, with mostly the same
events. It held 142 cards on 8 December and took about 13,700 pixels. On 23 December it held 101 rows
in about 4,800. That is roughly half the height for each event.

The page was rebuilt on 9 December, by a different session with its own brief and its own review. So
this shows what the skill noticed and what the page became. It does not prove one caused the other.

[The whole page at both dates, side by side](images/weekend-length.png)

## The reply

**The short answer:** the busy feeling is mostly the bottom two-thirds of the page, not the weekend
picks. You already trimmed each day to 9 cards behind "Show all". The "Also open this weekend" block
below them has no trim, so 144 full cards follow, and each card carries three chips on average.

### Findings, most important first

1. **[hurts] "Also open this weekend" shows every listing as a full card.**
   - What: 144 cards with images, summaries and chips. They fill 13,500 of the page's 18,839 px on
     desktop (72%) and 34,760 of 45,076 px on a phone (77%). Saturday and Sunday together show 18
     cards before "Show all".
   - Why it matters: a parent scrolling past the weekend picks hits 40-plus phone screens of holiday
     train gardens and run-through-January exhibits. The section's own intro says these are "not what
     makes this weekend different", but they get the most space on the page.
   - Fix: show the top 6 and put the rest behind "Show all 144 open this weekend". Or render it as
     one-line rows like "Weekly regulars" (title, open through, venue), which takes about a tenth of
     the height.

2. **[hurts] Too many chips per card, and several mean nothing to a parent.**
   - What: cards carry up to 5 chips in five different styles. Labels like "Commercial", "Open to
     All" and "Parks & Rec" are back-office categories. The badge system in your `DESIGN.md` names
     five badges, and none of these are among them.
   - Why it matters: in a 3-wide grid that is 9 to 15 small coloured pills per row of cards, all the
     same size as the price, so the price and FREE stop standing out.
   - Fix: on this page, keep the cost badge and one type chip. The card is shared by every category
     page, so I'd check with you before touching it.

3. **[hurts] Nothing on the page says "start here".**
   - What: the lists are ranked best first, but all 9 cards per day carry the same size and weight.
     The TOP PICK badge in `DESIGN.md` never appears.
   - Why it matters: with 378 Saturday events, a parent needs the first three picks to look like
     picks. When everything has the same weight, the coloured bars and chips become the most prominent
     things on the page.
   - Fix: mark the top 3 per day with the existing TOP PICK badge, or run the first card of each day
     across two columns.

4. **[hurts, phone] The first event shows only after a full screen of navigation.**
   - What: the first event title sits at 1,095 px. Above it come the breadcrumb, a two-line label, a
     three-line title, a five-line intro, nine browse pills on three rows, and the jump-to-day row.
   - Why it matters: on a phone a parent sees no event at all on arrival.
   - Fix: cut the intro to its first sentence and make the browse pills one side-scrolling row on
     mobile. That row is shared too, so ask first.

5. **[polish, trust] "Weekly regulars" includes things that are not on this weekend.**
   - What: the intro says "On every week, so they're on this weekend too", but some rows run on
     weekdays or monthly.
   - Why it matters: one wrong row makes a parent doubt the others.
   - Fix: filter the regulars to series that meet on Friday, Saturday or Sunday, or retitle the block.

6. **[polish] Details that depart from your rules.** The card's surface, border and radius differ from
   the ones in `DESIGN.md`. A comment in the code says the white card was chosen on purpose, so treat
   this as a question, not a fault. One chip uses a raw framework colour, and two spacing values are
   not on the scale.

### Checks run

- **Seen** (rendered at 1440 and 375): page structure, section order, chip counts on visible cards,
  the trim with "Show all", the phone's first screen, no sideways scroll, no placeholder text.
- **Measured on the live page:** page height, section positions, 144 cards in "Also open", chip
  averages, the first card's position on a phone.
- **Inferred from source:** no limit on "Also open", the conditions for each chip, the empty state.
- **Not checked:** colour contrast of the chips, hover and focus states, the expanded lists.

### Next

1. Trim "Also open" (finding 1). It touches this page only and removes about 70% of its height.
2. Thin the chips and add TOP PICK (findings 2 and 3). This touches the shared card, so it needs your
   yes.
3. Want me to make change 1 now and show you the before and after at 375 and 1440?
