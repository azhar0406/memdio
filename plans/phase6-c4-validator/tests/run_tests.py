#!/usr/bin/env python3
# C4 standalone validator fixture/test runner (rev 2, review s39 closure).
# Run from repo root: python3 plans/phase6-c4-validator/tests/run_tests.py
# Writes test-results-s39.json + .md (RC4 run bundle + per-case evidence),
# exits 0 iff every case matches its expected exit code AND exact FAIL set.
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
VALIDATOR = HERE.parent / "validator.py"
DRIVER = HERE / "mock_eacces.py"
FIX = HERE / "fixtures"
TMP = pathlib.Path("/home/node/tmp/opencode/c4val-s39")

P1_E4 = "P1 absent: e4-auth-runbook-path-consistency-review.md"
P1_E6 = "P1 absent: e6-gate-run-checklist-draft.md"
P1_MAN = "P1 absent: manifest-pending-recheck.md"
P2 = "P2 .cao-tasks/20261205-phase0-resume absent"
P4A = "P4a exactly one addendum block"
P4B = "P4b addendum block bytes match approved block"
P4C = "P4c addendum date is a real calendar date"
P4D = "P4d addendum date equals captured execution date"
P5 = "P5 frozen D5 historical lines preserved exactly"
P6 = "P6 recheck section 4 exact approved amendment or verified decision reference"
P7A = "P7a no unqualified 'copies remain' in phase plan (whole file)"
P8A = ["P8a addendum names e4-auth-runbook-path-consistency-review.md",
       "P8a addendum names e6-gate-run-checklist-draft.md",
       "P8a addendum names manifest-pending-recheck.md"]
P8B = "P8b absence claims qualified in block"
P8C = "P8c filesystem state matches block absence claims"
P9 = "P9 addendum at approved insertion point with approved context"
PRE_FAILS = [P4A, P4B, P4C, P4D, P6] + P8A + [P8B, P9]
LIVE_FAILS = [x for x in PRE_FAILS if x != P6]  # live recheck §4 already amended


def argv(plan=None, recheck=None, decisions=None, root=None, date="2026-12-17", extra=None):
    a = []
    if date is not None:
        a += ["--execution-date", date]
    if plan:
        a += ["--plan", str(FIX / plan)]
    if recheck:
        a += ["--recheck", str(FIX / recheck)]
    if decisions:
        a += ["--decisions", str(FIX / decisions)]
    if root:
        a += ["--root", str(FIX / root)]
    if extra:
        a += extra
    return a


def dangling_root():
    d = FIX / "fs_dangling"
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir()
    (d / "e4-auth-runbook-path-consistency-review.md").symlink_to(d / "gone-target")
    return str(d)


def tampered_validator():
    TMP.mkdir(parents=True, exist_ok=True)
    src = VALIDATOR.read_text(encoding="utf-8")
    out = TMP / "validator_tampered.py"
    out.write_text(src.replace(
        'EXPECTED_ADDENDUM_SHA256 = "d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd"',
        'EXPECTED_ADDENDUM_SHA256 = "0000000000000000000000000000000000000000000000000000000000000000"'),
        encoding="utf-8")
    return str(out)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def git(*args):
    return subprocess.run(["git"] + list(args), capture_output=True, text=True,
                          cwd=str(REPO)).stdout


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def input_record(p):
    b = pathlib.Path(p).read_bytes()
    return {"bytes": len(b), "sha256": sha_bytes(b)}


def fs_evidence():
    ev = {}
    for root in (str(REPO), str(FIX / "fs_clean")):
        for f in ["e4-auth-runbook-path-consistency-review.md",
                  "e6-gate-run-checklist-draft.md", "manifest-pending-recheck.md",
                  ".cao-tasks/20261205-phase0-resume"]:
            try:
                os.lstat(os.path.join(root, f))
                state = "present"
            except FileNotFoundError:
                state = "ENOENT(absent)"
            except OSError as exc:
                state = "ERROR:%s" % exc.errno
            ev[os.path.join(root, f)] = state
    return ev


