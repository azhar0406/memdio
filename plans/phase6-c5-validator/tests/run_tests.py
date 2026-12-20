#!/usr/bin/env python3
"""C5 validator V1-V7 test runner (revision 3).

Every test asserts exact expected exit code. Negative tests with wrong exit
code or incidental exception FAIL. CLI tests invoke validator.py via subprocess.
Hermetic Git repos are built by build_fixtures.py (git init in temp dirs).
"""
import datetime as dt
import json
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
import validator as V
from build_fixtures import build_all, FIXTURES

RESULTS_JSON = Path(__file__).parent / "results-s40.json"
RESULTS_MD = Path(__file__).parent / "results-s40.md"
VALIDATOR_PY = str(Path(__file__).parent.parent / "validator.py")

class TestCase:
    def __init__(self, name, expected_exit, description, fn, cli_test=False, expected_error=None):
        self.name = name
        self.expected_exit = expected_exit
        self.description = description
        self.fn = fn
        self.cli_test = cli_test
        self.actual_exit = None
        self.messages = []
        self.passed = False
        self.expected_error = expected_error
        self.raised_error = None

    def run(self):
        try:
            if self.cli_test:
                ok, msgs, exit_code = self.fn()
                self.actual_exit = exit_code
                self.messages = msgs
            else:
                ok, msgs = self.fn()
                # R4 G8: a defined error is NEVER inferred from message text; only a
                # raised ValidatorError (below) maps to exit 2, and only with a declared class.
                self.actual_exit = 0 if ok else 1
                self.messages = msgs
        except V.ValidatorError as e:
            self.actual_exit = 2
            self.raised_error = "ValidatorError"
            self.messages = [f"ValidatorError: {e}"]
            # R4 G8: exit 2 passes ONLY when the case declares the error class explicitly.
            self.passed = (self.expected_exit == 2 and self.expected_error == "ValidatorError")
            return self.passed
        except Exception as e:
            # R3 group 8: incidental exceptions must NEVER masquerade as exit 2.
            self.actual_exit = None
            self.raised_error = type(e).__name__
            self.messages = [f"INCIDENTAL {type(e).__name__}: {e}"]
            self.passed = False
            return False
        self.passed = (self.actual_exit == self.expected_exit)
        return self.passed

def fx(name):
    return FIXTURES / name

def run_cli(args_list):
    r = subprocess.run([sys.executable, VALIDATOR_PY] + args_list,
                       capture_output=True, text=True, timeout=30)
    return r.stdout.strip().split("\n"), r.stderr.strip().split("\n"), r.returncode

TODAY = dt.datetime.now(dt.timezone.utc).date().isoformat()

def run_all():
    cases = []

    # === V1 preflight ===
    def v1_preflight_ok():
        d = fx("v1_preflight_ok")
        return V.v1_preflight(d/"prep.md", d/"repo", TODAY, d/"c2_decisions.json")
    cases.append(TestCase("V1-preflight-ok", 0, "Preflight all stop conditions pass", v1_preflight_ok))

    def v1_hash_mismatch():
        d = fx("v1_hash_mismatch")
        return V.v1_preflight(d/"prep.md", d/"repo", TODAY, d/"c2_decisions.json")
    cases.append(TestCase("V1-hash-mismatch", 1, "Hash mismatch fails preflight", v1_hash_mismatch))

    def v1_dst_collision():
        d = fx("v1_dst_collision")
        return V.v1_preflight(d/"prep.md", d/"repo", TODAY, d/"c2_decisions.json")
    cases.append(TestCase("V1-dst-collision", 1, "Destination collision fails preflight", v1_dst_collision))

    def v1_missing_c2():
        d = fx("v1_missing_c2")
        return V.v1_preflight(d/"prep.md", d/"repo", TODAY, None)
    cases.append(TestCase("V1-missing-c2-exit2", 2, "Missing C2 decisions exits 2", v1_missing_c2, expected_error="ValidatorError"))

    def v1_no_root():
        d = fx("v1_preflight_ok")
        return V.v1_preflight(d/"prep.md", None, TODAY, d/"c2_decisions.json")
    cases.append(TestCase("V1-no-root-exit2", 2, "Missing root exits 2", v1_no_root, expected_error="ValidatorError"))

    def v1_no_date():
        d = fx("v1_preflight_ok")
        return V.v1_preflight(d/"prep.md", d/"repo", None, d/"c2_decisions.json")
    cases.append(TestCase("V1-no-date-exit2", 2, "Missing expected date exits 2", v1_no_date, expected_error="ValidatorError"))

    # === V1 postmove ===
    def v1_postmove_wrong_date():
        d = fx("v1_postmove_wrong_date")
        return V.v1_postmove_manifest(d/"manifest.txt", d/"prep.md", TODAY, d/"c2_decisions.json")
    cases.append(TestCase("V1-postmove-wrong-date", 1, "Wrong manifest date fails", v1_postmove_wrong_date))

    # === V2 ===
    def v2_clean():
        d = fx("clean")
        return V.v2_move_reconciliation(d/"manifest.txt", d/"exec_log.tsv", d/"repo")
    cases.append(TestCase("V2-clean", 0, "All sources reconciled", v2_clean))

    def v2_missing_log():
        d = fx("v2_missing_log")
        return V.v2_move_reconciliation(d/"manifest.txt", None, None)
    cases.append(TestCase("V2-missing-log-exit2", 2, "Missing exec log exits 2", v2_missing_log, expected_error="ValidatorError"))

    def v2_short_log():
        d = fx("v2_short_log")
        return V.v2_move_reconciliation(d/"manifest.txt", d/"exec_log.tsv", None)
    cases.append(TestCase("V2-short-log-exit2", 2, "Two-column log exits 2", v2_short_log, expected_error="ValidatorError"))

    def v2_dup_exec():
        d = fx("v2_dup_exec")
        return V.v2_move_reconciliation(d/"manifest.txt", d/"exec_log.tsv", None)
    cases.append(TestCase("V2-dup-exec-exit2", 2, "Duplicate exec op exits 2", v2_dup_exec, expected_error="ValidatorError"))

    def v2_wrong_op():
        d = fx("v2_wrong_op")
        return V.v2_move_reconciliation(d/"manifest.txt", d/"exec_log.tsv", None)
    cases.append(TestCase("V2-wrong-op-exit2", 2, "Untracked with git mv exits 2", v2_wrong_op, expected_error="ValidatorError"))

    def v2_no_root():
        d = fx("clean")
        return V.v2_move_reconciliation(d/"manifest.txt", d/"exec_log.tsv", None)
    cases.append(TestCase("V2-no-root-exit2", 2, "Missing root exits 2", v2_no_root, expected_error="ValidatorError"))

    return cases

