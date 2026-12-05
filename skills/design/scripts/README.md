# Optional design checks

All three scripts are optional. They are conventions with hashes, not signatures: they make a
skipped step or a changed file loud, but they cannot prove who did what. Never use them as a gate
on changes from people you do not trust.

Run every command from the project root. Script names are shortened below: call each by its path,
for example `python "path/to/skills/design/scripts/design_attestation.py" ...`. Each command is one
line; quote paths that contain spaces. The Python scripts need only the standard library (3.8+); use `python3` where `python` is
not available.

## capture.mjs: render the page and save evidence

    node capture.mjs <url-or-html-file> [--out <dir>] [--widths 375,1440] [--name <slug>] [--wait <ms>] [--motion]

Saves a full-page `<width>.png` per width and an `evidence.json`: whether the page scrolls
sideways, which elements extend past the edge even when the page does not scroll
(`nothing_past_edge: LOOK` means open the screenshot; it may be clipped content or a deliberate
bleed), and placeholder text. Contrast and token drift are marked NOT_TESTED. The page loads with
reduced motion requested and a 600 ms settle, so a load animation is not caught half way;
`--motion` and `--wait` change that. Only `http:`, `https:` and `file:` targets are accepted.

Default folder: `_workspace/design_evidence/<slug>` under the current directory. `--name` only sets that
`<slug>`; with `--out` it does nothing, and files are always named `<width>.png`, so give each
capture its own `--out` folder. It refuses to
write into a folder, or over a file, that is a symbolic link.

Needs `npm i -D playwright` then `npx playwright install chromium`, or `npm i -D playwright-core`
to use an installed Chrome or Edge. The package is looked up from the current directory first,
then beside the script. To keep the dependency out of the project, install it in a scratch folder
and run from there with absolute paths for both the page and `--out`.

Exit 0 = captured (a failed check is data, not an error), 1 = Playwright missing or capture failed,
2 = bad usage.

## design_attestation.py: a reviewer's verdict tied to the exact evidence

    python design_attestation.py fingerprint <evidence_dir> [--source src/a.tsx ...]
    python design_attestation.py write <evidence_dir> --reviewer design-reviewer --verdict PASS --expect-bundle <evidence hash> [--expect-source <source hash>] [--findings findings.json] [--source src/a.tsx ...]
    python design_attestation.py check <evidence_dir> [--reviewer NAME] [--source src/a.tsx ...]

A bundle needs `evidence.json` (a JSON object) and at least one `.png`, both at the top level.
`fingerprint` prints the evidence hash, and the source hash on a second line when `--source` is
given. Take it before the reviewer looks, and pass both back to `write`, so the verdict lands on
the bytes that were reviewed. Findings are a JSON list of `{summary, reference, severity}`.
`fingerprint` and `write` exit 0, or 2 when refused. `check` exits 0 only for a PASS whose
screenshots and recorded source files are unchanged; otherwise 1 with `INVALID: <reason>`.

Source paths are recorded relative to the project root, which is the current directory unless
`DESIGN_PROJECT_DIR` is set. The evidence folder path is taken as given.

## design_session.py: which rules files the work was held to

    python design_session.py write --mode ship --pages src/app --canon DESIGN.md
    python design_session.py validate [--page src/app/page.tsx]
    python design_session.py show

`write` hashes each rules file into `.design/session.json` (`--canon` takes the rules files; the
name is historical); exit 0, or 2 when it refuses (no files given, an unreadable file, a linked
destination). `validate` prints `VALID` or `INVALID: <reason>`; exit 0 or 1. It goes INVALID when
any rules file changes, or when `--page` is not one of the recorded pages or inside a recorded
folder. The project root is the current directory unless `DESIGN_PROJECT_DIR` is set.

## Example pre-commit check

    #!/bin/sh
    # .git/hooks/pre-commit: block the commit unless the latest review still holds.
    EVIDENCE="_workspace/design_evidence/home"
    SCRIPTS="path/to/skills/design/scripts"
    if git diff --cached --name-only | grep -q '^src/app/'; then
      python "$SCRIPTS/design_attestation.py" check "$EVIDENCE" --source src/app/page.tsx || {
        echo "Design review missing or stale. Re-capture and re-review."; exit 1; }
    fi
    exit 0
