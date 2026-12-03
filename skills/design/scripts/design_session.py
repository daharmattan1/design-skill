#!/usr/bin/env python3
"""Design-session manifest: proof that project design canon was loaded before design work.

Written during strict review (references/ship.md) to record which project rules files the work was
held to. "Canon" here just means those files.
Anything that wants to check "did this design work actually resolve and load canon?" can read it:
a reviewer, or a write/commit hook of your own.

Manifest at `<project>/.design/session.json`:
  {mode, target_pages:[...], canon_loaded:[{path, sha256, outside_project?}], started_at, session_id}

A session is VALID iff the manifest is a JSON object, lists at least one canon file, and EVERY
canon file still exists and hashes to its recorded non-empty sha256 (so a manifest goes stale the
moment canon changes underneath it: re-load). If a target page is given, one of the recorded
target_pages must equal it or be a directory ancestor of it (after normalizing slashes, a leading
"./" and a trailing "/"; case-insensitive on Windows only). An empty recorded page matches nothing.

Canon may live outside the project (for example a sibling folder); such entries are recorded with
"outside_project": true so a reviewer can see it.

The project directory is DESIGN_PROJECT_DIR if set, otherwise the current directory.

Honest scope: this is a convention with hashes, not a signature. It proves which canon bytes were
named at write time; it cannot prove they were read.

CLI:
  python design_session.py write --mode design --pages src/app/page.tsx --canon <p1> <p2> ...
      exit 0 written; exit 2 refused (no canon, unreadable canon, symlinked destination)
  python design_session.py validate [--page src/app/page.tsx]
      prints VALID or INVALID: <reason>; exit 0 valid, 1 invalid or missing
  python design_session.py show
"""
import argparse
import hashlib
import json
import os
import sys
import tempfile
import uuid
from datetime import datetime, timezone


def _get_project_dir():
    return os.environ.get("DESIGN_PROJECT_DIR") or os.getcwd()


def _project_dir(project_dir=None):
    return (project_dir or _get_project_dir() or os.getcwd()).replace("\\", "/")


def _session_dir(project_dir=None):
    return os.path.join(_project_dir(project_dir), ".design")


def _is_link(p):
    """True for a symlink, or a Windows directory junction where Python can tell (3.12+)."""
    if os.path.islink(p):
        return True
    isjunction = getattr(os.path, "isjunction", None)
    return bool(isjunction and isjunction(p))


def session_path(project_dir=None):
    return os.path.join(_session_dir(project_dir), "session.json")


def sha256_file(path):
    """Return the hex sha256 of a file's bytes, or None if it can't be read."""
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()
    except (OSError, TypeError, ValueError):
        return None


def _resolve(project_dir, p):
    """Resolve a canon path (accept absolute or repo-relative)."""
    if os.path.isabs(p):
        return p.replace("\\", "/")
    return os.path.join(_project_dir(project_dir), p).replace("\\", "/")


def _is_under(path, root):
    """True iff real path `path` is `root` or inside it."""
    try:
        a = os.path.normcase(os.path.realpath(path))
        b = os.path.normcase(os.path.realpath(root))
        return os.path.commonpath([a, b]) == b
    except ValueError:  # different drives on Windows
        return False


def normalize_page(p):
    """Normalize a page path for matching: forward slashes, no leading './', no trailing '/',
    collapsed '//', lower-cased on Windows only. Returns '' for empty or non-string input."""
    if not isinstance(p, str):
        return ""
    s = p.strip().replace("\\", "/")
    while "//" in s:
        s = s.replace("//", "/")
    while s.startswith("./"):
        s = s[2:]
    s = s.rstrip("/")
    if s == ".":
        s = ""
    if os.name == "nt":
        s = s.lower()
    return s


def page_matches(recorded, target):
    """True iff `recorded` equals `target` or is a directory ancestor of it on a path boundary."""
    r = normalize_page(recorded)
    t = normalize_page(target)
    if not r or not t:
        return False
    return t == r or t.startswith(r + "/")


def _atomic_write_json(path, obj):
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(prefix=".session-", suffix=".tmp", dir=d)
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