def cases():
    def c(name, purpose, a, code, fails, validator=None, extra_out=None):
        return dict(name=name, purpose=purpose, argv=a, expected_exit=code,
                    expected_fails=fails, validator=str(validator or VALIDATOR),
                    extra_out=extra_out or [])
    post = ("post_plan.md", "recheck_amended.md", "decisions_ok.md", "fs_clean")
    return [
        c("positive_post_addendum", "approved block applied: must pass", argv(*post), 0, []),
        c("positive_decision_id", "P6 via parsed decision ID verified in designated record",
          argv("post_plan.md", "recheck_unrelated.md", "decisions_ok.md", "fs_clean"), 0, []),
        c("pre_addendum_sim", "simulated pre-addendum copy on frozen baseline: fail closed",
          argv("pre_plan.md", "recheck_live.md", "decisions_ok.md", "fs_clean"), 1, PRE_FAILS),
        c("live_direct_pre", "validator vs live tree; recheck §4 already amended (P6 passes)",
          ["--execution-date", "2026-12-17", "--root", "."], 1, LIVE_FAILS),
        c("usage_missing_date_arg", "missing --execution-date is a usage error",
          argv(date=None, root="fs_clean"), 2, []),
        c("usage_impossible_exec_date", "--execution-date 2026-02-30 is a usage error",
          argv(date="2026-02-30", root="fs_clean"), 2, []),
        c("usage_unknown_flag", "unknown flag is a usage error",
          argv(*post, extra=["--nope"]), 2, []),
        c("missing_plan_file", "PLAN path absent: IO error",
          argv("does-not-exist.md", "recheck_live.md", "decisions_ok.md", "fs_clean"), 2, []),
        c("missing_recheck_file", "RECHECK path absent: IO error",
          argv("post_plan.md", "nope-recheck.md", "decisions_ok.md", "fs_clean"), 2, []),
        c("missing_decisions_file", "DECISIONS path absent: IO error",
          argv("post_plan.md", "recheck_live.md", "nope-decisions.md", "fs_clean"), 2, []),
        c("not_utf8_input", "invalid UTF-8 bytes: exit 2, decode failure reported",
          argv("plan_not_utf8.bin", "recheck_live.md", "decisions_ok.md", "fs_clean"), 2, [],
          extra_out=["not valid UTF-8"]),
        c("access_err_plan_is_dir", "PLAN is a directory (EISDIR, not ENOENT)",
          argv(date="2026-12-17", extra=["--plan", str(FIX),
                                         "--recheck", str(FIX / "recheck_live.md"),
                                         "--decisions", str(FIX / "decisions_ok.md"),
                                         "--root", str(FIX / "fs_clean")]), 2, []),
        c("access_err_root_is_file", "ROOT is a regular file (ENOTDIR)",
          argv(date="2026-12-17", extra=["--plan", str(FIX / "post_plan.md"),
                                         "--recheck", str(FIX / "recheck_live.md"),
                                         "--decisions", str(FIX / "decisions_ok.md"),
                                         "--root", str(FIX / "seed.txt")]), 2, []),
        c("access_eacces_mock", "mock EACCES on duplicate path (unreadable, not absent)",
          argv(*post), 2, [], validator=DRIVER,
          extra_out=["ERROR cannot stat", "Permission denied"]),
        c("duplicates_present", "duplicate + copy dir still present: P1/P2/P8c fail",
          argv("post_plan.md", "recheck_amended.md", "decisions_ok.md", "fs_present"), 1,
          [P1_E6, P2, P8C]),
        c("dangling_symlink", "duplicate as dangling symlink: fail-closed present",
          argv("post_plan.md", "recheck_amended.md", "decisions_ok.md", None,
               extra=["--root", dangling_root()]), 1, [P1_E4, P8C]),
        c("altered_addendum", "one-word alteration inside the block fails byte-compare",
          argv("plan_altered_addendum.md", *post[1:]), 1, [P4B]),
        c("duplicate_addendum", "second copy of the block: uniqueness cascade fails",
          argv("plan_dup_addendum.md", *post[1:]), 1,
          [P4A, P4B, P4C, P4D] + P8A + [P8B, P9]),
        c("malformed_date", "2026-02-30 inside the block: invalid date + byte diff",
          argv("plan_malformed_date.md", *post[1:]), 1, [P4B, P4C, P4D]),
        c("stale_date", "valid but stale block date vs captured execution date",
          argv("post_plan.md", *post[1:], date="2026-12-18"), 1, [P4D]),
        c("misplaced_addendum", "block after the Blocked heading: placement fails",
          argv("plan_misplaced.md", *post[1:]), 1, [P9]),
        c("glued_no_trailer", "block glued to the heading: placement fails",
          argv("plan_glued.md", *post[1:]), 1, [P9]),
        c("p9_extra_blank_before", "extra blank between table and block: placement fails",
          argv("plan_extra_blank.md", *post[1:]), 1, [P9]),
        c("p9_intervening_content", "intervening line between table and block: placement fails",
          argv("plan_intervening.md", *post[1:]), 1, [P9]),
        c("fifth_d5_line", "extra D5 statement breaks frozen-line preservation",
          argv("plan_fifth_d5.md", *post[1:]), 1, [P5]),
        c("copies_remain_plan", "unqualified 'copies remain': P7a fail + P7b diagnostic",
          argv("plan_copies_remain.md", *post[1:]), 1, [P7A],
          extra_out=["DIAG P7b plan L"]),
        c("mapping_only_substring", "'mapping decision' substring cannot satisfy P6",
          argv("post_plan.md", "recheck_unrelated.md", "decisions_missing.md", "fs_clean"),
          1, [P6]),
        c("wrong_section_id", "exact amendment text outside recheck section 4: P6 fails",
          argv("post_plan.md", "recheck_wrong_section.md", "decisions_missing.md", "fs_clean"),
          1, [P6]),
        c("p6_negated_markers", "negated non-replacement prose in §4 must not pass",
          argv("post_plan.md", "recheck_negated.md", "decisions_missing.md", "fs_clean"),
          1, [P6]),
        c("p6_altered_replacement", "one-word change to the frozen §4 amendment fails",
          argv("post_plan.md", "recheck_altered_replacement.md", "decisions_missing.md",
               "fs_clean"), 1, [P6]),
        c("bytes_crlf_addendum", "CRLF bytes in the addendum block fail byte-compare",
          argv("plan_crlf_addendum.md", *post[1:]), 1, [P4B]),
        c("bytes_crlf_historical", "CRLF byte on a frozen historical line fails P5",
          argv("plan_crlf_historical.md", *post[1:]), 1, [P5]),
        c("bytes_mixed_endings", "mixed endings in block + historical line fail both",
          argv("plan_mixed_endings.md", *post[1:]), 1, [P4B, P5]),
        c("tampered_selfhash", "tampered frozen-hash constant refuses (exit 2)",
          argv(*post), 2, [], validator=tampered_validator()),
        c("version_flag", "--version prints version", ["--version"], 0, [],
          extra_out=["c4-validator 1.1.0-s39r2"]),
    ]


