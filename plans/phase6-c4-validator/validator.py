#!/usr/bin/env python3
# Phase 6 C4 standalone D5-supersession validator (Route A, accepted path).
# Contract: exit 0 all predicates pass; 1 predicate failure (FAIL lines + RESULT);
# 2 IO/usage/internal error (ERROR line). Absence is ENOENT only; any other
# OSError is exit 2 (fail closed). Inputs are read as raw bytes and UTF-8
# decoded WITHOUT newline translation, so CRLF bytes fail byte-comparison.
# Prepared by developer 3d3fc688; rev 2 closes review-p6-c4-validator-s39 1-5.
"""c4-validator: checks the D5 supersession addendum state of plans/phase-plan.md."""
import argparse
import datetime
import hashlib
import os
import pathlib
import re
import sys

VERSION = "1.1.0-s39r2"

APPROVED_ADDENDUM_LINES = [
    '> **D5 supersession — 2026-12-17 (Phase 6 C4).** The D5 statements in this section are superseded:',
    '> the D5 row above ("READY, NOT DELETED", pre-insertion L55), the "D5 — delete 3 byte-identical',
    '> root duplicates" item in the user-authorization table (pre-insertion L63), and the "D5 deletion"',
    '> work-order step (pre-insertion L86). The three root',
    '> duplicates `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md` and',
    '> `manifest-pending-recheck.md` were deleted from the repo root and are **verified absent in this',
    '> checkout**; `.cao-tasks/20261205-phase0-resume/` (the historical copy location named by the older',
    '> text) is also absent from this checkout. Governing policy: `decisions.md` D-006 (L44–47: superseded',
    '> root artifacts are moved, not deleted); the authorization table above classes this deletion as',
    "> `destructive` and `user-only`, so the user's authorisation is the deletion authority. Historical record of the deletion and of the copies:",
    '> `status.md:159`; the copy statement is also quoted in `plans/stale-claims-recheck.md` §4.',
    '> The pointer `d5-deletion-readiness-20261211.md` is an **unavailable historical citation** (not',
    '> present in this checkout); the preserved evidence is the two tracked records named here.',
    '> Historical text above is preserved unrewritten per `plans/phase6-ops-docs.md` L101/L126.',
]
EXPECTED_ADDENDUM_SHA256 = "d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd"
FROZEN_D5_LINES = [
    '| D5 duplicates | **READY, NOT DELETED** — 3 root files byte-identical and unreferenced; `rm` commands prepared; review APPROVED | `d5-deletion-readiness-20261211.md` |',
    '| 1 | **D5** — delete 3 byte-identical root duplicates: `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` | destructive, local | none | task-dir copies stay; irreversible → user-only |',
    'E5 GREEN on both hosts, E6 four runs PASS, D5/D4/C resolved, artifacts committed with SHA256s, tag cut. **Not met today.**',
    '1. D5 deletion (user-authorized) and D4 commit.',
]
SECTION4_AMENDED_LINES = [
    '### 4. D5 Deletion Status — ACTIVE',
    '',
    '**Claim from inventory:** `phase-plan.md` L50 claims D5 is "READY, NOT DELETED" but files are already deleted.',
    '',
    '**Live verification:**',
    '- `HANDOFF-2026-12-11-supervisor-restart.md` L44: "✅ DONE | e4-auth-runbook-path-consistency-review.md, e6-gate-run-checklist-draft.md, manifest-pending-recheck.md deleted from root"',
    '- File check: `ls e4-auth-runbook-path-consistency-review.md e6-gate-run-checklist-draft.md manifest-pending-recheck.md` → files not found at root',
    '',
    '**Status:** ✅ ACTIVE — Deletion status stale in phase-plan.md',
    '',
    '**Corrected sentence:** `phase-plan.md` L50 should read: "**DONE**: deleted `e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md` from repo root; copies remain in `.cao-tasks/20261205-phase0-resume/`."',
    '',
    '> **2026-12-20 amendment (independent owner, Phase 6 C4 gate).** The "copies remain in',
    '> `.cao-tasks/20261205-phase0-resume/`" clause above is stale: `.cao-tasks/20261205-phase0-resume/`',
    '> is absent from this checkout (verified absent, `phase6-c4-execution-checklist-fix-s24.md` Step 0.4).',
    '> This D5 entry is **Resolved by dated supersession** addendum pending insertion in',
    '> `plans/phase-plan.md` by the C4 executor (Step 1, `phase6-c4-execution-checklist-fix-s24.md` §1),',
    '> per the supervisor decision recorded in `decisions.md` ("2026-12-20 Phase 6 C4 gate opening").',
    '> The historical lines above are preserved unrewritten; once the C4 executor inserts the',
    '> supersession addendum, it supersedes the stale "copies remain" clause. See also',
    '> `plans/phase6-c4-prep-s23.md` §3 (P1/P2/P4) and the execution-plan amendment in',
    '> `plans/phase6-execution-plan.md` row 9 / check 2.',
    '',
    '---',
    '',
]
EXPECTED_SECTION4_SHA256 = "d62256d54fac77ce5c452ad5cdc75e73ef50f7e7ed7f7864159896322446a6ed"
THREE = ["e4-auth-runbook-path-consistency-review.md",
         "e6-gate-run-checklist-draft.md", "manifest-pending-recheck.md"]