def write_session(mode, target_pages, canon_paths, session_id=None, project_dir=None, now_iso=None):
    """Write the session manifest, hashing each canon file at write time. Returns the manifest dict.

    Raises ValueError (and writes nothing) if no canon is given, any canon file cannot be read, or
    the destination file or its directory is a symlink.
    """
    pd = _project_dir(project_dir)
    canon_paths = [p for p in (canon_paths or [])]
    if not canon_paths:
        raise ValueError("no --canon files given; a session must record at least one canon file")
    canon_loaded = []
    for p in canon_paths:
        if not isinstance(p, str) or not p.strip():
            raise ValueError("empty canon path given")
        full = _resolve(pd, p)
        h = sha256_file(full)
        if not h:
            raise ValueError("cannot read canon file: %s" % p)
        entry = {"path": p, "sha256": h}
        if not _is_under(full, pd):
            entry["outside_project"] = True
        canon_loaded.append(entry)
    pages = []
    for p in target_pages or []:
        n = normalize_page(p)
        if n:
            pages.append(n)
    manifest = {
        "mode": mode,
        "target_pages": pages,
        "canon_loaded": canon_loaded,
        "started_at": now_iso or datetime.now(timezone.utc).isoformat(),
        "session_id": session_id or uuid.uuid4().hex,
    }
    sd = _session_dir(pd)
    sp = session_path(pd)
    if _is_link(sd):
        raise ValueError("refusing to write: %s is a symlink" % sd.replace("\\", "/"))
    if _is_link(sp):
        raise ValueError("refusing to write: %s is a symlink" % sp.replace("\\", "/"))
    os.makedirs(sd, exist_ok=True)
    _atomic_write_json(sp, manifest)
    return manifest


def read_session(project_dir=None):
    """Return the parsed manifest (any JSON type), or None if absent/unreadable/not JSON."""
    try:
        with open(session_path(project_dir), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def validate_session(project_dir=None, target_page=None):
    """Return (ok, reason). Never raises on malformed manifests."""
    m = read_session(project_dir)
    if m is None:
        return False, "no readable session manifest at .design/session.json"
    if not isinstance(m, dict):
        return False, "manifest is not a JSON object"
    canon = m.get("canon_loaded")
    if not isinstance(canon, list) or not canon:
        return False, "manifest lists no canon files"
    pd = _project_dir(project_dir)
    for i, entry in enumerate(canon):
        if not isinstance(entry, dict):
            return False, "canon entry #%d is not an object" % (i + 1)
        path = entry.get("path")
        rec = entry.get("sha256")
        if not isinstance(path, str) or not path.strip():
            return False, "canon entry #%d has no path" % (i + 1)
        if not isinstance(rec, str) or not rec.strip():
            return False, "canon entry #%d (%s) has no sha256" % (i + 1, path)
        cur = sha256_file(_resolve(pd, path))
        if cur is None:
            return False, "canon file missing or unreadable: %s" % path
        if cur != rec:
            return False, "canon file changed since the session was written (stale): %s" % path
    if target_page is not None:
        pages = m.get("target_pages")
        if not isinstance(pages, list):
            return False, "manifest target_pages is not a list"
        if not any(page_matches(p, target_page) for p in pages):
            return False, "target page %s is not covered by the session's target_pages" % target_page
    return True, "valid"


def is_valid_session(project_dir=None, target_page=None):
    """Bool wrapper over validate_session (kept for older imports)."""
    return validate_session(project_dir, target_page)[0]


def _main(argv=None):
    ap = argparse.ArgumentParser(description="Design-session manifest tool")
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write", help="record which canon files were loaded")
    w.add_argument("--mode", required=True)
    w.add_argument("--pages", nargs="*", default=[])
    w.add_argument("--canon", nargs="*", default=[])
    v = sub.add_parser("validate", help="exit 0 if the session is valid, 1 otherwise")
    v.add_argument("--page", default=None, help="target page that the session must cover")
    sub.add_parser("show", help="print the current manifest")
    args = ap.parse_args(argv)

    if args.cmd == "write":
        try:
            m = write_session(args.mode, args.pages, args.canon)
        except (ValueError, OSError) as e:
            sys.stderr.write("REFUSED: %s\n" % e)
            return 2
        print(json.dumps(m, indent=2))
        return 0
    if args.cmd == "validate":
        ok, reason = validate_session(target_page=args.page)
        print("VALID" if ok else "INVALID: %s" % reason)
        return 0 if ok else 1
    if args.cmd == "show":
        m = read_session()
        print(json.dumps(m if m is not None else {}, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(_main())