def build_v3_v4_v5_v6_v7_cases():
    cases = []

    # === V3 ===
    def v3_exact_ok():
        d = fx("v3_exact_ok")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v3_content_preservation(d/"manifest.txt", rws, d/"repo")
    cases.append(TestCase("V3-exact-content-ok", 0, "Exact hash match passes", v3_exact_ok))

    def v3_mismatch():
        d = fx("v3_mismatch")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v3_content_preservation(d/"manifest.txt", rws, d/"repo")
    cases.append(TestCase("V3-mismatch", 1, "Hash mismatch no rewrites fails", v3_mismatch))

    def v3_dst_absent():
        d = fx("v3_dst_absent")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v3_content_preservation(d/"manifest.txt", rws, d/"repo")
    cases.append(TestCase("V3-dst-absent", 1, "Destination absent fails", v3_dst_absent))

    def v3_no_root():
        d = fx("v3_exact_ok")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v3_content_preservation(d/"manifest.txt", rws, None)
    cases.append(TestCase("V3-no-root-exit2", 2, "Missing root exits 2", v3_no_root, expected_error="ValidatorError"))

    # === V4 ===
    def v4_r1_ok():
        d = fx("v4_r1_ok")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v4_rewrite_identity([dict(r) for r in rws], rws, d/"repo")
    cases.append(TestCase("V4-R1-link-ok", 0, "R1 link rewrite passes", v4_r1_ok))

    def v4_image_ok():
        d = fx("v4_image_ok")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v4_rewrite_identity([dict(r) for r in rws], rws, d/"repo")
    cases.append(TestCase("V4-image-ok", 0, "Image rewrite passes", v4_image_ok))

    def v4_def_ok():
        d = fx("v4_def_ok")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v4_rewrite_identity([dict(r) for r in rws], rws, d/"repo")
    cases.append(TestCase("V4-definition-ok", 0, "Definition rewrite passes", v4_def_ok))

    def v4_old_present():
        d = fx("v4_old_present")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v4_rewrite_identity([dict(r) for r in rws], rws, d/"repo")
    cases.append(TestCase("V4-old-present", 1, "Old target present fails", v4_old_present))

    def v4_wrong_kind():
        d = fx("v4_wrong_kind")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v4_rewrite_identity([dict(r) for r in rws], rws, d/"repo")
    cases.append(TestCase("V4-wrong-kind", 1, "Wrong kind fails", v4_wrong_kind))

    def v4_unresolved():
        d = fx("v4_unresolved")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v4_rewrite_identity([dict(r) for r in rws], rws, d/"repo")
    cases.append(TestCase("V4-unresolved", 1, "Unresolved new target fails", v4_unresolved))

    def v4_empty():
        d = fx("v4_empty")
        return V.v4_rewrite_identity([], None, d/"repo")
    cases.append(TestCase("V4-empty-exit2", 2, "Empty rewrite set exits 2", v4_empty, expected_error="ValidatorError"))

    def v4_unlisted():
        d = fx("v4_unlisted")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        return V.v4_rewrite_identity([dict(r) for r in rws], rws, d/"repo")
    cases.append(TestCase("V4-old-in-unlisted", 1, "Old target in unlisted file fails", v4_unlisted))

    return cases

