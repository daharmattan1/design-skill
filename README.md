# design-skill

A design skill for AI coding agents. Show it a page, ask it to interview you, or ask it to design something from scratch. It works from whatever you already have, and it doesn't need you to have anything.

## One real page

This is the weekend page of [Bmore Families](https://bmorefamilies.com/events/this-weekend), a family events site I run. The skill was asked: "the events list feels busy on a crowded weekend, what's wrong with it?"

| 8 December | 23 December |
|---|---|
| <img src="examples/images/weekend-before.png" width="420" alt="Three columns of event cards, each with a two-line title, a summary and three to five coloured labels"> | <img src="examples/images/weekend-after.png" width="420" alt="Two columns of short rows, each with a title, one type label, the time, the place and the price"> |

It measured the page before answering:

- The weekend picks weren't the problem. A block below them, "Also open this weekend", had 144 full cards and took up 72% of the page on desktop and 77% on a phone. It said to trim that block or turn it into short rows.
- Cards carried up to five labels each, and some of them ("Commercial", "Open to All") mean nothing to a parent. It said to keep the price and one type.
- On a phone, the first event only showed up after a full screen of navigation.

The page was rebuilt four days later, with its own brief and its own review, so this isn't proof that the skill did it. The [full answer is here](examples/weekend-page-review.md), including what it said it couldn't check.

## What you can ask it

- **"Here's a page."** A file, a URL or a screenshot, plus whatever is bugging you. For a one-line remark ("the hero feels off") you get a short answer: the likely causes, each pointing at something specific, and the first change it would make. Ask for a full review and you get one.
- **"Interview me."** For when you don't know what you want yet. One question at a time, each with a guess, and by the third question it shows you a direction and a rough sketch to react to.
- **"Design this from scratch."** It works out the subject, the audience and the one job of the page, sketches two different layouts (and what each turns into on a phone), recommends one, and builds it if you asked for a build.
- **"Make this better."** Bolder, calmer, tidier, sturdier, clearer wording. It does one kind of pass at a time and shows you what changed.
- **"Is this ready to ship?"** Yes, not yet, or can't tell, in the first line, then the blockers.

It also does user flows, wireframes, diagrams and charts.

If your project already has design rules, a style guide, a theme config or just an existing site, it uses them, and they win over anything in the skill. If you have none of that, it doesn't stop and it doesn't ask you to write any.

## How it behaves

Four rules do most of the work:

1. **It starts from what exists.** What you just said comes first, then your written rules, then the existing site, then any reference you pointed at. Its own advice comes last. It tells you in one line what it's working from.
2. **It looks before it judges.** It uses a real screenshot when it can get one. When it can't, it reads the source and says so. It won't call something visually fine from code alone.
3. **It answers at the size of the question.** A short remark gets a short answer.
4. **It acts unless asking is cheaper than guessing wrong.** If you say "this feels off" it tells you why. If you say "fix it" it fixes it. If you ask for a review it doesn't touch anything.

It has no look of its own. No fonts or palettes are banned unless your project bans them.

Some of its instructions came from designs I sent back:

- When someone asks for one change, keep the rest as rich as it was, and list anything removed.
- "Too prominent" means turn it down. It doesn't mean delete it.
- After one miss on the look, stop building full versions and show two or three cheap ones side by side.
- Check a whole page at the widths between phone and desktop too, because that's where cards get cut off.
- Don't show a rough data check as if it were the page.

## Keeping what you decide

When a session ends with real decisions (a direction you liked, a rule you stated, a design you sent back), it offers once to save them to a `DESIGN.md` in your project. Say no and it drops it. Say yes and the next session starts from them.

## The reference library

Behind the short job files there is a lot of depth: 41 references, about 530 KB. The skill is told to open the one or two references that fit a page-sized task and read the section it needs. It doesn't always (see "How I use it" below). A one-line question still gets a quick answer.

| Area | What's in it |
|---|---|
| Patterns and templates | Section patterns (heroes, social proof, features, pricing, CTAs, footers), complete page templates, six page archetypes, 25+ components with their states, modern layouts |
| Motion and color | Micro-interactions, animation patterns and timing, color theory, design system starters, starting points for a blank project |
| Craft and quality | Fatal flaws, the AI slop test, the accessibility guide, hardening patterns, UX writing, a validation loop, design foundations, aesthetic directions |
| Method in depth | Review rubrics, direction moves (bolder, quieter, simpler), the polish checklist, the hardening method, design-system extraction, design principles with worked code, copy and clarity, UX methods |
| UX | User flows, wireframe patterns, information architecture, usability heuristics, research synthesis, interactive evidence products |
| Diagrams | The visual design contract protocol and a diagram grammar |
| Worked examples | Three case studies: a color palette that took three rounds, a color system whose elements blurred together, and a background image that fought its text |

[`references/library/README.md`](skills/design/references/library/README.md) is the index: every file, its sections, and which job file opens it.

The library gives structure and states. Color, type and size come from your project, or from the subject when the project has none.

## How I use it

It's a bit of a jack of all trades, but it's also loaded full of design best practices. So in some ways it's a normal skill, and in a lot of ways the skill itself is a reference library: UX and design principles from dozens of sources, covering page templates, section patterns, components, color, motion, accessibility, wireframes and various other heuristics.

The downside is that it doesn't always "work" beautifully as a native skill. I often ask it explicitly to go look at the reference material for the type of work we're doing, and to say which of it is useful.

I forked this from my main repo's design skill, which was tightly woven into a lot of examples and branding that wouldn't carry over to you. When I cleaned it out I also tried not to require that reference material, and tested against that, but you might hit some edge cases.

I'm confident there are a lot of great, verified design truths in here that really talented designers have codified, and it's a good base to adapt and make your own. It's also all about breaking the rules and applying your own taste.

If you make improvements or have feedback, let me know so I can fold it in.

## Strict review, if you want it

Off by default. Turn it on by asking ("do a strict review") or by putting `Design review: strict` in your project's instructions. Then:

- it captures real screenshots at 375 and 1440 wide, and checks for sideways scroll and leftover placeholder text;
- a second agent reviews them in a fresh context with read-only tools. It never sees the builder's reasoning or the builder's opinion of its own work;
- that reviewer can only fail a page for something broken, something that contradicts your own written rules, or a page that doesn't do its job. Its taste goes in the notes;
- the verdict is hashed against the exact screenshots and source files it looked at. Change either and the verdict is void.

## Install

It's plain markdown plus three small scripts, so anything that can read a file can use it: Claude Code, Codex, Gemini CLI, Cursor, or an agent you built yourself. The quickest way, if you have Node, is the [skills](https://github.com/vercel-labs/skills) installer, which asks which agent to install it for:

```bash
npx skills add daharmattan1/design-skill
```

Or clone it and pick one of the routes below:

```bash
git clone https://github.com/daharmattan1/design-skill
```

**Any agent.** Put the `skills/design/` folder somewhere the agent can read (it carries everything, the reviewer's instructions and the licence included), and add one line to your project's agent instructions (`AGENTS.md`, `CLAUDE.md`, whatever yours reads):

```
For design work, read path/to/skills/design/SKILL.md and follow it.
```

**Claude Code, copied into a project:**

```bash
mkdir -p your-project/.claude/skills your-project/.claude/agents
cp -r design-skill/skills/design your-project/.claude/skills/
cp design-skill/agents/design-reviewer.md your-project/.claude/agents/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force your-project\.claude\skills, your-project\.claude\agents
Copy-Item -Recurse -Force design-skill\skills\design your-project\.claude\skills\
Copy-Item design-skill\agents\design-reviewer.md your-project\.claude\agents\
```

**Claude Code, as a plugin.** For one session, from a shell:

```bash
claude --plugin-dir ./design-skill
```

To install it, inside Claude Code:

```
/plugin marketplace add ./design-skill
/plugin install design-skill@design-skill
```

Then just talk to it. In Claude Code you can also type `/design` (as a plugin, `/design-skill:design`) and say what you want.

Everyday use needs nothing else. Strict review needs Node with `playwright` or `playwright-core` for the screenshots (`playwright-core` will use a Chrome or Edge you already have) and a second agent or a fresh session for the reviewer, whose instructions are [`references/design-reviewer.md`](skills/design/references/design-reviewer.md). Python 3 is only needed to record the verdict and check it later; without it the review still runs.

## Layout

```
skills/design/
  SKILL.md              the router: where you are, what it reads, the quick look, the ship check
  references/
    make.md             design or redesign something
    review.md           findings only
    improve.md          change an existing page: direction, polish, harden, wording
    interview.md        find out what you want
    project-rules.md    use your rules, write them down, add decisions
    structure.md        flows, wireframes, site structure
    diagrams.md         diagrams, charts and data stories
    checks.md           states and edge cases, wording, machine-made tells
    ship.md             strict review
    design-reviewer.md  instructions for the second agent in strict review
    library/            the reference library (index in library/README.md)
      design-ui/        patterns, templates, components, motion, color, accessibility, craft
      ux/               flows, wireframes, structure, heuristics, research
      diagrams/         the visual contract protocol and diagram grammar
      methods/          review rubrics, direction moves, polish, extraction, principles
    vendor/             third-party guidance, verbatim, with licences
  templates/DESIGN.md   a blank rules file
  scripts/              screenshot capture, and the two record scripts for strict review
agents/design-reviewer.md   the same reviewer instructions, packaged as a Claude Code agent
examples/               a full review of a real page, one project's rejections list, reference
                        translations and page grammar
tests/                  tests for the scripts
```

## What isn't in here

- **A brand.** The patterns and components in the library are structures to restyle, not a look to adopt.
- **Enforcement.** The scripts can tell you whether a review is still valid. Wiring that into a commit hook is on you ([`scripts/README.md`](skills/design/scripts/README.md) has an example).

## Credits and licence

Apache-2.0. See [LICENSE](LICENSE). [NOTICE.md](NOTICE.md) lists the work this builds on: Anthropic's frontend-design skill and Vercel's Web Interface Guidelines (both included verbatim and read by the skill), Google's design.md format, Impeccable by Paul Bakaus, interface-design by Damola Akinleye, and others.

Built by Victor Sowers.
