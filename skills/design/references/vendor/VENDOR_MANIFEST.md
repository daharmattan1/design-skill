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
| 1 | [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | `AGENTS.md`, `command.md`, `LICENSE` | `e3d624baaf29dc1fc645aff3e38f03e564d2d6b1` | MIT | 2026-08-17 | **AGENTS.md: correctness = authority** (a11y, forms, hydration, performance, animation mechanics); **aesthetic = advisory only** (its `## Design` section on shadows, radii, hue and contrast never overrides a project's rules). **command.md:** the `file:line — finding` review-output convention. Vercel-specific bits (`nuqs`, Vercel components) do not transfer. | none (verbatim) |
| 2 | [anthropics/skills](https://github.com/anthropics/skills) `frontend-design` | `SKILL.md`, `LICENSE.txt` | `f379e5ad66e2febc1616cf8d6284666fecbe514e` | Apache-2.0 | 2026-08-17 | **aesthetic = ADVISORY only** (external "what good taste looks like": hero-as-thesis, one signature element, an anti-generic process). The project's rules win. The skill reads it when designing from nothing. Its "three current AI-default looks" are also summarised in `references/checks.md`. | none (verbatim) |
| 3 | [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | `spec.md`, `LICENSE` | `9bf8eae67128b6cc55ad9bf86665767deb4c11cd` | Apache-2.0 | 2026-08-17 | **format/structure spec**, not correctness or aesthetics: how to WRITE a DESIGN.md token contract (YAML frontmatter tokens + prose; sections Overview/Brand & Style, Colors, Typography, Layout, Elevation, Shapes, Components). An alpha spec: watch for breaking changes. | none (verbatim) |


## Checksums (sha256 of the files as vendored)

Fetched from `raw.githubusercontent.com` at the pinned commits above. Upstream paths:
`AGENTS.md`, `command.md`, `LICENSE` (Vercel); `skills/frontend-design/SKILL.md`,
`skills/frontend-design/LICENSE.txt` (Anthropic); `docs/spec.md`, `LICENSE` (Google).

| File | sha256 |
|---|---|
| `vercel-web-interface-guidelines/AGENTS.md` | `113bce3da621b21bfd7cda006a20cbbdb9f3b1aee71bfa41150d460bebd41891` |
| `vercel-web-interface-guidelines/command.md` | `5a775e6411f790f518dbc9c1fa7c50a89e6873502d9a3530a6eb223a590bcfe8` |
| `vercel-web-interface-guidelines/LICENSE` | `6cd1609c9c12233507cdd2ce0d32e9a721e3c27494951be06b90090deeeb7af2` |
| `anthropic-frontend-design/SKILL.md` | `1608ea77fbb6fc30d13a97d12cfa8ebf31358d40f0dd97beed24829d6b3f45dd` |
| `anthropic-frontend-design/LICENSE.txt` | `0d542e0c8804e39aa7f37eb00da5a762149dc682d7829451287e11b938e94594` |
| `google-design-md/spec.md` | `8f297a7bd38cf08bde06c96f5eea2ebfcd9930a8bc1dfe964f8e8dec894e691a` |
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