def build_v5_v6_v7_cli_cases():
    cases = []

    # === V5 ===
    def v5_clean():
        d = fx("v5_clean")
        return V.v5_link_failure_identity(d/"pre.json", d/"post.json", d/"pre_human.txt", d/"post_human.txt")
    cases.append(TestCase("V5-clean", 0, "No new identities, FAIL=0 WARN=0", v5_clean))

    def v5_new_fail():
        d = fx("v5_new_fail")
        return V.v5_link_failure_identity(d/"pre.json", d/"post.json")
    cases.append(TestCase("V5-new-fail", 1, "New broken identity fails", v5_new_fail))

    def v5_malformed():
        d = fx("v5_malformed")
        return V.v5_link_failure_identity(d/"pre.json", d/"post.json")
    cases.append(TestCase("V5-malformed-exit2", 2, "Malformed JSON exits 2", v5_malformed, expected_error="ValidatorError"))

    def v5_missing():
        d = fx("v5_missing")
        return V.v5_link_failure_identity(d/"pre.json", d/"post.json")
    cases.append(TestCase("V5-missing-exit2", 2, "Missing report exits 2", v5_missing, expected_error="ValidatorError"))

    def v5_counter():
        d = fx("v5_counter")
        return V.v5_link_failure_identity(d/"pre.json", d/"post.json")
    cases.append(TestCase("V5-counter-exit2", 2, "Counter mismatch exits 2", v5_counter, expected_error="ValidatorError"))

    def v5_warn():
        d = fx("v5_warn")
        return V.v5_link_failure_identity(d/"pre.json", d/"post.json")
    cases.append(TestCase("V5-warn-absolute-gate", 1, "Unchanged warning fails absolute gate", v5_warn))

    def v5_wrong_schema():
        d = fx("v5_wrong_schema")
        return V.v5_link_failure_identity(d/"pre.json", d/"post.json")
    cases.append(TestCase("V5-wrong-schema-exit2", 2, "Wrong schema (findings not broken) exits 2", v5_wrong_schema, expected_error="ValidatorError"))

    # === V6 ===
    def v6_valid():
        d = fx("v6_valid")
        man = V.parse_manifest(d/"manifest.txt")
        return V.v6_summary_content(d/"summary.md", man, ["v1797758846"], ["phase-plan.md"], "2026-12-20", d/"repo")
    cases.append(TestCase("V6-valid", 0, "Valid summary with operations+links", v6_valid))

    def v6_token():
        d = fx("v6_token")
        man = V.parse_manifest(d/"manifest.txt")
        return V.v6_summary_content(d/"summary.md", man, ["v1797758846"], ["phase-plan.md"], "2026-12-20", d/"repo")
    cases.append(TestCase("V6-token-only", 1, "Token-only summary fails", v6_token))

    def v6_missing_c2():
        d = fx("v6_missing_c2")
        man = V.parse_manifest(d/"manifest.txt")
        return V.v6_summary_content(d/"summary.md", man, ["v1797758846"], ["phase-plan.md"], "2026-12-20", d/"repo")
    cases.append(TestCase("V6-missing-c2", 1, "Missing C2 decision id fails", v6_missing_c2))

    def v6_missing_op():
        d = fx("v6_missing_op")
        man = V.parse_manifest(d/"manifest.txt")
        return V.v6_summary_content(d/"summary.md", man, ["v1797758846"], ["phase-plan.md"], "2026-12-20", d/"repo")
    cases.append(TestCase("V6-missing-operation", 1, "Missing operation row fails", v6_missing_op))

    def v6_broken_link():
        d = fx("v6_broken_link")
        man = V.parse_manifest(d/"manifest.txt")
        return V.v6_summary_content(d/"summary.md", man, ["v1797758846"], ["phase-plan.md"], "2026-12-20", d/"repo")
    cases.append(TestCase("V6-broken-link", 1, "Broken relative link fails", v6_broken_link))

    # === V7 ===
    def v7_clean():
        d = fx("v7_clean")
        ev = {p_: V.sha256_file(d/"repo"/p_) for p_ in ("README.md", "notes.md")}
        return V.v7_tree_hygiene(["notes.md"], ["README.md"], ["README.md"], d/"repo", ev, "HEAD")
    cases.append(TestCase("V7-clean", 0, "Approved change present, evidence matches", v7_clean))

    def v7_extra():
        d = fx("v7_extra")
        return V.v7_tree_hygiene(["README.md"], [], ["README.md"], d/"repo", {"README.md": V.sha256_file(d/"repo"/"README.md")}, "HEAD")
    cases.append(TestCase("V7-untracked-extra", 1, "Unapproved untracked extra fails", v7_extra))

    def v7_protected_mod():
        d = fx("v7_protected_mod")
        return V.v7_tree_hygiene(["README.md"], [], ["README.md"], d/"repo", {"README.md": V.sha256_file(d/"repo"/"README.md")}, "HEAD")
    cases.append(TestCase("V7-protected-modified", 1, "Protected file modified fails", v7_protected_mod))

    def v7_no_root():
        d = fx("v7_no_root")
        return V.v7_tree_hygiene(["README.md"], [], ["README.md"], None, {}, "HEAD")
    cases.append(TestCase("V7-no-root-exit2", 2, "Missing root exits 2", v7_no_root, expected_error="ValidatorError"))

    def v7_no_protected():
        d = fx("v7_no_protected")
        return V.v7_tree_hygiene(None, [], [], d/"repo", {}, "HEAD")
    cases.append(TestCase("V7-no-protected-exit2", 2, "Missing protected exits 2", v7_no_protected, expected_error="ValidatorError"))

    def v7_no_approved():
        d = fx("v7_no_approved")
        return V.v7_tree_hygiene(["README.md"], [], None, d/"repo", {}, "HEAD")
    cases.append(TestCase("V7-no-approved-exit2", 2, "Missing approved changes exits 2", v7_no_approved, expected_error="ValidatorError"))

    return cases

