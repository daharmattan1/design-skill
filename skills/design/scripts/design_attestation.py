#!/usr/bin/env python3
"""Design-review attestation: bind an independent reviewer's verdict to what was reviewed.

A check that "the screenshot files exist" passes a blank white page. This module binds a reviewer's
PASS/REVISE/FAIL to the EXACT rendered-evidence bundle that was reviewed (the screenshots plus
evidence.json) and, optionally, to the exact source files, so a ship step can require proof that a
distinct principal looked at the actual pixels and signed off.

  capture.mjs (or your own):  produces the evidence bundle (pixels + mechanical JSON).
  design_attestation.py:      the reviewer's verdict, hash-bound to that bundle and source.
  a commit hook (yours):      may refuse to ship without a valid, fresh attestation.

Evidence contract: a bundle is reviewable only if the folder exists, holds an `evidence.json` that
parses to a JSON object, and holds at least one `.png` at its top level.

Honest scope: there is NO cryptographic principal check. The "distinct principal" is the
design-reviewer subagent running in a FRESH context that consumed only the artifact, the screenshots
and the mechanical JSON, never the generator's reasoning. This module is a convention plus
hash-binding. It makes bypass loud; it does not make it impossible.

Source paths are labelled relative to the project directory (DESIGN_PROJECT_DIR if set, otherwise
the current directory), so `check` must run from the same project root as `write`.

CLI:
  python design_attestation.py fingerprint <evidence_dir> [--source src/a.tsx ...]
      prints the bundle hash; exit 0, or exit 2 if the bundle fails the evidence contract
  python design_attestation.py write <evidence_dir> --reviewer NAME --verdict PASS|REVISE|FAIL
      [--expect-bundle SHA] [--findings findings.json] [--source a.tsx b.css]
      [--principal ...] [--notes ...]
      exit 0 written; exit 2 refused (bad bundle, bundle changed since --expect-bundle,
      bad findings, missing or unreadable source file, symlinked sidecar)
  python design_attestation.py check <evidence_dir> [--reviewer NAME] [--source a.tsx b.css]
      exit 0 = VALID: verdict PASS, bundle unchanged since review, every recorded source file
      unchanged, and each --source file among the recorded ones. exit 1 = INVALID: <reason>.

The orchestrator runs `fingerprint` before dispatching the reviewer and passes that value back via
`write --expect-bundle`, so a PASS cannot be attached to bytes the reviewer never saw.
"""
import hashlib
import json
import os
import sys
import tempfile
import time

SIDECAR_NAME = "attestation.design-review.json"

# PASS ships. REVISE/FAIL do not (REVISE = fixable, FAIL = wrong shape). Only PASS satisfies the gate.
VALID_VERDICTS = {"PASS", "REVISE", "FAIL"}


