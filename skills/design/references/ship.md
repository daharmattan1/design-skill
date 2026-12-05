---
description: "Strict review, opt-in: rendered evidence, an independent reviewer in a fresh context, and a verdict bound by hash to exactly what was reviewed."
---
# Strict review (opt-in)

Use this only when the user asked for it ("strict", "independent review", "full ship check") or
the project's instructions or `DESIGN.md` say `Design review: strict`. The everyday ship check in
`SKILL.md` needs none of it.

What strict review adds: the page is judged from real screenshots by a reviewer that did not build
it and never sees the builder's reasoning, and its verdict is tied to the exact screenshots and
source files it looked at. Edit either afterwards and the verdict no longer counts.

What it does not do: it does not prove the design is good, and nothing here is tamper-proof. The
records are hashes in JSON files, not signatures. Never treat them as a gate on changes from
people you do not trust.

## Conventions

- `<skill>` is the folder that holds `SKILL.md`. Use its real path, wherever this skill is
  installed.
- Run every command from the project root. Each command below is one line. Quote any path that
  contains spaces. Use `python3` where `python` is not available.
- Which page: the one the user named. If they named none, the UI that changed; with no diff to go
  on, ask which page.

## What you need, and what to do without it

| Missing | Do this |
|---|---|
| The page is not built or will not run | Stop and say so. Never trigger a production deploy to get evidence |
| No way to render (no browser) | Stop and say so. A review from source is not a strict review |
| No second agent or fresh session you can start | Do steps 1 and 2, then give the user the reviewer request from step 3 and the path `<skill>/references/design-reviewer.md` to run in a new session. Record the verdict when they bring it back. Never review your own work and record it as independent |
| No Python | Do steps 1 and 3. Skip steps 2 and 4. Report the verdict as "not recorded, not hash-bound". Do not claim an attestation exists |

## 1. Capture the evidence

```
node "<skill>/scripts/capture.mjs" <url-or-html-file> --out _workspace/design_evidence/<slug>
```

This writes full-page screenshots at 375 and 1440 wide and an `evidence.json` recording, per
width, whether the page scrolls sideways, which elements extend past the edge (`LOOK` means open
the screenshot and decide whether it is clipped content or a deliberate bleed), and whether
placeholder text was found. The page loads with reduced motion requested, so a load animation is
not caught half way.

It needs `playwright` or `playwright-core` where you run it, and prints what to install if neither
is there. Ask before adding a dependency to the project. Any other capture tool is fine if it
leaves the same folder: PNGs and an `evidence.json` at the top level.

Capture each state that matters, not just the happy path. Each run overwrites `375.png`,
`1440.png` and `evidence.json` in its folder, so capture an empty state, an error or a
long-content case into its own folder (`--out _workspace/design_evidence/<slug>_empty`), then copy
those PNGs into the main folder under clear names (`375-empty.png`) before step 2.

Contrast and off-system values are recorded as `NOT_TESTED`. If you check them yourself, put the
result in your message to the owner, not in the evidence folder.

## 2. Freeze what will be reviewed

```
python "<skill>/scripts/design_attestation.py" fingerprint _workspace/design_evidence/<slug> --source <each source file under review>
```

It prints two lines: the evidence hash, then the source hash. Keep both. From here on, add nothing
to the evidence folder and do not edit the source files under review.

Optional, and only when the project has written rules files: record which ones this work was held
to. (`--canon` takes the rules files; the name is historical.)

```
python "<skill>/scripts/design_session.py" write --mode ship --pages <page files> --canon <rules files>
```

## 3. Hand it to the reviewer

Start a reviewer in a fresh context with read-only access to files and images: a sub-agent, or a
new session. Its instructions are `<skill>/references/design-reviewer.md`. (In Claude Code the same
text is installed as the `design-reviewer` agent, or `design-skill:design-reviewer` as a plugin.)
Give it exactly this and nothing else:

```
Review this page for shipping.
Evidence folder: <absolute path>
Source files under review: <absolute paths>
Project rules files: <absolute paths, or "none">
What the page is for: <one or two sentences from the request or the project, not your opinion>
Departures the owner asked for: <each place this page knowingly departs from a written rule, with the owner's words, or "none">
Skill folder: <absolute path of <skill>>
```

Do not include your reasoning, your own assessment, a score, or a description of what you
intended. The reviewer judges the pixels.

It returns a verdict (PASS, REVISE or FAIL), findings that each cite something specific, and
notes. Save the findings exactly as returned to a file beside the evidence folder, not inside it,
for example `_workspace/design_evidence/<slug>.findings.json`, as a JSON list of
`{"summary": ..., "reference": ..., "severity": ...}`.

## 4. Record the verdict

```
python "<skill>/scripts/design_attestation.py" write _workspace/design_evidence/<slug> --reviewer design-reviewer --verdict <PASS|REVISE|FAIL> --expect-bundle <evidence hash> --expect-source <source hash> --findings _workspace/design_evidence/<slug>.findings.json --source <each source file under review>
```

It refuses if the evidence or the source changed since step 2, if a source file is missing, or if
a finding has no reference. Record the verdict the reviewer gave. Never upgrade it.

To check a record later (this is also what a commit hook would call):

```
python "<skill>/scripts/design_attestation.py" check _workspace/design_evidence/<slug>
```

It exits non-zero unless there is a PASS, the screenshots are unchanged, and every recorded source
file is unchanged.

## 5. Tell the owner

One short message:

1. the screenshots, both widths, as files or links;
2. the preview URL;
3. the verdict and the reviewer's findings, each with what it points at;
4. the mechanical results: sideways scroll, anything past the edge, placeholder text, and what was
   not tested;
5. whether the verdict was recorded, and where.

Never describe the page in place of showing it. The owner makes the final call.

**On REVISE or FAIL, report the findings and stop.** A strict review is a review: it does not
authorize edits. If the user has also asked you to fix what it finds, make the fixes inside that
scope, then start again from step 1. A verdict cannot be patched.

## Limits

Strict review authorizes nothing else. Do not commit, deploy or install a hook because a review
passed. If the owner wants the check enforced, `<skill>/scripts/README.md` has a pre-commit
example for them to adopt.