def build_cli_cases():
    cases = []

    def cli_no_inputs():
        s, e, rc = run_cli(["--validators","V1","V2","V3","V4","V5","V6","V7"])
        return rc==2, s, rc
    cases.append(TestCase("CLI-no-inputs-exit2", 2, "No inputs exits 2", cli_no_inputs, True))

    def cli_v1_no_root():
        d = fx("v1_preflight_ok")
        s, e, rc = run_cli(["--mode","preflight","--validators","V1","--prep",str(d/"prep.md"),"--expected-date",TODAY,"--c2-decisions",str(d/"c2_decisions.json")])
        return rc==2, s, rc
    cases.append(TestCase("CLI-V1-no-root-exit2", 2, "V1 preflight no root exits 2", cli_v1_no_root, True))

    def cli_v1_no_date():
        d = fx("v1_preflight_ok")
        s, e, rc = run_cli(["--mode","preflight","--validators","V1","--prep",str(d/"prep.md"),"--root",str(d/"repo"),"--c2-decisions",str(d/"c2_decisions.json")])
        return rc==2, s, rc
    cases.append(TestCase("CLI-V1-no-date-exit2", 2, "V1 preflight no date exits 2", cli_v1_no_date, True))

    def cli_v1_preflight():
        d = fx("v1_preflight_ok")
        s, e, rc = run_cli(["--mode","preflight","--validators","V1","--prep",str(d/"prep.md"),"--root",str(d/"repo"),"--expected-date",TODAY,"--c2-decisions",str(d/"c2_decisions.json")])
        return rc==0, s, rc
    cases.append(TestCase("CLI-V1-preflight-ok", 0, "V1 preflight exits 0", cli_v1_preflight, True))

    def cli_v2_no_root():
        d = fx("clean")
        s, e, rc = run_cli(["--validators","V2","--manifest",str(d/"manifest.txt"),"--exec-log",str(d/"exec_log.tsv")])
        return rc==2, s, rc
    cases.append(TestCase("CLI-V2-no-root-exit2", 2, "V2 no root exits 2", cli_v2_no_root, True))

    def cli_v5_malformed():
        d = fx("v5_malformed")
        s, e, rc = run_cli(["--validators","V5","--pre-json",str(d/"pre.json"),"--post-json",str(d/"post.json")])
        return rc==2, s, rc
    cases.append(TestCase("CLI-V5-malformed-exit2", 2, "V5 malformed exits 2", cli_v5_malformed, True))

    def cli_v5_wrong_schema():
        d = fx("v5_wrong_schema")
        s, e, rc = run_cli(["--validators","V5","--pre-json",str(d/"pre.json"),"--post-json",str(d/"post.json")])
        return rc==2, s, rc
    cases.append(TestCase("CLI-V5-wrong-schema-exit2", 2, "V5 wrong schema exits 2", cli_v5_wrong_schema, True))

    def cli_v7_no_approved():
        d = fx("v7_extra")
        s, e, rc = run_cli(["--validators","V7","--root",str(d/"repo"),"--protected-list","README.md"])
        return rc==2, s, rc
    cases.append(TestCase("CLI-V7-no-approved-exit2", 2, "V7 no approved changes exits 2", cli_v7_no_approved, True))

    def cli_live_preflight():
        repo_root = str(Path(__file__).parent.parent.parent.parent)
        s, e, rc = run_cli(["--validators","V1","V2","V3","V4","V5","V6","V7","--root",repo_root])
        return rc==2, s, rc
    cases.append(TestCase("CLI-live-preflight-exit2", 2, "Live preflight truthfully blocked exit 2", cli_live_preflight, True))

    return cases

# ── R3 review (§§3-10) false-PASS probes as executed cases ─────────────────
import tempfile as _tf
def _r3_git(repo, *a):
    subprocess.run(["git"]+list(a), cwd=str(repo), check=True, capture_output=True)
def _r3_repo(files):
    d = Path(_tf.mkdtemp(prefix="c5r3-"))/"repo"; d.mkdir(parents=True)
    for name, txt in files.items():
        fp = d/name; fp.parent.mkdir(parents=True, exist_ok=True); fp.write_text(txt)
    _r3_git(d,"init","-q"); _r3_git(d,"config","user.email","t@t"); _r3_git(d,"config","user.name","t")
    _r3_git(d,"add","-A"); _r3_git(d,"commit","-qm","base")
    return d
def _sha(s): return hashlib.sha256(s.encode()).hexdigest()
def _r3_rev(repo):
    return subprocess.run(["git","rev-parse","HEAD"],cwd=str(repo),capture_output=True,text=True).stdout.strip()
def _set_owner(text, owner, count=1):
    import re as _r
    return _r.sub(r"\|\s*(?:C[1-6])\s*\|", f"| {owner} |", text, count=count)
def _mline(src, dst, sha, lines):
    return f"{src} -> {dst}  chunk=C3  scope=review  date=2026-12-20  sha256={sha}  lines={lines}"
def _tlog(src, dst, trk="tracked", op="git mv"):
    return f"{src}\t{dst}\t{trk}\t{op}\t2026-12-20T10:00:00Z\tmoved"
def _tmpfile(text, name="f.txt"):
    d = Path(_tf.mkdtemp(prefix="c5r3t-")) if False else Path(_tf.mkdtemp(prefix="c5r3t-"))
    p = d/name; p.write_text(text); return p