def sha256_bytes(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()
    except (OSError, TypeError, ValueError):
        return None


def check_evidence(evidence_dir):
    """(ok, reason): does the folder meet the evidence contract?"""
    if not isinstance(evidence_dir, str) or not os.path.isdir(evidence_dir):
        return False, "evidence folder not found: %s" % evidence_dir
    ej = os.path.join(evidence_dir, "evidence.json")
    if not os.path.isfile(ej):
        return False, "evidence folder has no evidence.json"
    try:
        with open(ej, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return False, "evidence.json is unreadable or not valid JSON"
    if not isinstance(data, dict):
        return False, "evidence.json is not a JSON object"
    try:
        names = os.listdir(evidence_dir)
    except OSError:
        return False, "cannot list evidence folder"
    if not any(n.lower().endswith(".png") and os.path.isfile(os.path.join(evidence_dir, n))
               for n in names):
        return False, "evidence folder has no .png screenshot"
    return True, "ok"


def bundle_fingerprint(evidence_dir):
    """Deterministic hash over every file in the evidence bundle EXCEPT the attestation sidecar.

    Binds an attestation to the exact bytes of the reviewed evidence (screenshots + evidence.json).
    Edit a screenshot or re-render, and the fingerprint changes, so the attestation goes stale.
    Returns None if the dir is missing or empty, or if any file in it cannot be read.
    """
    if not isinstance(evidence_dir, str) or not os.path.isdir(evidence_dir):
        return None
    parts = []
    for root, _dirs, files in os.walk(evidence_dir):
        for f in sorted(files):
            if f == SIDECAR_NAME and os.path.normpath(root) == os.path.normpath(evidence_dir):
                continue
            full = os.path.join(root, f)
            rel = os.path.relpath(full, evidence_dir).replace("\\", "/")
            h = sha256_file(full)
            if not h:
                return None
            parts.append("%s:%s" % (rel, h))
    if not parts:
        return None
    return sha256_bytes("\n".join(sorted(parts)))


def _source_label(f, repo):
    full = os.path.join(repo, f) if (repo and not os.path.isabs(f)) else f
    label = f.replace("\\", "/")
    if repo:
        try:
            label = os.path.relpath(full, repo).replace("\\", "/")
        except ValueError:  # different drive on Windows
            label = full.replace("\\", "/")
    return full, label


def _source_hashes(files, repo=None):
    """Return ({label: sha256}, [unreadable inputs])."""
    hashes, missing = {}, []
    for f in sorted(set(files or [])):
        if not isinstance(f, str) or not f.strip():
            missing.append(repr(f))
            continue
        full, label = _source_label(f, repo)
        h = sha256_file(full) if os.path.isfile(full) else None
        if not h:
            missing.append(f)
            continue
        hashes[label] = h
    return hashes, missing


def source_fingerprint(files, repo=None, strict=False):
    """Deterministic hash over the CURRENT bytes of the given source files (sorted label:sha256).

    Lets a ship check bind an attestation to the exact source it reviewed: if any reviewed source
    file changes after the review, the recomputed fingerprint diverges. Returns None if no listed
    file exists, or (strict=True) if ANY listed file is missing or unreadable.
    """
    hashes, missing = _source_hashes(files, repo)
    if not hashes or (strict and missing):
        return None
    return sha256_bytes("\n".join(sorted("%s:%s" % kv for kv in hashes.items())))


def _is_link(p):
    """True for a symlink, or a Windows directory junction where Python can tell (3.12+)."""
    if os.path.islink(p):
        return True
    isjunction = getattr(os.path, "isjunction", None)
    return bool(isjunction and isjunction(p))


def sidecar_path(evidence_dir):
    return os.path.join(evidence_dir, SIDECAR_NAME)


def read_attestation(evidence_dir):
    """Return the parsed sidecar (any JSON type), or None if absent/unreadable/not JSON."""
    try:
        with open(sidecar_path(evidence_dir), "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError, TypeError):
        return None


def validate_findings(findings):
    """(ok, reason): findings must be a list of objects with non-empty summary and reference."""
    if not isinstance(findings, list):
        return False, "findings must be a JSON list"
    for i, f in enumerate(findings):
        if not isinstance(f, dict):
            return False, "finding #%d is not an object" % (i + 1)
        for key in ("summary", "reference"):
            v = f.get(key)
            if not isinstance(v, str) or not v.strip():
                return False, "finding #%d has no %s (each finding needs one)" % (i + 1, key)
    return True, "ok"


def has_valid_design_review(evidence_dir, required_reviewer=None, repo=None, source_files=None):
    """(bool, reason): a design attestation exists, fingerprint-matches the CURRENT bundle,
    verdict == PASS, a reviewer is named, every finding cites a concrete reference, every recorded
    source file is unchanged, and each of `source_files` (if given) is among the recorded ones.
    Never raises on malformed attestation JSON.
    """
    ok, reason = check_evidence(evidence_dir)
    if not ok:
        return False, reason
    att = read_attestation(evidence_dir)
    if att is None:
        return False, "no design-review attestation found (run the design-reviewer on this bundle)"
    if not isinstance(att, dict):
        return False, "attestation is not a JSON object"

    reviewer = att.get("reviewer")
    verdict = att.get("verdict")
    recorded_fp = att.get("bundle_sha256")
    findings = att.get("findings", [])
    if findings is None:
        findings = []

    if not isinstance(reviewer, str) or not reviewer.strip():
        return False, "attestation missing 'reviewer' field"
    if required_reviewer and reviewer != required_reviewer:
        return False, "attestation reviewer '%s' != required '%s'" % (reviewer, required_reviewer)
    if not isinstance(verdict, str) or verdict not in VALID_VERDICTS:
        return False, "attestation has no valid verdict (got: %r)" % (verdict,)
    if verdict != "PASS":
        return False, "attestation verdict is %s, not PASS, so not shippable" % verdict
    if not isinstance(recorded_fp, str) or not recorded_fp:
        return False, "attestation missing 'bundle_sha256'"

    cur_fp = bundle_fingerprint(evidence_dir)
    if not cur_fp:
        return False, "could not fingerprint the current evidence bundle (missing, empty or unreadable)"
    if recorded_fp != cur_fp:
        return False, ("attestation is STALE: bundle_sha256 does not match the current evidence "
                       "(screenshots/evidence were changed after review; re-review required)")

    if not isinstance(findings, list):
        return False, "attestation 'findings' is not a list"
    for i, f in enumerate(findings):
        if not isinstance(f, dict):
            return False, "finding #%d is not an object" % (i + 1)
        ref = f.get("reference")
        if not isinstance(ref, str) or not ref.strip():
            return False, "finding #%d cites no concrete reference (each finding needs one)" % (i + 1)

    ok, reason = source_matches(evidence_dir, source_files, repo, att=att)
    if not ok:
        return False, reason
    return True, "valid"


def source_matches(evidence_dir, source_files=None, repo=None, att=None):
    """(bool, reason): recorded source files still hash to the recorded fingerprint, and each of
    `source_files` (if given) is among the recorded ones. An attestation with no source fingerprint
    passes unless `source_files` is given."""
    if att is None:
        att = read_attestation(evidence_dir)
    if not isinstance(att, dict):
        return False, "no readable attestation"
    recorded = att.get("source_sha256", "")
    recorded_files = att.get("source_files", [])
    if recorded is None:
        recorded = ""
    if recorded_files is None:
        recorded_files = []
    if not isinstance(recorded, str):
        return False, "attestation 'source_sha256' is not a string"
    if not isinstance(recorded_files, list) or not all(isinstance(x, str) for x in recorded_files):
        return False, "attestation 'source_files' is not a list of paths"

    if recorded:
        if not recorded_files:
            return False, "attestation has a source fingerprint but lists no source files"
        hashes, missing = _source_hashes(recorded_files, repo)
        if missing:
            return False, "reviewed source file missing or unreadable: %s" % ", ".join(missing)
        if source_fingerprint(recorded_files, repo, strict=True) != recorded:
            return False, "source is STALE: files changed after review (re-render and re-review)"

    if source_files:
        if not recorded:
            return False, "attestation records no source fingerprint (re-attest with --source)"
        recorded_labels = set(_source_label(x, repo)[1] for x in recorded_files)
        for f in source_files:
            if _source_label(f, repo)[1] not in recorded_labels:
                return False, "source file %s was not covered by the review" % f
    return True, "valid"


def _atomic_write_json(path, obj):
    d = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(prefix=".attestation-", suffix=".tmp", dir=d)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def write_design_attestation(evidence_dir, reviewer, verdict, principal="",
                             findings=None, notes="", reviewed_at=None,
                             source_files=None, source_sha256=None,
                             expect_bundle=None, repo=None):
    """Write the design-review attestation sidecar, hash-bound to the current evidence bundle.

    Written by the reviewer principal (or the orchestrator serializing the reviewer's returned
    verdict; see the honest-scope note in the module docstring). `findings` is a list of
    {summary, reference, severity} objects; each MUST carry a non-empty summary and reference.
    `source_files` records WHICH source the review covered; every listed file must be readable.
    `expect_bundle`, if given, must equal the current bundle hash.
    Raises ValueError (and writes nothing) on any refusal.
    """
    if verdict not in VALID_VERDICTS:
        raise ValueError("verdict must be one of %s, got %r" % (sorted(VALID_VERDICTS), verdict))
    if not isinstance(reviewer, str) or not reviewer.strip():
        raise ValueError("reviewer must be named")
    ok, reason = check_evidence(evidence_dir)
    if not ok:
        raise ValueError("cannot attest: " + reason)
    fp = bundle_fingerprint(evidence_dir)
    if not fp:
        raise ValueError("cannot attest: evidence bundle could not be fingerprinted")
    if expect_bundle is not None and expect_bundle != fp:
        raise ValueError("bundle changed since it was fingerprinted for review "
                         "(expected %s, now %s); re-review required" % (expect_bundle, fp))
    findings = [] if findings is None else findings
    ok, reason = validate_findings(findings)
    if not ok:
        raise ValueError(reason)
    labels = []
    if source_files:
        hashes, missing = _source_hashes(source_files, repo)
        if missing:
            raise ValueError("source file missing or unreadable: %s" % ", ".join(missing))
        labels = sorted(hashes)
        computed = source_fingerprint(source_files, repo, strict=True)
        if source_sha256 and source_sha256 != computed:
            raise ValueError("source files changed since they were fingerprinted for review; "
                             "re-review required")
        source_sha256 = computed
    elif source_sha256:
        raise ValueError("source_sha256 given without source_files")
    sp = sidecar_path(evidence_dir)
    if _is_link(evidence_dir.rstrip("/\\")):
        raise ValueError("refusing to write: the evidence folder is a link")
    if _is_link(sp):
        raise ValueError("refusing to write: sidecar path is a symlink")
    record = {
        "evidence_dir": evidence_dir.replace("\\", "/"),
        "bundle_sha256": fp,
        "reviewer": reviewer,
        "verdict": verdict,
        "reviewed_at": reviewed_at or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "principal": principal or reviewer,
        "findings": findings,
        "source_files": labels,
        "source_sha256": source_sha256 or "",
        "notes": notes or "",
    }
    _atomic_write_json(sp, record)
    return record


def _main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description="Design-review attestation")
    sub = ap.add_subparsers(dest="cmd", required=True)
    fpp = sub.add_parser("fingerprint", help="print the bundle hash (exit 2 if not a valid bundle)")
    fpp.add_argument("evidence_dir")
    fpp.add_argument("--source", nargs="*", default=[],
                     help="source files under review; prints their fingerprint on a second line")
    c = sub.add_parser("check", help="exit 0 if a fresh PASS attestation covers this bundle")
    c.add_argument("evidence_dir")
    c.add_argument("--reviewer", default=None, help="require this reviewer name")
    c.add_argument("--source", nargs="*", default=[],
                   help="files that must be among the reviewed (and unchanged) source files")
    w = sub.add_parser("write", help="record a reviewer's verdict bound to this bundle")
    w.add_argument("evidence_dir")
    w.add_argument("--reviewer", required=True)
    w.add_argument("--verdict", required=True, choices=sorted(VALID_VERDICTS))
    w.add_argument("--expect-bundle", default=None,
                   help="bundle hash from 'fingerprint' taken before review; refuse if it differs")
    w.add_argument("--expect-source", default=None,
                   help="source fingerprint from 'fingerprint --source' taken before review; refuse if it differs")
    w.add_argument("--principal", default="")
    w.add_argument("--notes", default="")
    w.add_argument("--findings", default="", help="JSON file: list of {summary, reference, severity}")
    w.add_argument("--source", nargs="*", default=[], help="source files the review covered")
    args = ap.parse_args(argv)
    repo = os.environ.get("DESIGN_PROJECT_DIR") or os.getcwd()

    if args.cmd == "fingerprint":
        ok, reason = check_evidence(args.evidence_dir)
        fp = bundle_fingerprint(args.evidence_dir) if ok else None
        if not fp:
            sys.stderr.write("REFUSED: %s\n" % (reason if not ok else "bundle could not be fingerprinted"))
            return 2
        src = None
        if args.source:
            hashes, miss = _source_hashes(args.source, repo)
            if miss:
                sys.stderr.write("REFUSED: source file missing or unreadable: %s\n" % ", ".join(miss))
                return 2
            src = source_fingerprint(args.source, repo, strict=True)
        print(fp)
        if src:
            print(src)
        return 0

    if args.cmd == "check":
        ok, reason = has_valid_design_review(args.evidence_dir, required_reviewer=args.reviewer,
                                             repo=repo, source_files=args.source or None)
        print(("VALID" if ok else "INVALID") + ": " + reason)
        return 0 if ok else 1

    findings = []
    if args.findings:
        try:
            with open(args.findings, encoding="utf-8-sig") as fh:
                findings = json.load(fh)
        except (OSError, ValueError) as e:
            sys.stderr.write("REFUSED: cannot read findings file %s (%s)\n" % (args.findings, e))
            return 2
    if args.expect_source and not args.source:
        sys.stderr.write("REFUSED: --expect-source needs --source\n")
        return 2
    try:
        rec = write_design_attestation(
            args.evidence_dir, args.reviewer, args.verdict, principal=args.principal,
            notes=args.notes, findings=findings, source_files=args.source or None,
            expect_bundle=args.expect_bundle, source_sha256=args.expect_source, repo=repo)
    except (ValueError, OSError) as e:
        sys.stderr.write("REFUSED: %s\n" % e)
        return 2
    print(json.dumps(rec, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(_main())
