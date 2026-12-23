"""Tests for the optional design-skill scripts (standard library only).

Run from the repo root:  python -m unittest discover -s tests -v
"""
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(os.path.dirname(HERE), "skills", "design", "scripts")
SESSION_PY = os.path.join(SCRIPTS, "design_session.py")
ATTEST_PY = os.path.join(SCRIPTS, "design_attestation.py")

sys.dont_write_bytecode = True


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ds = _load("design_session", SESSION_PY)
da = _load("design_attestation", ATTEST_PY)


def _write(path, data, mode="w"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode) as f:
        f.write(data)


def _run(script, args, cwd):
    env = dict(os.environ)
    env["DESIGN_PROJECT_DIR"] = cwd
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run([sys.executable, script] + list(args), cwd=cwd, env=env,
                          capture_output=True, text=True)


def _make_bundle(root, name="ev"):
    d = os.path.join(root, name)
    _write(os.path.join(d, "evidence.json"), json.dumps({"target": "x"}))
    _write(os.path.join(d, "375.png"), b"\x89PNG fake 375", "wb")
    _write(os.path.join(d, "1440.png"), b"\x89PNG fake 1440", "wb")
    return d


class SessionTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.pd = self._tmp.name
        self.canon = os.path.join(self.pd, "DESIGN.md")
        _write(self.canon, "# canon\n")

    def tearDown(self):
        self._tmp.cleanup()

    def test_write_refuses_without_canon(self):
        with self.assertRaises(ValueError):
            ds.write_session("design", ["src/app/page.tsx"], [], project_dir=self.pd)
        self.assertFalse(os.path.exists(ds.session_path(self.pd)))

    def test_write_refuses_missing_canon(self):
        with self.assertRaises(ValueError):
            ds.write_session("design", [], ["DESIGN.md", "nope.md"], project_dir=self.pd)
        self.assertFalse(os.path.exists(ds.session_path(self.pd)))

    def test_valid_then_stale(self):
        ds.write_session("design", ["src/app"], ["DESIGN.md"], project_dir=self.pd)
        self.assertTrue(ds.is_valid_session(self.pd))
        _write(self.canon, "# canon edited\n")
        ok, reason = ds.validate_session(self.pd)
        self.assertFalse(ok)
        self.assertIn("stale", reason)

    def test_canon_deleted_is_invalid(self):
        ds.write_session("design", [], ["DESIGN.md"], project_dir=self.pd)
        os.remove(self.canon)
        self.assertFalse(ds.is_valid_session(self.pd))

    def test_outside_project_flag(self):
        with tempfile.TemporaryDirectory() as other:
            outside = os.path.join(other, "canon.md")
            _write(outside, "x")
            m = ds.write_session("design", [], ["DESIGN.md", outside], project_dir=self.pd)
            self.assertNotIn("outside_project", m["canon_loaded"][0])
            self.assertTrue(m["canon_loaded"][1]["outside_project"])
            self.assertTrue(ds.is_valid_session(self.pd))

    def test_null_sha_is_invalid(self):
        sp = ds.session_path(self.pd)
        _write(sp, json.dumps({"canon_loaded": [{"path": "missing.md", "sha256": None}]}))
        self.assertFalse(ds.is_valid_session(self.pd))

    def test_page_matching(self):
        m = ds.page_matches
        self.assertTrue(m("src/app/page.tsx", "src/app/page.tsx"))
        self.assertTrue(m("src/app", "src/app/page.tsx"))
        self.assertTrue(m("./src/app/", "src/app/page.tsx"))
        self.assertTrue(m("src\\app", "src/app/page.tsx"))
        self.assertTrue(m("src/app/page.tsx", "src\\app\\page.tsx"))
        self.assertFalse(m("src/app/page.tsx.bak", "src/app/page.tsx"))
        self.assertFalse(m("src/app/page.tsx", "src/app/page.tsx.bak"))
        self.assertFalse(m("src/app/pa", "src/app/page.tsx"))
        self.assertFalse(m("", "src/app/page.tsx"))
        self.assertFalse(m("./", "src/app/page.tsx"))
        self.assertFalse(m(None, "src/app/page.tsx"))
        self.assertFalse(m("src/app/page.tsx", "src/app"))

    def test_target_page_through_manifest(self):
        ds.write_session("design", ["./src/app/", ""], ["DESIGN.md"], project_dir=self.pd)
        self.assertEqual(ds.read_session(self.pd)["target_pages"], ["src/app"])
        self.assertTrue(ds.is_valid_session(self.pd, "src/app/page.tsx"))
        self.assertFalse(ds.is_valid_session(self.pd, "src/other/page.tsx"))

    def test_malformed_manifests_do_not_raise(self):
        sp = ds.session_path(self.pd)
        shapes = [
            "[]", "null", "42", '"text"', "{}", "not json",
            json.dumps({"canon_loaded": "DESIGN.md"}),
            json.dumps({"canon_loaded": ["DESIGN.md"]}),
            json.dumps({"canon_loaded": [{"path": 5, "sha256": "x"}]}),
            json.dumps({"canon_loaded": [{"path": "DESIGN.md", "sha256": 5}]}),
            json.dumps({"canon_loaded": [{"path": "DESIGN.md", "sha256": ""}]}),
        ]
        for s in shapes:
            _write(sp, s)
            ok, reason = ds.validate_session(self.pd, "src/app/page.tsx")
            self.assertFalse(ok, s)
            self.assertTrue(reason)
        good = ds.sha256_file(self.canon)
        _write(sp, json.dumps({"canon_loaded": [{"path": "DESIGN.md", "sha256": good}],
                               "target_pages": "src/app"}))
        self.assertFalse(ds.validate_session(self.pd, "src/app/page.tsx")[0])

    def test_symlinked_destination_refused(self):
        sd = os.path.dirname(ds.session_path(self.pd))
        for bad in (sd, ds.session_path(self.pd)):
            with mock.patch.object(ds.os.path, "islink", side_effect=lambda p, b=bad: p == b):
                with self.assertRaises(ValueError):
                    ds.write_session("design", [], ["DESIGN.md"], project_dir=self.pd)
        self.assertFalse(os.path.exists(ds.session_path(self.pd)))

    def test_cli_exit_codes(self):
        r = _run(SESSION_PY, ["write", "--mode", "design"], self.pd)
        self.assertEqual(r.returncode, 2)
        self.assertIn("REFUSED", r.stderr)
        r = _run(SESSION_PY, ["write", "--mode", "design", "--canon", "missing.md"], self.pd)
        self.assertEqual(r.returncode, 2)
        r = _run(SESSION_PY, ["validate"], self.pd)
        self.assertEqual(r.returncode, 1)
        self.assertTrue(r.stdout.startswith("INVALID: "))
        r = _run(SESSION_PY, ["write", "--mode", "design", "--pages", "src/app",
                              "--canon", "DESIGN.md"], self.pd)
        self.assertEqual(r.returncode, 0, r.stderr)
        r = _run(SESSION_PY, ["validate"], self.pd)
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "VALID"))
        r = _run(SESSION_PY, ["validate", "--page", "src/app/page.tsx"], self.pd)
        self.assertEqual(r.returncode, 0)
        r = _run(SESSION_PY, ["validate", "--page", "src/apple/page.tsx"], self.pd)
        self.assertEqual(r.returncode, 1)


class AttestationTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.pd = self._tmp.name
        self.ev = _make_bundle(self.pd)
        self.src = os.path.join(self.pd, "src", "page.tsx")
        _write(self.src, "export default 1\n")

    def tearDown(self):
        self._tmp.cleanup()

    def _write_ok(self, **kw):
        return da.write_design_attestation(self.ev, "design-reviewer", kw.pop("verdict", "PASS"),
                                           repo=self.pd, **kw)

    def test_write_refused_missing_folder(self):
        with self.assertRaises(ValueError):
            da.write_design_attestation(os.path.join(self.pd, "nope"), "r", "PASS")

    def test_write_refused_empty_folder(self):
        d = os.path.join(self.pd, "empty")
        os.makedirs(d)
        with self.assertRaises(ValueError):
            da.write_design_attestation(d, "r", "PASS")

    def test_write_refused_readme_only(self):
        d = os.path.join(self.pd, "readme")
        _write(os.path.join(d, "README.md"), "hi")
        with self.assertRaises(ValueError):
            da.write_design_attestation(d, "r", "PASS")
        self.assertFalse(os.path.exists(da.sidecar_path(d)))
        self.assertFalse(da.has_valid_design_review(d)[0])

    def test_write_refused_bad_evidence_json(self):
        d = os.path.join(self.pd, "badjson")
        _write(os.path.join(d, "evidence.json"), "[1, 2]")
        _write(os.path.join(d, "375.png"), b"x", "wb")
        with self.assertRaises(ValueError):
            da.write_design_attestation(d, "r", "PASS")

    def test_write_refused_bad_findings(self):
        bad = [
            {"summary": "x", "reference": "y"},
            ["not an object"],
            [{"summary": "x"}],
            [{"reference": "y"}],
            [{"summary": " ", "reference": "y"}],
            [{"summary": "x", "reference": 3}],
        ]
        for f in bad:
            with self.assertRaises(ValueError, msg=repr(f)):
                self._write_ok(findings=f)
        self.assertFalse(os.path.exists(da.sidecar_path(self.ev)))

    def test_write_refused_missing_source(self):
        with self.assertRaises(ValueError):
            self._write_ok(source_files=["src/page.tsx", "src/missing.css"])

    def test_expect_bundle_mismatch(self):
        with self.assertRaises(ValueError):
            self._write_ok(expect_bundle="0" * 64)
        rec = self._write_ok(expect_bundle=da.bundle_fingerprint(self.ev))
        self.assertEqual(rec["bundle_sha256"], da.bundle_fingerprint(self.ev))

    def test_round_trip_valid_then_screenshot_changed(self):
        self._write_ok(findings=[{"summary": "ok", "reference": "DESIGN.md:3"}])
        self.assertEqual(da.has_valid_design_review(self.ev), (True, "valid"))
        self.assertTrue(da.has_valid_design_review(self.ev, required_reviewer="design-reviewer")[0])
        self.assertFalse(da.has_valid_design_review(self.ev, required_reviewer="other")[0])
        _write(os.path.join(self.ev, "375.png"), b"\x89PNG changed", "wb")
        ok, reason = da.has_valid_design_review(self.ev)
        self.assertFalse(ok)
        self.assertIn("STALE", reason)

    def test_source_change_invalidates_plain_check(self):
        self._write_ok(source_files=[self.src])
        self.assertTrue(da.has_valid_design_review(self.ev, repo=self.pd)[0])
        _write(self.src, "export default 2\n")
        ok, reason = da.has_valid_design_review(self.ev, repo=self.pd)
        self.assertFalse(ok)
        self.assertIn("STALE", reason)

    def test_source_deleted_invalidates_plain_check(self):
        self._write_ok(source_files=["src/page.tsx"])
        os.remove(self.src)
        self.assertFalse(da.has_valid_design_review(self.ev, repo=self.pd)[0])

    def test_check_source_must_be_recorded(self):
        other = os.path.join(self.pd, "src", "other.tsx")
        _write(other, "x")
        self._write_ok(source_files=["src/page.tsx"])
        self.assertTrue(da.has_valid_design_review(self.ev, repo=self.pd,
                                                   source_files=["src/page.tsx"])[0])
        self.assertFalse(da.has_valid_design_review(self.ev, repo=self.pd,
                                                    source_files=["src/other.tsx"])[0])

    def test_revise_is_not_shippable(self):
        self._write_ok(verdict="REVISE")
        ok, reason = da.has_valid_design_review(self.ev)
        self.assertFalse(ok)
        self.assertIn("REVISE", reason)

    def test_malformed_attestation_does_not_raise(self):
        fp = da.bundle_fingerprint(self.ev)
        base = {"reviewer": "r", "verdict": "PASS", "bundle_sha256": fp}
        shapes = [
            "[]", "null", "7", "not json",
            json.dumps(dict(base, reviewer=5)),
            json.dumps(dict(base, verdict=["PASS"])),
            json.dumps(dict(base, bundle_sha256=None)),
            json.dumps(dict(base, findings="oops")),
            json.dumps(dict(base, findings=["oops"])),
            json.dumps(dict(base, findings=[{"summary": "x"}])),
            json.dumps(dict(base, source_sha256=5)),
            json.dumps(dict(base, source_sha256="abc", source_files="src/page.tsx")),
            json.dumps(dict(base, source_sha256="abc", source_files=[])),
        ]
        for s in shapes:
            _write(da.sidecar_path(self.ev), s)
            ok, reason = da.has_valid_design_review(self.ev, repo=self.pd)
            self.assertFalse(ok, s)
            self.assertTrue(reason)
        _write(da.sidecar_path(self.ev), json.dumps(base))
        self.assertTrue(da.has_valid_design_review(self.ev)[0])

    def test_symlinked_sidecar_refused(self):
        # Symlink creation needs extra rights on Windows, so simulate the link check.
        sc = da.sidecar_path(self.ev)
        with mock.patch.object(da.os.path, "islink", side_effect=lambda p: p == sc):
            with self.assertRaises(ValueError):
                self._write_ok()
        self.assertFalse(os.path.exists(sc))

    def test_cli_exit_codes(self):
        empty = os.path.join(self.pd, "empty")
        os.makedirs(empty)
        r = _run(ATTEST_PY, ["fingerprint", empty], self.pd)
        self.assertEqual(r.returncode, 2)
        r = _run(ATTEST_PY, ["fingerprint", self.ev], self.pd)
        self.assertEqual(r.returncode, 0)
        fp = r.stdout.strip()
        self.assertEqual(fp, da.bundle_fingerprint(self.ev))

        r = _run(ATTEST_PY, ["check", self.ev], self.pd)
        self.assertEqual(r.returncode, 1)
        self.assertTrue(r.stdout.startswith("INVALID: "))

        r = _run(ATTEST_PY, ["write", empty, "--reviewer", "r", "--verdict", "PASS"], self.pd)
        self.assertEqual(r.returncode, 2)
        r = _run(ATTEST_PY, ["write", self.ev, "--reviewer", "r", "--verdict", "PASS",
                             "--expect-bundle", "0" * 64], self.pd)
        self.assertEqual(r.returncode, 2)
        r = _run(ATTEST_PY, ["write", self.ev, "--reviewer", "r", "--verdict", "PASS",
                             "--source", "src/missing.tsx"], self.pd)
        self.assertEqual(r.returncode, 2)
        bad = os.path.join(self.pd, "bad_findings.json")
        _write(bad, json.dumps([{"summary": "x"}]))
        r = _run(ATTEST_PY, ["write", self.ev, "--reviewer", "r", "--verdict", "PASS",
                             "--findings", bad], self.pd)
        self.assertEqual(r.returncode, 2)
        self.assertIn("REFUSED", r.stderr)

        r = _run(ATTEST_PY, ["write", self.ev, "--reviewer", "design-reviewer", "--verdict", "PASS",
                             "--expect-bundle", fp, "--source", "src/page.tsx"], self.pd)
        self.assertEqual(r.returncode, 0, r.stderr)
        r = _run(ATTEST_PY, ["check", self.ev], self.pd)
        self.assertEqual(r.returncode, 0, r.stdout)
        r = _run(ATTEST_PY, ["check", self.ev, "--reviewer", "someone-else"], self.pd)
        self.assertEqual(r.returncode, 1)
        r = _run(ATTEST_PY, ["check", self.ev, "--source", "src/page.tsx"], self.pd)
        self.assertEqual(r.returncode, 0)
        _write(self.src, "changed\n")
        r = _run(ATTEST_PY, ["check", self.ev], self.pd)
        self.assertEqual(r.returncode, 1)

        _write(da.sidecar_path(self.ev), "[1, 2, 3]")
        r = _run(ATTEST_PY, ["check", self.ev], self.pd)
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("Traceback", r.stderr)



