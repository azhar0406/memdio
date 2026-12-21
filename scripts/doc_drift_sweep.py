#!/usr/bin/env python3
"""doc_drift_sweep.py — deterministic stale-claim / doc-drift sweeper.

Purpose
-------
Scan a fixed documentation corpus and surface *claim-like* lines that are the
classic failure mode of drifting docs: pinned hashes/commits, pinned versions,
pinned sizes/counts, and definitive status tokens (complete / done / blocked /
pending / deferred / …). The sweeper does **not** judge whether a claim is
correct — it only flags claim-like assertions for human re-verification.

Corpus (exact)
--------------
    README.md                       (repository root)
    docs/**/*.md                    (recursive)
    root NEEDS_USER.md

Excluded (never scanned)
------------------------
    plans/**, phase5-results/**, tmp*, .pytest-tmp/**
(the corpus builder only ever looks at README.md / docs/** / NEEDS_USER.md, so
the exclusions are a guard rail: e.g. this script's own report lives under
plans/** and is intentionally not swept.)

Exit-code contract  (fail-closed)
---------------------------------
    rc 0  complete scan, NO stale claims found
    rc 2  complete scan, findings listed in --json
    rc 1  scan incomplete / failure (corpus root missing, unreadable file,
          census mismatch, or output path unwritable)

Census self-check
-----------------
Printed by the script: scanned count ==
`find README.md docs -name '*.md' | wc -l` + 1 (NEEDS_USER.md). The independent
shell `find` applies the SAME exclusions as the corpus builder (so excluded files
are neither scanned nor counted), and its own exit status is propagated: if `find`
fails the sweep is treated as incomplete (rc 1) rather than reporting wc's success.
If the shell `find` is unavailable the in-process glob count stands in for the
self-check.

Rules are documented below (id / severity / description / pattern). The rule set
is intentionally conservative in *silence*: when a category is not matched it is
reported as clean, but the presence of any claim-like line yields a finding.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import shutil
import subprocess
import sys
from typing import Dict, List, Optional, Sequence, Tuple, Union

# --------------------------------------------------------------------------- #
# Corpus definition
# --------------------------------------------------------------------------- #

# Path components (relative to the scan root) that are NEVER scanned, regardless
# of glob expansion. `tmp*` uses glob semantics. The corpus builder only ever
# looks at README.md / docs/** / NEEDS_USER.md, so these are a guard rail: they
# also ensure e.g. this script's own report (under plans/**) is never swept.
from fnmatch import fnmatch as _fnmatch

EXCLUDED_NAMES = ("plans", "phase5-results", ".pytest-tmp")
EXCLUDED_GLOBS = ("tmp*",)

# Sentinel returned by `find_corpus_count` when `find` was *selected* on PATH but
# still failed (nonzero exit, timeout, or execution error). It is deliberately
# distinct from `None`, which means `find` was *unavailable* (missing from PATH)
# and the in-process glob is a legitimate fallback. See `find_corpus_count` and
# `main`'s census logic.
FIND_FAILED = object()


def _path_excluded(rel_parts: Sequence[str]) -> bool:
    """True if any RELATIVE path component (below root) matches an exclusion.

    Matching on the path *relative to root* (not the absolute prefix) means a
    checkout whose absolute location happens to contain `tmp` (e.g. a CI temp
    dir `/tmp/...`) is never falsely excluded, while repo-relative excluded
    subdirs (docs/plans, docs/tmp, docs/.pytest-tmp) are dropped.
    """
    for part in rel_parts:
        if part in EXCLUDED_NAMES:
            return True
        for g in EXCLUDED_GLOBS:
            if _fnmatch(part, g):
                return True
    return False


def build_corpus(root: str) -> List[str]:
    """Return the exact corpus: README.md, docs/**/*.md, root NEEDS_USER.md.

    Exclusion parts are applied as a guard rail so no excluded path can ever
    enter the corpus even if a glob is widened later.
    """
    corpus: List[str] = []

    def add(p: str) -> None:
        if not os.path.isfile(p):
            return
        norm = os.path.normpath(p)
        rel_parts = os.path.relpath(norm, root).split(os.sep)
        if _path_excluded(rel_parts):
            return
        corpus.append(norm)

    add(os.path.join(root, "README.md"))
    docs = os.path.join(root, "docs")
    if os.path.isdir(docs):
        for dirpath, _dirs, files in os.walk(docs):
            for name in files:
                if name.endswith(".md"):
                    add(os.path.join(dirpath, name))
    add(os.path.join(root, "NEEDS_USER.md"))

    # Stable, deterministic ordering.
    corpus.sort(key=lambda p: p.replace(os.sep, "/"))
    return corpus


def _find_exclusion_args(root: str) -> List[str]:
    """Shell `find` arguments enumerating corpus .md files.

    Mirrors _path_excluded's relative-path-component exclusion semantics so the
    independent census counts exactly the files the sweeper scans: excluded
    directories are pruned (neither descended, scanned, nor counted). Uses the
    canonical `\( <exclusions> \) -prune -o -name '*.md' -print` idiom, matching
    exclusions by BASENAME so the directory itself is pruned (a -path '*/X/*'
    test matches files *inside* but never the directory, letting find descend).
    `tmp*` uses fnmatch on the basename; exact names match literally. -name uses
    fnmatch semantics (no FNM_PERIOD), so `.pytest-tmp` matches its basename.

    Arguments are passed to find as a list (no shell), so grouping parens are the
    bare chars `(`/`)`. The individual -name exclusions are OR-ed so a single
    -prune applies when ANY basename matches. `root` is accepted for a stable
    signature (exclusions are corpus-relative, not location-dependent).
    """
    base = ["README.md", "docs"]
    if not EXCLUDED_NAMES and not EXCLUDED_GLOBS:
        return base + ["-name", "*.md", "-print"]
    prunes: List[str] = []
    for i, cond in enumerate(list(EXCLUDED_NAMES) + list(EXCLUDED_GLOBS)):
        if i:
            prunes.append("-o")
        prunes += ["-name", cond]
    return base + ["(", *prunes, ")", "-prune", "-o", "-name", "*.md", "-print"]


def find_corpus_count(shell_find_available: bool, root: str) -> Union[int, None, object]:
    """Count corpus .md files via shell `find`, applying the same exclusions as
    the corpus builder.

    Return contract (intentionally distinguishes the three cases):

    - ``int`` on success (line count of the excluded `find` output).
    - ``FIND_FAILED`` when `find` was **selected but did not succeed** -- nonzero
      exit status, a timeout, or an execution error. The tool's own status is
      propagated (no `wc` pipe to mask it) so a broken census can never be
      mistaken for a clean one.
    - ``None`` only when `find` is **genuinely unavailable** (missing from PATH),
      which is the one case where the in-process glob is a legitimate fallback.

    ``main`` treats ``None`` and ``FIND_FAILED`` differently: only ``None`` permits
    the glob fallback; ``FIND_FAILED`` is a fail-closed scan failure.
    """
    if not shell_find_available:
        return None
    try:
        out = subprocess.run(
            ["find", *_find_exclusion_args(root)],
            cwd=root, capture_output=True, text=True, timeout=30,
        )
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return FIND_FAILED
    if out.returncode != 0:
        return FIND_FAILED
    return len([ln for ln in out.stdout.splitlines() if ln.strip()])


# --------------------------------------------------------------------------- #
# Rules (documented, deterministic, fail-closed)
# --------------------------------------------------------------------------- #

# (id, severity, description, compiled regex)
RULES: List[Tuple[str, str, str, "re.Pattern[str]"]] = [
    (
        "DRIFT-HASH-PIN",
        "high",
        "Pinned git SHA: a 40-hex or 6-hex commit hash anchored by a "
        "head/commit/sha1/rev/label (these drift as history moves). The "
        "separator may be `:`/`=` (optionally spaced) or plain whitespace with "
        "an optional `is`, e.g. `HEAD=abc`, `commit abc`, `HEAD is abc`.",
        re.compile(
            r"(?i)\b(?:head|commit(?:s)?|sha1?|rev(?:ion)?|hash(?:es)?)\b"
            r"(?:\s*(?:is\s+)?|[:=])\s*[`'\"]?[0-9a-f]{6,40}"
        ),
    ),
    (
        "DRIFT-HASH-MANIFEST",
        "medium",
        "Pinned content hash: sha256 of a file/blob (content-addressed "
        "values change whenever content is edited).",
        re.compile(r"(?i)sha2?56\s*[:=]\s*[`'\"]?[0-9a-f]{64}"),
    ),
    (
        "DRIFT-VERSION-PIN",
        "medium",
        "Pinned version string (X.Y.Z pins drift with releases).",
        re.compile(r"(?i)\bversion\s*[`'\"]?v?[0-9]+\.[0-9]+(\.[0-9]+)?"),
    ),
    (
        "DRIFT-STATUS",
        "high",
        "Definitive status token: complete/done/resolved/fixed/verified/"
        "approved/blocked/deferred/pending/incomplete/failed (state claims).",
        re.compile(
            r"(?i)\b(complete|completed|done|resolved|fixed|verified|approved|"
            r"blocked|deferred|pending|incomplete|failed|success(?:es)?)\b"
        ),
    ),
    (
        "DRIFT-COUNT",
        "low",
        "Pinned numeric count of files/lines/bytes/hashes/findings/steps.",
        re.compile(r"(?i)\b[0-9]+\s+(files?|lines?|bytes?|hashes?|claims?|"
                   r"findings?|steps?|tasks?|runs?)\b"),
    ),
    (
        "DRIFT-BENCH",
        "medium",
        "Benchmark/latency claim: measured timings (ms/us/ns/bytes) or "
        "an explicit UNVERIFIED flag (provenance typically drifts first).",
        re.compile(
            r"(?i)\b[0-9]+(\.[0-9]+)?\s*(ms|us|ns|s|bytes|KB|MB|GB)\b|UNVERIFIED"
        ),
    ),
]


# --------------------------------------------------------------------------- #
# Scan
# --------------------------------------------------------------------------- #

def scan_file(path: str, rules: Sequence[Tuple[str, str, str, "re.Pattern[str]"]]):
    """Return a list of findings for one file. Raises on unreadable (binary)
    content so the caller can fail the whole scan (rc 1)."""
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    lines = text.splitlines()
    findings: List[Dict[str, object]] = []
    for lineno, line in enumerate(lines, start=1):
        seen: set = set()
        for rid, sev, _desc, pat in rules:
            if rid in seen:
                continue
            if pat.search(line):
                seen.add(rid)
                findings.append({
                    "file": path,
                    "line": lineno,
                    "rule_id": rid,
                    "severity": sev,
                    "text": line.strip()[:200],
                })
    findings.sort(key=lambda f: (f["file"], f["line"], f["rule_id"]))
    return findings


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def _write_json_report(path: str, report: dict) -> bool:
    """Write `report` as JSON to `path`. Returns True on success, False (after
    printing an error) if the path is unwritable."""
    try:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2, sort_keys=True)
            fh.write("\n")
        return True
    except OSError as exc:
        sys.stderr.write("ERROR: cannot write JSON output %s: %s\n"
                         % (path, exc))
        return False


def _failure_report(root: str, readme_present: bool, needs_present: bool,
                    docs_present: bool, find_status: str,
                    error: str) -> dict:
    """A complete, JSON-serializable failure report for an incomplete scan.

    Used by every early fail-closed return (missing root, missing required
    member, empty corpus) and by the census-failure path so that a requested,
    writable `--json` output always exists and truthfully carries
    ``exit_code=1`` and ``scan_complete=false`` rather than leaving no file at
    all. `find_status` is one of "succeeded"/"failed"/"unavailable".
    """
    return {
        "tool": "doc_drift_sweep.py",
        "root": root,
        "generated_utc": _dt.datetime.now(_dt.timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ"),
        "exit_code": 1,
        "scan_complete": False,
        "census": {
            "readme_present": readme_present,
            "needs_user_present": needs_present,
            "docs_present": docs_present,
            "docs_md": 0,
            "total_scanned": 0,
            "find_shell_count": None,
            "expected_from_find_plus_needs": (1 if needs_present else 0),
            "census_ok": False,
        },
        "excluded_patterns": {
            "names": list(EXCLUDED_NAMES),
            "globs": list(EXCLUDED_GLOBS),
        },
        "unreadable": [],
        "rules": [
            {"id": rid, "severity": sev, "description": desc,
             "pattern": pat.pattern}
            for rid, sev, desc, pat in RULES
        ],
        "findings": [],
        "by_rule": {},
        "by_severity": {},
        "summary": {
            "total_findings": 0,
            "files_with_findings": 0,
            "has_stale_claims": False,
        },
        "error": error,
    }


def _expected_disp(find_succeeded: bool, find_failed: bool, find_status: str,
                   find_expected: int, glob_expected: int) -> str:
    """Human-readable census expectation line. Distinguishes a successful
    `find` (exact count), a failed `find` (attempted but errored), and a
    genuinely unavailable `find` (falls back to the in-process glob count)."""
    if find_succeeded:
        return "%d" % find_expected
    if find_failed:
        return "find failed (status=%s); census failed, no fallback used" % find_status
    return "(shell find unavailable; glob=%d)" % glob_expected


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        description="Deterministic stale-claim / doc-drift sweep over a fixed "
                    "docs corpus. Exit: 0 clean, 2 findings, 1 scan-failure.")
    ap.add_argument("--root", default=".",
                    help="repository root to scan (default: .)")
    ap.add_argument("--json", dest="json_out", default=None,
                    help="write findings report to this path (JSON)")
    args = ap.parse_args(argv)

    root = os.path.abspath(args.root)

    # ---- pre-conditions (fail-closed: rc 1) ------------------------------- #
    if not os.path.isdir(root):
        # A missing root is an INCOMPLETE scan. Emit a truthful failure JSON
        # when a writable path was requested (see _failure_report), then fail.
        rep = _failure_report(root, False, False, False, "unavailable",
                              "corpus root not found")
        sys.stderr.write("ERROR: %s\n" % rep["error"])
        if args.json_out:  # --json is optional; only write when requested
            _write_json_report(args.json_out, rep)
        return 1

    # Exact-corpus membership is required. Missing any member is an INCOMPLETE
    # scan (fail closed, rc 1), never a clean/empty result.
    readme_present = os.path.isfile(os.path.join(root, "README.md"))
    docs_present = os.path.isdir(os.path.join(root, "docs"))
    needs_present = os.path.isfile(os.path.join(root, "NEEDS_USER.md"))
    missing = [name for name, ok in [
        ("README.md", readme_present),
        ("docs/", docs_present),
        ("NEEDS_USER.md", needs_present),
    ] if not ok]
    if missing:
        # Missing any required member is an INCOMPLETE scan. Emit a truthful
        # failure JSON (with the presence flags computed above) when a writable
        # path was requested, then fail-closed.
        rep = _failure_report(
            root, readme_present, needs_present, docs_present, "unavailable",
            "missing required corpus member(s): %s" % ", ".join(missing))
        sys.stderr.write("ERROR: %s\n" % rep["error"])
        if args.json_out:  # --json is optional; only write when requested
            _write_json_report(args.json_out, rep)
        return 1

    corpus = build_corpus(root)
    if not corpus:
        rep = _failure_report(
            root, readme_present, needs_present, docs_present, "unavailable",
            "empty corpus under %s" % root)
        sys.stderr.write("ERROR: %s\n" % rep["error"])
        if args.json_out:  # --json is optional; only write when requested
            _write_json_report(args.json_out, rep)
        return 1

    shell_find = shutil.which("find") is not None
    from_count = find_corpus_count(shell_find, root)
    # Distinguish "find unavailable" (None -> glob fallback is legitimate) from
    # "find attempted and failed" (FIND_FAILED -> fail-closed).
    find_succeeded = isinstance(from_count, int)
    find_failed = from_count is FIND_FAILED
    find_unavailable = from_count is None
    # expected from `find README.md docs -name '*.md'` + NEEDS_USER.md
    # (readme_present / needs_present were validated above as required members)
    find_expected = ((from_count if find_succeeded else 0)
                     + (1 if needs_present else 0))
    glob_expected = find_expected if find_succeeded else len(corpus)
    # A census is only "ok" when find succeeded and matches the glob count, or
    # when find was genuinely unavailable (glob fallback). A failed find is a
    # census failure, never a clean result.
    census_ok = (not find_failed) and (
        find_unavailable
        or (from_count + (1 if needs_present else 0) == len(corpus)))
    find_status = "succeeded" if find_succeeded \
        else ("failed" if find_failed else "unavailable")

    # ---- scan (fail-closed on unreadable content) ------------------------ #
    all_findings: List[Dict[str, object]] = []
    unreadable: List[str] = []
    for path in corpus:
        try:
            all_findings.extend(scan_file(path, RULES))
        except (UnicodeDecodeError, OSError):
            unreadable.append(path)

    scan_complete = (len(unreadable) == 0) and census_ok
    exit_code = 0 if (scan_complete and not all_findings) else (2 if scan_complete else 1)

    if not scan_complete and exit_code != 1:
        exit_code = 1

    # ---- report ---------------------------------------------------------- #
    by_rule: Dict[str, int] = {}
    by_sev: Dict[str, int] = {}
    for f in all_findings:
        by_rule[f["rule_id"]] = by_rule.get(f["rule_id"], 0) + 1
        by_sev[f["severity"]] = by_sev.get(f["severity"], 0) + 1

    rule_docs = [
        {"id": rid, "severity": sev, "description": desc, "pattern": pat.pattern}
        for rid, sev, desc, pat in RULES
    ]

    report = {
        "tool": "doc_drift_sweep.py",
        "root": root,
        "generated_utc": _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "exit_code": exit_code,
        "scan_complete": scan_complete,
        "census": {
            "readme_present": readme_present,
            "needs_user_present": needs_present,
            "docs_md": len(corpus) - (1 if readme_present else 0) - (1 if needs_present else 0),
            "total_scanned": len(corpus),
            "find_shell_count": None if not find_succeeded else from_count,
            "expected_from_find_plus_needs": find_expected,
            "census_ok": census_ok,
            "find_status": find_status,
        },
        "excluded_patterns": {
            "names": list(EXCLUDED_NAMES),
            "globs": list(EXCLUDED_GLOBS),
        },
        "unreadable": unreadable,
        "rules": rule_docs,
        "findings": all_findings,
        "by_rule": by_rule,
        "by_severity": by_sev,
        "summary": {
            "total_findings": len(all_findings),
            "files_with_findings": len({f["file"] for f in all_findings}),
            "has_stale_claims": bool(all_findings),
        },
    }

    # ---- stdout: human census self-check (always printed) ---------------- #
    print("doc_drift_sweep — corpus census self-check")
    print("  root: %s" % root)
    print("  scanned: %d files" % len(corpus))
    print("  expected (find README.md docs -name '*.md' | wc -l + 1 NEEDS_USER): "
          "%s" % (_expected_disp(find_succeeded, find_failed, find_status,
                                 find_expected, glob_expected)))
    print("  census_ok: %s" % census_ok)
    print("  scan_complete: %s" % scan_complete)
    print("  stale-claim findings: %d" % len(all_findings))
    for rid, sev, desc, _pat in RULES:
        print("    rule %-18s [%s] %s" % (rid, sev, desc))
    if all_findings:
        print("  findings by rule: %s" % json.dumps(by_rule))
        print("  top findings:")
        for f in all_findings[:25]:
            rel = os.path.relpath(f["file"], root)
            print("    %s:%d  %-16s %s" % (rel, f["line"], f["rule_id"], f["text"]))
        if len(all_findings) > 25:
            print("    ... %d more" % (len(all_findings) - 25))
    if unreadable:
        print("  UNREADABLE: %s" % unreadable)

    # ---- JSON output (rc 1 if unwritable) -------------------------------- #
    if args.json_out:
        if not _write_json_report(args.json_out, report):
            return 1

    return exit_code


def run_selftest(argv: Optional[Sequence[str]] = None) -> int:
    """Isolated, in-memory regression suite for the exit-code contract, the
    exact-corpus fail-closed rule, `tmp*` exclusion/census consistency, and the
    DRIFT-HASH-PIN rule. Fixtures are built under a temp dir (never the repo).
    Returns 0 iff every assertion passes.
    """
    args = argparse.ArgumentParser()
    args.add_argument("--root", default=".")
    args.parse_args(argv)  # validates argv; root not needed (fixtures use tmp dir)

    import tempfile, json as _json
    import shutil as _shutil
    import io as _io

    failures = []

    def check(label: str, cond: bool, detail: str = "") -> None:
        mark = "PASS" if cond else "FAIL"
        print("  [%s] %s%s" % (mark, label, (" -- " + detail) if detail else ""))
        if not cond:
            failures.append(label)

    def write(path: str, text: str) -> None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)

    def run(root: str, json_out: str) -> int:
        return main(["--root", root, "--json", json_out])

    def read_json(path: str) -> dict:
        if not os.path.isfile(path):
            return None
        with open(path, "r", encoding="utf-8") as fh:
            return _json.load(fh)

    def run_no_json(root: str):
        """Run main with only --root (no --json); returns (rc, stderr_text)."""
        err = _io.StringIO()
        old = sys.stderr
        sys.stderr = err
        try:
            rc = main(["--root", root])
        finally:
            sys.stderr = old
        return rc, err.getvalue()

    def run_capture(root: str, *extra):
        """Run main capturing (rc, stdout_text, stderr_text)."""
        out, err = _io.StringIO(), _io.StringIO()
        so, se = sys.stdout, sys.stderr
        sys.stdout, sys.stderr = out, err
        try:
            rc = main(["--root", root, *extra])
        finally:
            sys.stdout, sys.stderr = so, se
        return rc, out.getvalue(), err.getvalue()

    tmpbase = tempfile.mkdtemp(prefix="dswp-selftest-")
    json_out = os.path.join(tmpbase, "out.json")

    def restore_path(prev):
        if prev is None:
            os.environ.pop("PATH", None)
        else:
            os.environ["PATH"] = prev

    def set_fake_find(bin_dir: str, error_msg: str, rc: int):
        """Install an executable fake `find` in `bin_dir` that prints `error_msg`
        to stderr and exits `rc`, then prepend `bin_dir` to PATH (returned prev
        must be handed to restore_path)."""
        path = os.path.join(bin_dir, "find")
        os.makedirs(bin_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("#!/bin/sh\n")
            fh.write('echo "%s" >&2\n' % error_msg)
            fh.write("exit %d\n" % rc)
        os.chmod(path, 0o755)
        prev = os.environ.get("PATH", "")
        os.environ["PATH"] = bin_dir + os.pathsep + prev
        return prev

    print("== missing required corpus members (expect rc 1, no clean result) ==")
    for member, make in [
        ("README.md", lambda r: os.remove(os.path.join(r, "README.md"))),
        ("docs/", lambda r: _shutil.rmtree(os.path.join(r, "docs"))),
        ("NEEDS_USER.md", lambda r: os.remove(os.path.join(r, "NEEDS_USER.md"))),
    ]:
        r = os.path.join(tmpbase, "full-" + member.replace("/", "_"))
        os.makedirs(r, exist_ok=True)
        write(os.path.join(r, "README.md"), "# Title\n\n## Done\n- complete\n")
        write(os.path.join(r, "NEEDS_USER.md"), "done\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), "a\n")
        make(r)
        rc = run(r, json_out)
        j = read_json(json_out)
        check("missing %s -> rc 1" % member, rc == 1, "rc=%d" % rc)
        # main() now constructs and writes a failure JSON for every requested,
        # writable --json path, even for these early fail-closed returns. Assert
        # the JSON exists and truthfully carries scan_complete=false,
        # exit_code=1, and census_ok=false (no false-clean result).
        check("missing %s -> JSON written" % member, j is not None,
              "json_exists=%r" % (j is not None))
        if j is not None:
            check("missing %s -> scan_complete=false" % member,
                  j.get("scan_complete") is False,
                  "scan_complete=%r" % j.get("scan_complete"))
            check("missing %s -> exit_code=1" % member,
                  j.get("exit_code") == 1,
                  "exit_code=%r" % j.get("exit_code"))
            check("missing %s -> census_ok=false" % member,
                  j["census"].get("census_ok") is False,
                  "census_ok=%r" % j["census"].get("census_ok"))
            check("missing %s -> error present" % member,
                  isinstance(j.get("error"), str) and j.get("error"),
                  "error=%r" % j.get("error"))

    print("== missing members, NO --json (optional --json; rc 1, no crash) ==")
    for member, make in [
        ("README.md", lambda r: os.remove(os.path.join(r, "README.md"))),
        ("docs/", lambda r: _shutil.rmtree(os.path.join(r, "docs"))),
        ("NEEDS_USER.md", lambda r: os.remove(os.path.join(r, "NEEDS_USER.md"))),
    ]:
        r = os.path.join(tmpbase, "nojson-" + member.replace("/", "_"))
        os.makedirs(r, exist_ok=True)
        write(os.path.join(r, "README.md"), "# Title\n\n## Done\n- complete\n")
        write(os.path.join(r, "NEEDS_USER.md"), "done\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), "a\n")
        make(r)
        rc, serr = run_no_json(r)
        check("no --json missing %s -> rc 1" % member, rc == 1, "rc=%d" % rc)
        check("no --json missing %s -> no TypeError" % member,
              "TypeError" not in serr, "stderr=%r" % serr.strip())
        check("no --json missing %s -> error msg present" % member,
              "missing required corpus member" in serr,
              "stderr=%r" % serr.strip())

    print("== exact-corpus present (expect rc 2 with findings) ==")
    r = os.path.join(tmpbase, "present")
    os.makedirs(r, exist_ok=True)
    write(os.path.join(r, "README.md"), "# Title\n\n## Done\n- complete\n")
    write(os.path.join(r, "NEEDS_USER.md"), "done\n")
    os.makedirs(os.path.join(r, "docs"), exist_ok=True)
    write(os.path.join(r, "docs", "a.md"), "a\n")
    rc = run(r, json_out)
    j = read_json(json_out)
    check("present corpus -> rc 2 (has findings)", rc == 2, "rc=%d" % rc)
    check("present corpus -> census holds",
          j["census"]["census_ok"] is True
          and j["census"]["total_scanned"] == j["census"]["expected_from_find_plus_needs"],
          "scanned=%d expected=%d" % (j["census"]["total_scanned"],
                                      j["census"]["expected_from_find_plus_needs"]))

    print("== clean corpus (expect rc 0) ==")
    r = os.path.join(tmpbase, "clean")
    os.makedirs(r, exist_ok=True)
    write(os.path.join(r, "README.md"), "# Title\n\nPlain prose, nothing pinned.\n")
    write(os.path.join(r, "NEEDS_USER.md"), "plain\n")
    os.makedirs(os.path.join(r, "docs"), exist_ok=True)
    write(os.path.join(r, "docs", "a.md"), "plain\n")
    rc = run(r, json_out)
    j = read_json(json_out)
    check("clean corpus -> rc 0", rc == 0, "rc=%d findings=%d" % (rc, j["summary"]["total_findings"]))
    check("clean corpus -> scan_complete true", j.get("scan_complete") is True)

    print("== tmp* exclusion + census consistency ==")
    for subdir in ("tmp", "tmp-scratch", "tmp_c4_0"):
        r = os.path.join(tmpbase, "excl-" + subdir)
        os.makedirs(r, exist_ok=True)
        # Clean base (no finding tokens): only docs/<subdir>/bad.md carries a
        # claim-like line. rc 0 therefore proves bad.md was excluded (if it were
        # scanned, its "complete" would make rc 2).
        write(os.path.join(r, "README.md"), "# Title\n\nPlain prose, nothing pinned.\n")
        write(os.path.join(r, "NEEDS_USER.md"), "plain prose here\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), "plain prose\n")
        write(os.path.join(r, "docs", subdir, "bad.md"), "# Done\n- complete\n")
        rc = run(r, json_out)
        j = read_json(json_out)
        check("docs/%s/bad.md excluded (rc 0, not scanned)" % subdir,
              rc == 0 and j["census"]["total_scanned"] == 3 and j["census"]["census_ok"] is True,
              "rc=%d scanned=%d census_ok=%r" % (rc, j["census"]["total_scanned"], j["census"].get("census_ok")))

    print("== nested excluded dirs never fail census ==")
    r = os.path.join(tmpbase, "nested")
    os.makedirs(r, exist_ok=True)
    # Clean base; the nested dirs each carry a "complete" claim. If any nested
    # dir were scanned, rc would be 2 and census would exceed the clean base.
    write(os.path.join(r, "README.md"), "# Title\n\nPlain prose, nothing pinned.\n")
    write(os.path.join(r, "NEEDS_USER.md"), "plain prose here\n")
    os.makedirs(os.path.join(r, "docs"), exist_ok=True)
    write(os.path.join(r, "docs", "a.md"), "plain prose\n")
    for sub in ("docs/plans", "docs/phase5-results", "docs/.pytest-tmp", "docs/tmp-x"):
        write(os.path.join(r, sub, "x.md"), "# Done\n- complete\n")
    rc = run(r, json_out)
    j = read_json(json_out)
    check("nested excluded dirs -> rc 0, census holds",
          rc == 0 and j["census"]["total_scanned"] == 3 and j["census"]["census_ok"] is True,
          "rc=%d scanned=%d census_ok=%r" % (rc, j["census"]["total_scanned"], j["census"].get("census_ok")))

    print("== DRIFT-HASH-PIN positives (each must match) ==")
    for s in ["HEAD=abcdef", "HEAD:abcdef", "HEAD is abcdef", "commit abcdef", "sha abcdef",
              "rev:abcdef", "hash abcdef",
              "HEAD=`abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789`",
              "commit abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789",
              "rev:abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789"]:
        r = os.path.join(tmpbase, "pinpos")
        os.makedirs(r, exist_ok=True)
        write(os.path.join(r, "README.md"), "# Title\n")
        write(os.path.join(r, "NEEDS_USER.md"), "x\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), s + "\n")
        rc = run(r, json_out)
        j = read_json(json_out)
        had = any(f["rule_id"] == "DRIFT-HASH-PIN" for f in j["findings"])
        check("PIN match: %s" % s, rc == 2 and had, "rc=%d had_pin=%r" % (rc, had))

    print("== DRIFT-HASH-PIN negatives (each must NOT match) ==")
    for s in ["HEAD is not hex", "hashes are fine", "commitment is abcdef", "revisions are abcdef", "no pin here"]:
        r = os.path.join(tmpbase, "pinneg")
        os.makedirs(r, exist_ok=True)
        write(os.path.join(r, "README.md"), "# Title\n")
        write(os.path.join(r, "NEEDS_USER.md"), "x\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), s + "\n")
        rc = run(r, json_out)
        j = read_json(json_out)
        had = any(f["rule_id"] == "DRIFT-HASH-PIN" for f in j["findings"])
        check("PIN no-match: %s" % s, rc == 0 and not had, "rc=%d had_pin=%r" % (rc, had))

    print("== other rule positives ==")
    cases = {
        "DRIFT-VERSION-PIN": "version 1.2.3 is pinned",
        "DRIFT-HASH-MANIFEST": "sha256: abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef01",
        "DRIFT-COUNT": "500 questions across 6 task types",
        "DRIFT-BENCH": "Store memory 67ms latency",
    }
    for rid, s in cases.items():
        r = os.path.join(tmpbase, "rule-" + rid)
        os.makedirs(r, exist_ok=True)
        write(os.path.join(r, "README.md"), "# Title\n")
        write(os.path.join(r, "NEEDS_USER.md"), "x\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), s + "\n")
        rc = run(r, json_out)
        j = read_json(json_out)
        had = any(f["rule_id"] == rid for f in j["findings"])
        check("%s matches: %r" % (rid, s), rc == 2 and had, "rc=%d had=%r" % (rc, had))

    print("== fail-closed: invalid UTF-8 (expect rc 1) ==")
    r = os.path.join(tmpbase, "badutf")
    os.makedirs(r, exist_ok=True)
    write(os.path.join(r, "README.md"), "# Title\n")
    write(os.path.join(r, "NEEDS_USER.md"), "x\n")
    os.makedirs(os.path.join(r, "docs"), exist_ok=True)
    with open(os.path.join(r, "docs", "a.md"), "wb") as fh:
        fh.write(b"# Done\n\xff\xfe invalid\n")
    rc = run(r, json_out)
    j = read_json(json_out)
    check("invalid UTF-8 -> rc 1, scan_complete false", rc == 1 and j.get("scan_complete") is False,
          "rc=%d scan_complete=%r" % (rc, j.get("scan_complete")))

    print("== fail-closed: unwritable JSON path (expect rc 1) ==")
    r = os.path.join(tmpbase, "ok")
    os.makedirs(r, exist_ok=True)
    write(os.path.join(r, "README.md"), "# Title\n")
    write(os.path.join(r, "NEEDS_USER.md"), "x\n")
    os.makedirs(os.path.join(r, "docs"), exist_ok=True)
    write(os.path.join(r, "docs", "a.md"), "a\n")
    bad_json = os.path.join(r, "no-such-dir", "out.json")
    rc = run(r, bad_json)
    check("unwritable JSON -> rc 1", rc == 1, "rc=%d" % rc)

    print("== fail-closed: nonexistent root (expect rc 1) ==")
    rc = run(os.path.join(tmpbase, "does-not-exist"), json_out)
    j = read_json(json_out)
    check("missing root -> rc 1", rc == 1, "rc=%d" % rc)
    check("missing root -> JSON written", j is not None,
          "json_exists=%r" % (j is not None))
    if j is not None:
        check("missing root -> scan_complete=false",
              j.get("scan_complete") is False,
              "scan_complete=%r" % j.get("scan_complete"))

    print("== missing root, NO --json (rc 1, no crash) ==")
    rc, serr = run_no_json(os.path.join(tmpbase, "does-not-exist-nojson"))
    check("no --json missing root -> rc 1", rc == 1, "rc=%d" % rc)
    check("no --json missing root -> no TypeError", "TypeError" not in serr,
          "stderr=%r" % serr.strip())
    check("no --json missing root -> error msg present",
          "corpus root not found" in serr, "stderr=%r" % serr.strip())

    print("== failed find (synthetic exit 42) must NOT be false-clean ==")
    # A `find` on PATH that exits nonzero (after being selected) must propagate
    # as a fail-closed scan failure (rc 1, scan_complete=false, census_ok=false),
    # never fall back to the glob and return a clean rc 0.
    prev = set_fake_find(os.path.join(tmpbase, "fakebin-fail"),
                         "fake find: simulated failure", 42)
    try:
        r = os.path.join(tmpbase, "fakefail")
        os.makedirs(r, exist_ok=True)
        write(os.path.join(r, "README.md"), "# Title\n")
        write(os.path.join(r, "NEEDS_USER.md"), "x\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), "plain\n")
        rc = run(r, json_out)
        j = read_json(json_out)
        check("failed find (exit 42) -> rc 1", rc == 1, "rc=%d" % rc)
        check("failed find (exit 42) -> JSON written", j is not None,
              "json_exists=%r" % (j is not None))
        if j is not None:
            check("failed find (exit 42) -> scan_complete=false",
                  j.get("scan_complete") is False,
                  "scan_complete=%r" % j.get("scan_complete"))
            check("failed find (exit 42) -> census_ok=false",
                  j["census"].get("census_ok") is False,
                  "census_ok=%r" % j["census"].get("census_ok"))
            check("failed find (exit 42) -> find_status=failed",
                  j["census"].get("find_status") == "failed",
                  "find_status=%r" % j["census"].get("find_status"))
            check("failed find (exit 42) -> exit_code=1",
                  j.get("exit_code") == 1, "exit_code=%r" % j.get("exit_code"))
            rc2, so, se = run_capture(r, "--json", json_out)
            check("failed find (exit 42) -> stdout truth (no glob fallback)",
                  "glob fallback" not in so and "no fallback used" in so,
                  "stdout_last=%r" % (so.splitlines()[-1] if so.strip() else "(empty)"))
    finally:
        restore_path(prev)

    print("== failed find (exit 0, too few paths) still fails census ==")
    # A `find` that exits 0 but emits fewer paths than the glob would still be a
    # census mismatch: rc 1, scan_complete=false, census_ok=false (retained from
    # the prior fix). Restore real find before other cases.
    prev = set_fake_find(os.path.join(tmpbase, "fakebin-few"),
                         "fake find: partial output", 0)
    try:
        os.environ["PATH"] = os.path.join(tmpbase, "fakebin-few") + os.pathsep + os.environ["PATH"]
        # Emit only 1 line, but the corpus has 3 files -> census mismatch.
        r = os.path.join(tmpbase, "fakefew")
        os.makedirs(r, exist_ok=True)
        write(os.path.join(r, "README.md"), "# Title\n")
        write(os.path.join(r, "NEEDS_USER.md"), "x\n")
        os.makedirs(os.path.join(r, "docs"), exist_ok=True)
        write(os.path.join(r, "docs", "a.md"), "plain\n")
        # Override the fake to print a single line: rewrite it.
        with open(os.path.join(tmpbase, "fakebin-few", "find"), "w",
                  encoding="utf-8") as fh:
            fh.write("#!/bin/sh\necho README.md\nexit 0\n")
        os.chmod(os.path.join(tmpbase, "fakebin-few", "find"), 0o755)
        rc = run(r, json_out)
        j = read_json(json_out)
        check("failed find (exit 0, 1 path) -> rc 1", rc == 1, "rc=%d" % rc)
        if j is not None:
            check("failed find (exit 0, 1 path) -> scan_complete=false",
                  j.get("scan_complete") is False,
                  "scan_complete=%r" % j.get("scan_complete"))
            check("failed find (exit 0, 1 path) -> census_ok=false",
                  j["census"].get("census_ok") is False,
                  "census_ok=%r" % j["census"].get("census_ok"))
            check("failed find (exit 0, 1 path) -> find_status=succeeded",
                  j["census"].get("find_status") == "succeeded",
                  "find_status=%r" % j["census"].get("find_status"))
    finally:
        restore_path(prev)

    print()
    if failures:
        print("SELFTEST FAILED (%d): %s" % (len(failures), failures))
        return 1
    print("SELFTEST OK: all assertions passed")
    return 0


if __name__ == "__main__":
    argv = sys.argv[1:]
    if "--selftest" in argv:
        remaining = [a for a in argv if a != "--selftest"]
        if "--root" not in remaining:
            remaining.append(".")
        sys.exit(run_selftest(remaining))
    sys.exit(main(argv))