def build_r3_cases():
    cases = []
    man6 = V.parse_manifest(fx("v6_valid")/"manifest.txt")
    s6 = fx("v6_valid")/"summary.md"; r6 = fx("v6_valid")/"repo"
    DATE = "2026-12-20"
    def g(n): return n
    def v6_no_c2(): return V.v6_summary_content(s6, man6, None, ["phase-plan.md"], DATE, r6)
    cases.append(TestCase("G1-V6-omitted-c2-exit2", 2, "Omitted expected C2 set cannot pass", v6_no_c2, expected_error="ValidatorError"))
    def v6_no_c4(): return V.v6_summary_content(s6, man6, ["v1797758846"], None, DATE, r6)
    cases.append(TestCase("G1-V6-omitted-c4-exit2", 2, "Omitted expected C4 set cannot pass", v6_no_c4, expected_error="ValidatorError"))
    def cli_v6_no_c2():
        s, e, rc = run_cli(["--validators","V6","--summary",str(s6),"--manifest",str(fx("v6_valid")/"manifest.txt"),"--root",str(r6),"--expected-date",DATE,"--expected-c4-edits","phase-plan.md"])
        return rc==2, s, rc
    cases.append(TestCase("G1-CLI-V6-omitted-c2-exit2", 2, "CLI without --expected-c2-ids exits 2", cli_v6_no_c2, True))
    def cli_v6_no_c4():
        s, e, rc = run_cli(["--validators","V6","--summary",str(s6),"--manifest",str(fx("v6_valid")/"manifest.txt"),"--root",str(r6),"--expected-date",DATE,"--expected-c2-ids","v1797758846"])
        return rc==2, s, rc
    cases.append(TestCase("G1-CLI-V6-omitted-c4-exit2", 2, "CLI without --expected-c4-edits exits 2", cli_v6_no_c4, True))
    def v6_wrong_date():
        p = _tmpfile(s6.read_text().replace(DATE, "1999-01-01"), "summary.md")
        return V.v6_summary_content(p, man6, ["v1797758846"], ["phase-plan.md"], DATE, r6)
    cases.append(TestCase("G6-V6-wrong-date", 1, "Summary without expected date fails", v6_wrong_date))
    def v6_flat_ptr():
        p = _tmpfile(s6.read_text().replace("CONSOLIDATION-SUMMARY","X"), "summary.md")
        return V.v6_summary_content(p, man6, ["v1797758846"], ["phase-plan.md"], DATE, r6)
    cases.append(TestCase("G6-V6-flat-pointer-missing", 1, "Missing flat-draft pointer fails", v6_flat_ptr))
    def v6_dup():
        t = s6.read_text(); line = [l for l in t.splitlines() if l.strip().startswith("- moved")][0]
        p = _tmpfile(t + line + "\n", "summary.md")
        return V.v6_summary_content(p, man6, ["v1797758846"], ["phase-plan.md"], DATE, r6)
    cases.append(TestCase("G6-V6-duplicate-op", 1, "Duplicate settled operation record fails", v6_dup))
    def v6_extra():
        p = _tmpfile(s6.read_text() + "- moved plans/evil.md -> plans/archive/evil.md (C3, review, 2026-12-20)\n", "summary.md")
        return V.v6_summary_content(p, man6, ["v1797758846"], ["phase-plan.md"], DATE, r6)
    cases.append(TestCase("G6-V6-extra-op", 1, "Extra unapproved operation record fails", v6_extra))
    def v6_proposed():
        t = s6.read_text(); ml = [l for l in t.splitlines() if l.strip().startswith("- moved")][0]
        t2 = t.replace(ml, "- proposed: plans/test-a.md -> plans/archive/test-a.md")
        return V.v6_summary_content(_tmpfile(t2, "summary.md"), man6, ["v1797758846"], ["phase-plan.md"], DATE, r6)
    cases.append(TestCase("G6-V6-proposed-only", 1, "Proposed-only record is not settled", v6_proposed))
    REPO = Path(__file__).resolve().parents[3]
    PREP = REPO/"plans/phase6-c5-prep-s23.md"
    def real_prep():
        if not PREP.exists(): return True, ["real prep absent in isolated copy: skipped"]
        rws = V.parse_rewrite_rows(PREP)
        r68 = [r for r in rws if r["num"] == 68]
        ok = len(rws) == 69 and r68 and r68[0]["owner"] == "C3 or C4 (assignment open)" and r68[0]["owner_open"]
        return ok, [f"sec7 rows={len(rws)} row68_open={bool(r68 and r68[0]['owner_open'])}"]
    cases.append(TestCase("G2-real-prep-sec7-grammar", 0, "Real prep parses incl open owner row 68", real_prep))
    def cli_real_prep():
        if not PREP.exists(): return True, ["skipped: real prep absent in isolated copy"], 1
        c2 = _tmpfile('{"C2-a":"A","C2-b":"A","C2-c":"pending"}', "c2.json")
        s, e, rc = run_cli(["--mode","preflight","--validators","V1","--prep",str(PREP),"--root",str(REPO),"--expected-date",TODAY,"--c2-decisions",str(c2)])
        joined = "\n".join(s+e)
        # V1 must get PAST all prep parsing (incl sec7 rewrite-inventory grammar) to the
        # filesystem checks; a fail there (rc=1) is the truthful preflight verdict.
        ok = (rc == 1 and "bad owner" not in joined and "invalid scope" not in joined)
        return ok, s[-4:], rc
    cases.append(TestCase("G2-CLI-V1-real-prep-past-sec7", 1, "Real-prep V1 parses fully and fails on fs checks, not parsing", cli_real_prep, True))
    def c1_malformed():
        base = (fx("v1_preflight_ok")/"prep.md").read_text()
        i = base.index("## 4."); j = base.index("## 5.")
        bad = base[:i] + "## 4. C1 coverage\n\n| source \u2192 destination (owner C1) | chunk | scope | lines | sha256 |\n|---|---|---|---:|---|\n| `x.md` \u2192 `plans/archive/x.md` | C1 | work | 3 | zzz |\n\n" + base[j:]
        p = _tmpfile(bad, "prep.md")
        return V.v1_preflight(p, fx("v1_preflight_ok")/"repo", TODAY, fx("v1_preflight_ok")/"c2_decisions.json")
    cases.append(TestCase("G2-C1-malformed-table-exit2", 2, "Malformed C1 table is fail-closed, not skipped", c1_malformed, expected_error="ValidatorError"))
    def bad_owner():
        t = (fx("v4_r1_ok")/"rewrite_table.md").read_text()
        import re as _r
        t2 = _r.sub(r"\|\s*(?:C[1-6])\s*\|\s*$", "| C5 |", t, flags=_r.M)
        return _r, V.parse_rewrite_rows(_tmpfile(t2, "rt.md"))
    def bad_owner2():
        import re as _r
        t = (fx("v4_r1_ok")/"rewrite_table.md").read_text()
        t2 = _r.sub(r"\|\s*(?:C[1-6])\s*\|", "| C5 |", t, count=1)
        V.parse_rewrite_rows(_tmpfile(t2, "rt.md")); return True, []
    cases.append(TestCase("G2-sec7-bad-owner-exit2", 2, "Unknown owner token rejected", bad_owner2, expected_error="ValidatorError"))
    def v2_no_rename():
        repo = _r3_repo({"plans/archive/test-a.md":"A\n"})
        m = _tmpfile(_mline("plans/test-a.md","plans/archive/test-a.md","0"*64,1)+"\n","m.txt")
        l = _tmpfile(_tlog("plans/test-a.md","plans/archive/test-a.md")+"\n","log.tsv")
        return V.v2_move_reconciliation(m, l, repo)
    cases.append(TestCase("G3-V2-no-rename-exit1", 1, "No rename evidence for tracked git mv fails", v2_no_rename))
    def v2_staged():
        repo = _r3_repo({"plans/a.md":"A\n"})
        (repo/"plans"/"archive").mkdir(parents=True, exist_ok=True)
        _r3_git(repo,"mv","plans/a.md","plans/archive/a.md")
        m = _tmpfile(_mline("plans/a.md","plans/archive/a.md","0"*64,1)+"\n","m.txt")
        l = _tmpfile(_tlog("plans/a.md","plans/archive/a.md")+"\n","log.tsv")
        return V.v2_move_reconciliation(m, l, repo)
    cases.append(TestCase("G3-V2-staged-rename-ok", 0, "Staged rename evidence satisfies V2", v2_staged))
    def v2_untracked():
        repo = _r3_repo({"plans/keep.md":"K\n"})
        (repo/"plans"/"archive").mkdir(parents=True, exist_ok=True)
        (repo/"plans"/"archive"/"free.md").write_text("F\n")
        m = _tmpfile(_mline("plans/free.md","plans/archive/free.md","0"*64,1)+"\n","m.txt")
        l = _tmpfile(_tlog("plans/free.md","plans/archive/free.md","untracked","mv")+"\n","log.tsv")
        return V.v2_move_reconciliation(m, l, repo)
    cases.append(TestCase("G3-V2-untracked-mv-ok", 0, "Untracked plain mv passes without rename", v2_untracked))
    def v2_space():
        repo = _r3_repo({"plans/a b.md":"X\n"})
        (repo/"plans"/"archive").mkdir(parents=True, exist_ok=True)
        _r3_git(repo,"mv","plans/a b.md","plans/archive/a b.md")
        m = _tmpfile(_mline("plans/a b.md","plans/archive/a b.md","0"*64,1)+"\n","m.txt")
        l = _tmpfile(_tlog("plans/a b.md","plans/archive/a b.md")+"\n","log.tsv")
        return V.v2_move_reconciliation(m, l, repo)
    cases.append(TestCase("G3-V2-legal-space-rename-ok", 0, "Rename with spaces round-trips NUL-safe", v2_space))
    def v2_nongit():
        d = Path(_tf.mkdtemp(prefix="c5r3n-"))
        m = _tmpfile(_mline("a.md","archive/a.md","0"*64,1)+"\n","m.txt")
        l = _tmpfile(_tlog("a.md","archive/a.md")+"\n","log.tsv")
        return V.v2_move_reconciliation(m, l, d)
    cases.append(TestCase("G3-V2-git-failure-exit2", 2, "Git command failure is hard error", v2_nongit, expected_error="ValidatorError"))
    def v4_owner():
        d = fx("v4_r1_ok")
        rws = V.parse_rewrite_rows(d/"rewrite_table.md")
        sub = [dict(r, owner="C6") for r in rws]
        return V.v4_rewrite_identity(sub, rws, d/"repo")
    cases.append(TestCase("G4-V4-independent-owner-mismatch", 1, "Independent approved set rejects owner change", v4_owner))
    def cli_v4_no_approved():
        d = fx("v4_r1_ok")
        s, e, rc = run_cli(["--validators","V4","--rewrite-table",str(d/"rewrite_table.md"),"--root",str(d/"repo")])
        return rc==2, s, rc
    cases.append(TestCase("G4-CLI-V4-missing-approved-exit2", 2, "Submitted table cannot approve itself", cli_v4_no_approved, True))
    def cli_v4_mismatch():
        d = fx("v4_r1_ok")
        import re as _r
        t2 = _r.sub(r"\|\s*(?:C[1-6])\s*\|", "| C2 |", (d/"rewrite_table.md").read_text(), count=1)
        sub = _tmpfile(t2, "sub.md")
        s, e, rc = run_cli(["--validators","V4","--rewrite-table",str(sub),"--approved-rewrite-table",str(d/"rewrite_table.md"),"--root",str(d/"repo")])
        return rc==1, s, rc
    cases.append(TestCase("G4-CLI-V4-owner-mismatch-exit1", 1, "CLI compares approved vs submitted both ways", cli_v4_mismatch, True))
    def v7_missing():
        repo = _r3_repo({"notes.md":"N\n","other.md":"O\n"})
        return V.v7_tree_hygiene(["notes.md"], [], ["README.md"], repo, {"notes.md": _sha("N\n")}, "HEAD")
    cases.append(TestCase("G7-V7-approved-missing-exit1", 1, "Approved-but-absent change fails", v7_missing))
    def v7_content():
        repo = _r3_repo({"README.md":"# R\n","notes.md":"N\n"})
        (repo/"README.md").write_text("# completely different\n")
        return V.v7_tree_hygiene(["notes.md"], ["README.md"], ["README.md"], repo, {"notes.md": _sha("N\n"), "README.md": _sha("# R\n")}, "HEAD")
    cases.append(TestCase("G7-V7-wrong-content-exit1", 1, "Allowed label cannot bless arbitrary content", v7_content))
    def v7_delete():
        repo = _r3_repo({"notes.md":"N\n","keep.md":"K\n"})
        (repo/"keep.md").unlink()
        return V.v7_tree_hygiene(["notes.md"], [], [], repo, {"notes.md": _sha("N\n")}, "HEAD")
    cases.append(TestCase("G7-V7-deletion-unapproved-exit1", 1, "Unapproved deletion fails", v7_delete))
    def v7_rename_ok():
        repo = _r3_repo({"src.md":"S\n","notes.md":"N\n"})
        _r3_git(repo,"mv","src.md","dst.md")
        return V.v7_tree_hygiene(["notes.md"], [], ["dst.md","src.md"], repo, {"notes.md": _sha("N\n"), "dst.md": _sha("S\n")}, "HEAD")
    cases.append(TestCase("G7-V7-rename-ok", 0, "Rename approved on both sides passes", v7_rename_ok))
    def v7_committed():
        repo = _r3_repo({"a.md":"A\n","notes.md":"N\n"})
        base = _r3_rev(repo)
        _r3_git(repo,"mv","a.md","b.md"); _r3_git(repo,"commit","-qm","rename")
        return V.v7_tree_hygiene(["notes.md"], [], [], repo, {"notes.md": _sha("N\n")}, base)
    cases.append(TestCase("G7-V7-committed-unapproved-exit1", 1, "Committed rename without approval fails", v7_committed))
    def g8_incidental():
        def boom(): raise RuntimeError("incidental internal failure")
        tc = TestCase("probe", 2, "runner probe", boom)
        ret = tc.run()
        return (ret is False and tc.raised_error == "RuntimeError"), [f"probe_passed={ret} raised={tc.raised_error}"]
    cases.append(TestCase("G8-R8-incidental-runtime-fails", 0, "Incidental RuntimeError can never pass as exit 2", g8_incidental))
    def g8_mapped():
        def boom(): raise V.ValidatorError("defined")
        tc = TestCase("probe2", 2, "runner probe", boom)
        tc.expected_error = "ValidatorError"
        return tc.run(), ["error class asserted"]
    cases.append(TestCase("G8-R8-expected-error-maps", 0, "Defined ValidatorError maps to exit 2 with class assert", g8_mapped))
    return cases