def main():
    pyver = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
    porcelain = git("status", "--porcelain").splitlines()
    bundle = {
        "suite": "p6-c4-validator-s39 rev2",
        "utc_start": now(), "utc_end": None,
        "root": git("rev-parse", "--show-toplevel").strip() or str(REPO),
        "branch": git("rev-parse", "--abbrev-ref", "HEAD").strip(),
        "head": git("rev-parse", "HEAD").strip(),
        "porcelain": porcelain,
        "staged": [l[3:] for l in porcelain if l[:2] not in ("??",) and l[0] != " "],
        "unstaged": [l[3:] for l in porcelain if l[:2] not in ("??",) and l[1] != " "],
        "untracked": [l[3:] for l in porcelain if l.startswith("??")],
        "python": (pyver.stdout + pyver.stderr).strip(),
        "validator": str(VALIDATOR),
        "validator_version": subprocess.run([sys.executable, str(VALIDATOR), "--version"],
                                            capture_output=True, text=True).stdout.strip(),
        "inputs": {}, "fs_evidence": fs_evidence(), "cases": [],
    }
    inputs = [VALIDATOR, HERE / "build_s39.py", HERE / "run_tests.py", DRIVER,
              HERE / "validator_template.py.tmpl",
              REPO / "plans/phase-plan.md", REPO / "plans/stale-claims-recheck.md",
              REPO / "decisions.md", REPO / "plans/phase6-c4-execution-checklist-fix-s24.md"]
    inputs += sorted(p for p in FIX.rglob("*") if p.is_file())
    for p in inputs:
        bundle["inputs"][str(pathlib.Path(p).resolve().relative_to(REPO))] = input_record(p)
    all_ok = True
    for case in cases():
        start = now()
        proc = subprocess.run([sys.executable, case["validator"]] + case["argv"],
                              capture_output=True, text=True, cwd=str(REPO), timeout=60)
        fails = [l[5:].strip().split("  ")[0] for l in proc.stdout.splitlines()
                 if l.startswith("FAIL ")]
        ok = (proc.returncode == case["expected_exit"]
              and sorted(fails) == sorted(case["expected_fails"])
              and all(tok in proc.stdout for tok in case["extra_out"]))
        all_ok = all_ok and ok
        bundle["cases"].append({
            "name": case["name"], "purpose": case["purpose"],
            "command": " ".join([sys.executable, case["validator"]] + case["argv"]),
            "cwd": str(REPO), "utc_start": start, "utc_end": now(),
            "expected_exit": case["expected_exit"], "expected_fails": case["expected_fails"],
            "actual_exit": proc.returncode, "actual_fails": fails,
            "stdout": proc.stdout, "stderr": proc.stderr,
            "verdict": "PASS" if ok else "MISMATCH",
        })
        print("%-28s exit=%d expected=%d verdict=%s" % (
            case["name"], proc.returncode, case["expected_exit"],
            "PASS" if ok else "MISMATCH"))
    bundle["utc_end"] = now()
    (HERE / "test-results-s39.json").write_text(json.dumps(bundle, indent=2) + "\n",
                                                encoding="utf-8")
    md = ["# C4 validator test results (s39, rev 2)", "",
          "- suite: %s" % bundle["suite"],
          "- UTC start/end: %s .. %s" % (bundle["utc_start"], bundle["utc_end"]),
          "- root: %s | branch: %s | HEAD: %s" % (bundle["root"], bundle["branch"], bundle["head"]),
          "- python: %s | validator: %s (sha256 %s)" % (
              bundle["python"], bundle["validator"],
              bundle["inputs"][str(VALIDATOR.relative_to(REPO))]["sha256"]),
          "- working tree: %d staged, %d unstaged, %d untracked entries (full `git status "
          "--porcelain` in JSON)" % (len(bundle["staged"]), len(bundle["unstaged"]),
                                     len(bundle["untracked"])),
          "- invalidation: any change to validator, fixture, input doc, authorization or",
          "  acceptance rule invalidates these results and requires a re-run (RC4 rule).", "",
          "| case | purpose | expected exit | actual exit | expected fails | actual fails | verdict |",
          "|---|---|---:|---:|---|---|---|"]
    for c in bundle["cases"]:
        md.append("| %s | %s | %d | %d | %d | %d | %s |" % (
            c["name"], c["purpose"], c["expected_exit"], c["actual_exit"],
            len(c["expected_fails"]), len(c["actual_fails"]), c["verdict"]))
    md += ["", "## Inputs (path / bytes / sha256)", "", "```"]
    for k, v in bundle["inputs"].items():
        md.append("%s  %d  %s" % (v["sha256"], v["bytes"], k))
    md += ["", "```", "", "## Filesystem absence/error evidence (lstat)", "", "```"]
    for k, v in bundle["fs_evidence"].items():
        md.append("%-12s  %s" % (v, k))
    md += ["```", "", "## Per-case command output", ""]
    for c in bundle["cases"]:
        md += ["### %s (%s, %s..%s)" % (c["name"], c["verdict"], c["utc_start"], c["utc_end"]),
               "", "````", "$ " + c["command"], "(cwd: %s)" % c["cwd"],
               "exit=%d" % c["actual_exit"], "--- stdout ---", c["stdout"] or "(empty)",
               "--- stderr ---", c["stderr"] or "(empty)", "````", ""]
    pathlib.Path(HERE / "test-results-s39.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("ALL-CASES:", "PASS" if all_ok else "FAIL")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