class TestLicenceCopies(unittest.TestCase):
    """The installed skill folder must carry the same licence and notice as the repo root."""

    def test_copies_match(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for name in ("LICENSE", "NOTICE.md"):
            with open(os.path.join(root, name), "rb") as a, open(os.path.join(root, "skills", "design", name), "rb") as b:
                self.assertEqual(a.read(), b.read(), name + " differs between the repo root and skills/design/")


class TestFinalCheckFixes(unittest.TestCase):
    """Regressions found in the pre-publication check."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.pd = self.tmp.name
        self.ev = os.path.join(self.pd, "ev")
        os.makedirs(self.ev)
        with open(os.path.join(self.ev, "evidence.json"), "w", encoding="utf-8") as f:
            f.write("{}")
        with open(os.path.join(self.ev, "375.png"), "wb") as f:
            f.write(b"\x89PNG fake")
        self.src = os.path.join(self.pd, "page.tsx")
        with open(self.src, "w", encoding="utf-8") as f:
            f.write("v1")

    def tearDown(self):
        self.tmp.cleanup()

    def test_session_file_is_named_session_json(self):
        self.assertTrue(ds.session_path(self.pd).replace("\\", "/").endswith(".design/session.json"))

    def test_source_changed_during_review_is_refused(self):
        bundle = da.bundle_fingerprint(self.ev)
        before = da.source_fingerprint([self.src], self.pd, strict=True)
        with open(self.src, "w", encoding="utf-8") as f:
            f.write("v2, edited while the reviewer was reading")
        with self.assertRaises(ValueError):
            da.write_design_attestation(self.ev, "design-reviewer", "PASS", source_files=[self.src],
                                        source_sha256=before, expect_bundle=bundle, repo=self.pd)
        self.assertFalse(os.path.exists(da.sidecar_path(self.ev)))

    def test_fingerprint_cli_prints_source_line(self):
        out = subprocess.run([sys.executable, os.path.join(SCRIPTS, "design_attestation.py"), "fingerprint",
                              self.ev, "--source", self.src], capture_output=True, text=True, cwd=self.pd)
        lines = out.stdout.split()
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(len(lines), 2)
        self.assertEqual(lines[0], da.bundle_fingerprint(self.ev))

    def test_findings_file_with_bom_is_read(self):
        fj = os.path.join(self.pd, "findings.json")
        with open(fj, "w", encoding="utf-8-sig") as f:
            f.write('[{"summary": "ok", "reference": "375.png, hero", "severity": "polish"}]')
        out = subprocess.run([sys.executable, os.path.join(SCRIPTS, "design_attestation.py"), "write", self.ev,
                              "--reviewer", "design-reviewer", "--verdict", "PASS", "--findings", fj],
                             capture_output=True, text=True, cwd=self.pd)
        self.assertEqual(out.returncode, 0, out.stderr)

    def test_only_one_skill_file(self):
        # Codex registers every SKILL.md it finds, so a bundled guide with that name turns into a
        # second skill that skips this one.
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        found = [os.path.join(d, f) for d, _, fs in os.walk(os.path.join(root, "skills")) for f in fs
                 if f.lower() == "skill.md"]
        self.assertEqual(found, [os.path.join(root, "skills", "design", "SKILL.md")])

    def test_vendored_files_match_the_manifest(self):
        vendor = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                              "skills", "design", "references", "vendor")
        with open(os.path.join(vendor, "VENDOR_MANIFEST.md"), encoding="utf-8") as f:
            rows = re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", f.read(), re.M)
        self.assertEqual(len(rows), 7)
        for rel, digest in rows:
            with open(os.path.join(vendor, *rel.split("/")), "rb") as f:
                self.assertEqual(hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest(), digest, rel)

    def test_reviewer_copies_match(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        def body(path):
            with open(path, encoding="utf-8") as f:
                text = f.read().replace("\r\n", "\n")
            if text.startswith("---\n"):
                text = text.split("\n---\n", 1)[1]
            return text.strip()

        self.assertEqual(body(os.path.join(root, "agents", "design-reviewer.md")),
                         body(os.path.join(root, "skills", "design", "references", "design-reviewer.md")))

if __name__ == "__main__":
    unittest.main()
