---
description: "Vendor Manifest — the third-party craft references vendored (pinned) into this skill, with source, commit, licence and role scope."
---
# Vendor Manifest — external craft sources

Third-party design and craft references vendored **pinned** under `references/vendor/`. These are NOT
ours: do not hand-edit them. Re-vendor from the pinned commit and record any local change here.
Role scope governs authority: **correctness/technique** sources are authoritative on technique;
**aesthetic** guidance is ADVISORY only, and the user's words and the project's own rules outrank
every external source on how things look.

| # | Source repo | Files | Pinned SHA | License | Fetched | Role scope | Local deltas |
|---|-------------|-------|-----------|---------|---------|-----------|--------------|
| 1 | [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | `AGENTS.md`, `command.md`, `LICENSE` | `4ecfb9fb8d1d3b7009674869b3aaee2f904042e1` | MIT | 2026-12-23 | **AGENTS.md: correctness = authority** (a11y, forms, hydration, performance, animation mechanics); **aesthetic = advisory only** (its `## Design` section on shadows, radii, hue and contrast never overrides a project's rules). **command.md:** the `file:line — finding` review-output convention. Vercel-specific bits (`nuqs`, Vercel components) do not transfer. | none (verbatim) |
| 2 | [anthropics/skills](https://github.com/anthropics/skills) `frontend-design` | `frontend-design.md`, `LICENSE.txt` | `41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f` | Apache-2.0 | 2026-12-23 | **aesthetic = ADVISORY only** (external "what good taste looks like": grounding a page in its subject, spending boldness in one place, and the signs of a generated page). The project's rules win. The skill reads it when designing from nothing. Its default looks and type tells are also summarised in `references/checks.md`. | text verbatim; file renamed from `SKILL.md`, because some tools register every file of that name as a separate skill |
| 3 | [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | `spec.md`, `LICENSE` | `db977b3c1d1f309269f43d5d17ae828d54bd6ae3` | Apache-2.0 | 2026-12-23 | **format/structure spec**, not correctness or aesthetics: how to WRITE a DESIGN.md token contract (YAML frontmatter tokens + prose; sections Overview/Brand & Style, Colors, Typography, Layout, Elevation, Shapes, Motion, Voice, Components). An alpha spec: watch for breaking changes. | none (verbatim) |


## Checksums (sha256 of the files as vendored)

Fetched from `raw.githubusercontent.com` at the pinned commits above. Upstream paths:
`AGENTS.md`, `command.md`, `LICENSE` (Vercel); `skills/frontend-design/SKILL.md`,
`skills/frontend-design/LICENSE.txt` (Anthropic); `docs/spec.md`, `LICENSE` (Google).

| File | sha256 |
|---|---|
| `vercel-web-interface-guidelines/AGENTS.md` | `35411b4a2dcfa651fd33706a92cc860947364b521643107fbf3116abe3826d44` |
| `vercel-web-interface-guidelines/command.md` | `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234` |
| `vercel-web-interface-guidelines/LICENSE` | `6cd1609c9c12233507cdd2ce0d32e9a721e3c27494951be06b90090deeeb7af2` |
| `anthropic-frontend-design/frontend-design.md` | `d91970639e9f5c37682ac7ab60094d35f1c7c1f38d731bd56396563aee10c1d3` |
| `anthropic-frontend-design/LICENSE.txt` | `0d542e0c8804e39aa7f37eb00da5a762149dc682d7829451287e11b938e94594` |
| `google-design-md/spec.md` | `8cb9671805be22b27ab12e4613312682716115fd40d6b17b5152dc11e9c99f7a` |
| `google-design-md/LICENSE` | `1bdd03995456d191707e379eb06ceac20cf30d520bec90c97c2b6d220906c66e` |

_Maintainer note: re-checking these against upstream each quarter is a job for a person, not for an
agent using this skill._

## Assessed, NOT vendored (with reason)

| Source | Why skipped |
|--------|-------------|
| Generic style-template packs (Glassmorphism / Brutalism / Material and the like) | A bundle of ready-made looks is the opposite of designing from the subject or from a project's own rules. |
| Framework best-practice rule sets (React, Next.js and similar) | They belong to the build, not to design. |

## WIG autocomplete contradiction

`AGENTS.md` and `command.md` differ on autocomplete. **Resolved position (per AGENTS.md):**
autocomplete ON + a meaningful `name` + the correct `type`/`inputmode`, **password-manager and 2FA
compatible, allow pasting codes.** Any `command.md` guidance to the contrary is overridden here.