CAO_DIR = ".cao-tasks/20261205-phase0-resume"
APPROVED_TEXT = "\n".join(APPROVED_ADDENDUM_LINES) + "\n"
FROZEN_SECTION_4 = "\n".join(SECTION4_AMENDED_LINES) + "\n"
ADDENDUM_MARKER = "> **D5 supersession"
DATE_RE = re.compile(r"D5 supersession \u2014 (\d{4})-(\d{2})-(\d{2})")
D5WORD = re.compile(r"(?<![A-Za-z0-9])D5(?![A-Za-z0-9])")
SEC4_HEAD = re.compile(r"^###\s+4\.")
ANY_HEAD = re.compile(r"^#{1,3}\s")


def read_doc(path, label):
    try:
        data = pathlib.Path(path).read_bytes()
    except OSError as exc:
        print("ERROR cannot read %s %r: %s" % (label, str(path), exc))
        sys.exit(2)
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("ERROR %s %r is not valid UTF-8: %s" % (label, str(path), exc))
        sys.exit(2)


def fs_absent(path):
    """True when absent (ENOENT only), False when present; any other OSError exits 2."""
    try:
        os.lstat(path)
    except FileNotFoundError:
        return True
    except OSError as exc:
        print("ERROR cannot stat %r: %s (absence is ENOENT only)" % (str(path), exc))
        sys.exit(2)
    return False