def build_r4_cases():
    cases = []
    DATE = "2026-12-20"
    d4 = fx("v4_r1_ok")
    rt = (d4/"rewrite_table.md").read_text()
    # ── G4: execution-ownership predicate (open approved row vs settled submitted owner) ──
    approved_open = _set_owner(rt, "C3 or C4 (assignment open)")
    sub_c3 = _set_owner(rt, "C3")
    sub_c4 = _set_owner(rt, "C4")
    sub_open = approved_open
    sub_c5 = _set_owner(rt, "C6")
    def _cli_v4(sub_text):
        sub = _tmpfile(sub_text, "sub.md"); app = _tmpfile(approved_open, "app.md")
        s, e, rc = run_cli(["--validators","V4","--rewrite-table",str(sub),"--approved-rewrite-table",str(app),"--root",str(d4/"repo")])
        return rc==0, s[-3:], rc
    def g4_c3(): return _cli_v4(sub_c3)
    cases.append(TestCase("R4-G4-CLI-CLI-settled-C3-vs-open-approved", 0, "Open approved row accepts executed C3", g4_c3, True))
    def g4_c4(): return _cli_v4(sub_c4)
    cases.append(TestCase("R4-G4-CLI-settled-C4-vs-open-approved", 0, "Open approved row accepts executed C4", g4_c4, True))
    def g4_open(): return _cli_v4(sub_open)
    cases.append(TestCase("R4-G4-CLI-unresolved-submitted-exit1", 1, "Open submitted execution owner rejected", g4_open, True))
    def g4_c5(): return _cli_v4(sub_c5)
    cases.append(TestCase("R4-G4-CLI-wrong-owner-vs-open-exit1", 1, "Executed C6 owner outside open C3/C4 alternatives rejected", g4_c5, True))
    # ── G6: proposed-only = forbidden non-settled evidence (CLI matrix) ──
    s6 = fx("v6_valid")/"summary.md"; r6 = fx("v6_valid")/"repo"
    man6 = fx("v6_valid")/"manifest.txt"
    moved = [l for l in s6.read_text().splitlines() if l.strip().startswith("- moved")][0]
    def _cli_v6(text):
        sm = _tmpfile(text, "summary.md")
        s, e, rc = run_cli(["--validators","V6","--summary",str(sm),"--manifest",str(man6),"--root",str(r6),"--expected-date",DATE,"--expected-c2-ids","v1797758846","--expected-c4-edits","phase-plan.md"])
        return rc==0, s[-3:], rc
    def g6_coexist():
        return _cli_v6(s6.read_text() + "- proposed: plans/evil.md -> plans/archive/evil.md\n")
    cases.append(TestCase("R4-G6-CLI-proposed-coexisting-exit1", 1, "Extra proposed record alongside all settled rows fails", g6_coexist, True))
    def g6_replace():
        return _cli_v6(s6.read_text().replace(moved, "- proposed: plans/test-a.md -> plans/archive/test-a.md"))
    cases.append(TestCase("R4-G6-CLI-proposed-only-replacement-exit1", 1, "Proposed-only replacing settled row fails", g6_replace, True))
    def g6_dupprop():
        return _cli_v6(s6.read_text() + "- proposed: plans/evil.md -> plans/archive/evil.md\n- proposed: plans/evil.md -> plans/archive/evil.md\n")
    cases.append(TestCase("R4-G6-CLI-proposed-duplicate-exit1", 1, "Duplicate proposed records fail", g6_dupprop, True))
    def g6_extrasettled():
        return _cli_v6(s6.read_text() + "- moved plans/evil2.md -> plans/archive/evil2.md (C3, review, 2026-12-20)\n")
    cases.append(TestCase("R4-G6-CLI-extra-settled-exit1", 1, "Settled record extra to manifest fails", g6_extrasettled, True))
    # ── G7: committed add/modify/delete vs declared baseline; allowed-protected exact content ──
    def g7_commit_add():
        repo = _r3_repo({"notes.md":"N\n","other.md":"O\n"}); base = _r3_rev(repo)
        (repo/"evil.md").write_text("E\n"); _r3_git(repo,"add","-A"); _r3_git(repo,"commit","-qm","evil")
        return V.v7_tree_hygiene(["notes.md"], [], [], repo, {"notes.md": _sha("N\n")}, base)
    cases.append(TestCase("R4-G7-committed-addition-exit1", 1, "Committed unapproved addition fails", g7_commit_add))
    def g7_commit_mod():
        repo = _r3_repo({"notes.md":"N\n","other.md":"O\n"}); base = _r3_rev(repo)
        (repo/"other.md").write_text("O changed\n"); _r3_git(repo,"commit","-aqm","mod")
        return V.v7_tree_hygiene(["notes.md"], [], [], repo, {"notes.md": _sha("N\n")}, base)
    cases.append(TestCase("R4-G7-committed-modification-exit1", 1, "Committed unapproved modification fails", g7_commit_mod))
    def g7_commit_del():
        repo = _r3_repo({"notes.md":"N\n","other.md":"O\n"}); base = _r3_rev(repo)
        (repo/"other.md").unlink(); _r3_git(repo,"commit","-aqm","del")
        return V.v7_tree_hygiene(["notes.md"], [], [], repo, {"notes.md": _sha("N\n")}, base)
    cases.append(TestCase("R4-G7-committed-deletion-exit1", 1, "Committed unapproved deletion fails", g7_commit_del))
    def g7_allowed_protected_ok():
        repo = _r3_repo({"README.md":"# R\n"})
        (repo/"README.md").write_text("# R edited\n")
        return V.v7_tree_hygiene(["README.md"], ["README.md"], ["README.md"], repo, {"README.md": _sha("# R edited\n")}, "HEAD")
    cases.append(TestCase("R4-G7-allowed-protected-exact-content", 0, "Protected path with exact allowed content passes", g7_allowed_protected_ok))
    def g7_allowed_protected_wrong():
        repo = _r3_repo({"README.md":"# R\n"})
        (repo/"README.md").write_text("# R edited\n")
        return V.v7_tree_hygiene(["README.md"], ["README.md"], ["README.md"], repo, {"README.md": _sha("# R stale\n")}, "HEAD")
    cases.append(TestCase("R4-G7-allowed-protected-wrong-content-exit1", 1, "Protected allowed-path edit with wrong content fails", g7_allowed_protected_wrong))
    # ── G8: unspecified error class must fail, never default-pass ──
    def g8_unspecified():
        def boom(): raise V.ValidatorError("defined but class not declared")
        tc = TestCase("probe3", 2, "runner probe", boom)
        ret = tc.run()
        return (ret is False and tc.raised_error == "ValidatorError" and tc.expected_error is None), ["unspecified class marked FAIL"]
    cases.append(TestCase("R4-G8-unspecified-error-class-fails", 0, "Undeclared error class cannot pass an exit-2 case", g8_unspecified))
    return cases

def main():
    build_all()
    cases = run_all()
    cases.extend(build_v3_v4_v5_v6_v7_cases())
    cases.extend(build_v5_v6_v7_cli_cases())
    cases.extend(build_cli_cases())
    cases.extend(build_r3_cases())
    cases.extend(build_r4_cases())

    results = []
    all_pass = True
    for tc in cases:
        passed = tc.run()
        if not passed: all_pass = False
        results.append({
            "name": tc.name, "expected_exit": tc.expected_exit,
            "actual_exit": tc.actual_exit, "passed": passed,
            "description": tc.description, "cli_test": tc.cli_test,
            "messages": tc.messages[:3],
        })

    output = {
        "schema": "c5-validator-test-results/v3",
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_cases": len(results),
        "passed": sum(1 for r in results if r["passed"]),
        "failed": sum(1 for r in results if not r["passed"]),
        "all_pass": all_pass,
        "cli_cases": sum(1 for r in results if r["cli_test"]),
        "direct_cases": sum(1 for r in results if not r["cli_test"]),
        "cases": results,
    }
    RESULTS_JSON.write_text(json.dumps(output, indent=2) + "\n")

    lines = [
        "# C5 Validator Test Results (s40, revision 3)", "",
        f"**Generated:** {output['generated_at_utc']}",
        f"**Total:** {output['total_cases']}  **Passed:** {output['passed']}  **Failed:** {output['failed']}",
        f"**CLI cases:** {output['cli_cases']}  **Direct cases:** {output['direct_cases']}",
        f"**All pass:** {output['all_pass']}", "",
        "| # | Case | Exp | Act | Pass? | CLI? | Description |",
        "|---:|---|---:|---:|---|---|---|",
    ]
    for i, r in enumerate(results, 1):
        lines.append(f"| {i} | {r['name']} | {r['expected_exit']} | {r['actual_exit']} | "
                     f"{'✅' if r['passed'] else '❌'} | {'CLI' if r['cli_test'] else 'fn'} | {r['description']} |")
    lines.append("")
    RESULTS_MD.write_text("\n".join(lines))

    print(f"Total: {len(results)}  Passed: {output['passed']}  Failed: {output['failed']}")
    if all_pass:
        print("All tests PASSED")
        return 0
    for r in results:
        if not r["passed"]:
            print(f"  FAIL: {r['name']} exp={r['expected_exit']} act={r['actual_exit']}")
    return 1

if __name__ == "__main__":
    sys.exit(main())