def main():
    ap = argparse.ArgumentParser(prog="c4-validator",
                                 description="Phase 6 C4 D5-supersession validator (read-only, fail closed)")
    ap.add_argument("--execution-date", default=None, metavar="YYYY-MM-DD",
                    help="captured execution date the addendum must match")
    ap.add_argument("--plan", default=os.environ.get("PLAN", "plans/phase-plan.md"))
    ap.add_argument("--recheck", default=os.environ.get("RECHECK", "plans/stale-claims-recheck.md"))
    ap.add_argument("--decisions", default=os.environ.get("DECISIONS", "decisions.md"))
    ap.add_argument("--root", default=os.environ.get("ROOT", "."))
    ap.add_argument("--version", action="store_true")
    args = ap.parse_args()
    if args.version:
        print("c4-validator %s" % VERSION)
        return 0
    if args.execution_date is None:
        print("ERROR --execution-date is required (usage: c4-validator --execution-date YYYY-MM-DD [--plan P] [--recheck P] [--decisions P] [--root DIR])")
        return 2
    dm = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", args.execution_date)
    if not dm:
        print("ERROR invalid --execution-date %r (want YYYY-MM-DD)" % args.execution_date)
        return 2
    try:
        exec_date = datetime.date(*[int(g) for g in dm.groups()])
    except ValueError as exc:
        print("ERROR invalid --execution-date %r: %s" % (args.execution_date, exc))
        return 2
    if hashlib.sha256(APPROVED_TEXT.encode("utf-8")).hexdigest() != EXPECTED_ADDENDUM_SHA256:
        print("ERROR internal self-check failed: embedded addendum bytes do not match the frozen hash")
        return 2
    if hashlib.sha256(FROZEN_SECTION_4.encode("utf-8")).hexdigest() != EXPECTED_SECTION4_SHA256:
        print("ERROR internal self-check failed: embedded section-4 amendment does not match its frozen hash")
        return 2
    plan = read_doc(args.plan, "plan")
    recheck = read_doc(args.recheck, "recheck")
    decisions = read_doc(args.decisions, "decisions")
    print("c4-validator %s exec_date=%s root=%s" % (VERSION, exec_date.isoformat(), args.root))
    fail = []

    def check(name, cond, detail=""):
        print(("PASS " if cond else "FAIL ") + name + (("  " + detail) if detail and not cond else ""))
        if not cond:
            fail.append(name)

    root = args.root
    absent = {f: fs_absent(os.path.join(root, f)) for f in THREE}
    absent[CAO_DIR] = fs_absent(os.path.join(root, CAO_DIR))
    for f in THREE:
        check("P1 absent: " + f, absent[f])
    check("P2 .cao-tasks/20261205-phase0-resume absent", absent[CAO_DIR])
    lines = plan.split("\n")
    n_ready = plan.count("**READY, NOT DELETED**")
    check("P3 historical READY row preserved exactly once", n_ready == 1, "count=%d" % n_ready)

    marks = [i for i, l in enumerate(lines) if l.startswith(ADDENDUM_MARKER)]

    def extent(i):
        j = i
        while j < len(lines) and lines[j].startswith(">"):
            j += 1
        return i, j

    check("P4a exactly one addendum block", len(marks) == 1, "count=%d" % len(marks))
    blk_text = ""
    blk_norm = ""
    start = -1
    end0 = -1
    if len(marks) == 1:
        start, end0 = extent(marks[0])
        blk_text = "\n".join(lines[start:end0]) + "\n"
        blk_norm = " ".join(ln.lstrip("> ").strip() for ln in lines[start:end0])
        check("P4b addendum block bytes match approved block", blk_text == APPROVED_TEXT,
              "first-diff-line=%s" % first_diff(APPROVED_TEXT, blk_text))
        dm2 = DATE_RE.search(lines[marks[0]])
        ad = None
        if dm2 is None:
            check("P4c addendum date is a real calendar date", False, "date not found")
        else:
            try:
                ad = datetime.date(*[int(g) for g in dm2.groups()])
                check("P4c addendum date is a real calendar date", True)
            except ValueError as exc:
                check("P4c addendum date is a real calendar date", False, str(exc))
        check("P4d addendum date equals captured execution date",
              ad is not None and ad == exec_date, "block=%s captured=%s" % (ad, exec_date))
    else:
        check("P4b addendum block bytes match approved block", False, "no single block")
        check("P4c addendum date is a real calendar date", False, "no single block")
        check("P4d addendum date equals captured execution date", False, "no single block")

    excl = set()
    for mk in marks:
        a, b = extent(mk)
        excl.update(range(a, b))
    d5 = [l for idx, l in enumerate(lines) if idx not in excl and D5WORD.search(l)]
    check("P5 frozen D5 historical lines preserved exactly",
          sorted(d5) == sorted(FROZEN_D5_LINES), "got=%d" % len(d5))

    rl = recheck.split("\n")
    h4 = next((i for i, l in enumerate(rl) if SEC4_HEAD.match(l)), None)
    region = None
    if h4 is not None:
        nxt = next((i for i in range(h4 + 1, len(rl)) if ANY_HEAD.match(rl[i])), len(rl))
        region = "\n".join(rl[h4:nxt]) + "\n"
    amended = region == FROZEN_SECTION_4
    ids = sorted(set(re.findall(r"D-\d{3}", blk_text)))
    missing = [x for x in ids if not re.search(r"\b%s\b" % re.escape(x), decisions)]
    check("P6 recheck section 4 exact approved amendment or verified decision reference",
          amended or (bool(ids) and not missing),
          "section4_exact=%s actual_sha=%s expected_sha=%s parsed_ids=%s unverified=%s" % (
              amended,
              hashlib.sha256(region.encode("utf-8")).hexdigest()[:12] if region else None,
              EXPECTED_SECTION4_SHA256[:12], ids, missing))

    hits = [i + 1 for i, l in enumerate(lines) if "copies remain" in l]
    check("P7a no unqualified 'copies remain' in phase plan (whole file)", not hits,
          "lines=%s" % hits)
    for i in hits:
        print("DIAG P7b plan L%d: %s" % (i, lines[i - 1][:88]))
    if "copies remain" in recheck:
        print("DIAG P7b note: 'copies remain' present in recheck (owned by the frozen amendment)")

    for f in THREE:
        check("P8a addendum names " + f, f in blk_norm)
    check("P8b absence claims qualified in block",
          "verified absent in this checkout" in blk_norm
          and "also absent from this checkout" in blk_norm)
    mismatched = [f for f in list(THREE) + [CAO_DIR] if not absent[f]]
    check("P8c filesystem state matches block absence claims", not mismatched,
          "present=%s" % mismatched)

    hidx = next((i for i, l in enumerate(lines)
                 if l.startswith("## Blocked on explicit user authorization")), -1)
    rows = [i for i, l in enumerate(lines[:hidx]) if l.startswith("|")] if hidx > 0 else []
    table_end = max(rows) if rows else -1
    p9 = (len(marks) == 1 and hidx != -1 and table_end != -1
          and start == table_end + 1
          and end0 < len(lines) and lines[end0] == ""
          and end0 + 1 == hidx)
    check("P9 addendum at approved insertion point with approved context", p9,
          "start=%s end=%s heading=%s table_end=%s" % (start, end0, hidx, table_end))

    print("RESULT:", "PASS" if not fail else "FAIL " + str(fail))
    return 0 if not fail else 1


def first_diff(a, b):
    la, lb = a.split("\n"), b.split("\n")
    if len(la) != len(lb):
        return "line-count %d vs %d" % (len(la), len(lb))
    for k in range(len(la)):
        if la[k] != lb[k]:
            return k + 1
    return "?"


if __name__ == "__main__":
    sys.exit(main())
