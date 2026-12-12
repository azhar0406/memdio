#!/usr/bin/env python3
"""Tests for results_to_claims.py (Phase 4 claims policing).

Covers the refusal rules from plans/phase4-repeat-protocol.md section 9:
  - n < 5 refusal
  - UNSTABLE refusal
  - semantic proxy=True refusal
  - D-007 scope B: semantic >=1.3x must be explicitly WITHDRAWN
  - missing wheel SHA256
  - missing / malformed input files (exit 3)
  - --check mode catching bare numeric timing statements
  - determinism
"""
import sys
import json
import hashlib
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import results_to_claims as rtc

SCRIPT = HERE / "results_to_claims.py"


# ---------------------------------------------------------------------------
# Fixture builder
# ---------------------------------------------------------------------------

def _doc(n=5, stable=True, proxy=False, e3="B",
         sem_claim_status="WITHDRAWN_SCOPE_B",
         sem_block_status="NOT_MEASURED_SCOPE_B",
         round_files=None, scope_claims=True, wheel=None,
         speedup=0.978, speedup_n=5):
    rf = round_files if round_files is not None else [
        "postfix-timing-mac-long-r%02d.json" % i for i in range(1, 6)]
    if n < 6:
        rf = rf[:n]
    wl = {
        "round_files": rf, "rounds_valid": n, "claim_eligible": n >= 5,
        "codec": {
            "python": {"n": n, "median_ms": 3.133, "iqr": [3.089, 3.153],
                       "total_ops": 20},
            "rust": {"n": n, "median_ms": 3.208, "iqr": [3.192, 3.214],
                     "available": True, "total_ops": 20},
            "speedup_median": speedup,
            "speedup_per_round": [speedup] * speedup_n,
            "stability": {"status": ("UNSTABLE" if not stable else "STABLE")},
        },
        "semantic": {
            "python": {"n": n, "median_ms": 14.977, "proxy": proxy},
            "rust": {"measured": False},
            "status": sem_block_status,
        },
    }
    doc = {
        "schema": "postfix-parity-v1",
        "host_alias": "mac",
        "status": "COMPLETE",
        "scope": {"e3_contract": e3,
                  "semantic_claim_status": sem_claim_status,
                  "scope_decision_ref": "decisions.md sD-007"},
        "environment": {
            "wheel_sha256": wheel if wheel is not None
            else {"memdio_rs": "a" * 64, "memdio": "b" * 64}
        },
    }
    if scope_claims and e3 == "B":
        doc["claims"] = [
            {"id": "codec_speedup", "text": "descriptive only"},
            {"id": "semantic_1_3x", "text": "withdrawn (D-007, E3=B)"},
        ]
    else:
        doc["claims"] = []
    doc["workloads"] = {"long": wl}
    return doc


def _bundle(tmp_path, doc, with_manifest=True):
    d = tmp_path / "results"
    d.mkdir(exist_ok=True)
    p = d / "postfix-parity-mac.json"
    p.write_text(json.dumps(doc), encoding="utf-8")
    (d / "postfix-parity-summary.md").write_text(
        "# parity summary\n\n## Header\n- host=mac\n\n## Results\n"
        "| wl | backend | n | median ms | IQR |\n"
        "|---|---|---|---|---|\n"
        "| long | codec python | 5 | 3.133 | [3.089, 3.153] |\n")
    if with_manifest:
        sha = hashlib.sha256(p.read_bytes()).hexdigest()
        (d / "postfix-MANIFEST.txt").write_text(
            sha + "  100  results/postfix-parity-mac.json  mac  long  "
            "summary  2026-12-12T12:03:00Z\n", encoding="utf-8")
    return {"dir": d, "json": p}


def _run_cli(results_dir, *extra):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--results-dir", str(results_dir)]
        + list(extra),
        capture_output=True, text=True)


# ---------------------------------------------------------------------------
# Refusal: n < 5
# ---------------------------------------------------------------------------

def test_refusal_n_below_5():
    claims, refusals = rtc.extract_claims(
        _doc(n=4), "mac", Path("x.json"), "sha", "")
    # n<5 applies to timing claims; a WITHDRAWN semantic note (value is not a
    # numeric conclusion) may still be emitted, so exclude non-timing metrics.
    assert not any(c.metric.startswith("codec-") for c in claims)
    assert any("n=4" in r.reason for r in refusals)
    assert any(r.metric.startswith("codec-") for r in refusals)


def test_n_exactly_5_accepted():
    claims, refusals = rtc.extract_claims(
        _doc(n=5), "mac", Path("x.json"), "sha", "")
    assert claims, "n=5 must be accepted (>= MIN_ROUNDS)"
    assert not any("n=" in r.reason and "< 5" in r.reason for r in refusals)


# ---------------------------------------------------------------------------
# Refusal: UNSTABLE
# ---------------------------------------------------------------------------

def test_refusal_unstable_speedup():
    claims, refusals = rtc.extract_claims(
        _doc(stable=False), "mac", Path("x.json"), "sha", "")
    # The median claims are emitted but the speedup claim is refused.
    assert not any(c.metric == "codec-speedup" for c in claims)
    assert any(r.metric == "codec-speedup"
               and "UNSTABLE" in r.reason for r in refusals)


def test_stable_speedup_emitted():
    claims, refusals = rtc.extract_claims(
        _doc(stable=True), "mac", Path("x.json"), "sha", "")
    assert any(c.metric == "codec-speedup" for c in claims)


# ---------------------------------------------------------------------------
# Refusal: no per-round samples (empty round_files)
# ---------------------------------------------------------------------------

def test_refusal_no_per_round_samples():
    d = _doc(n=5, round_files=[])
    claims, refusals = rtc.extract_claims(
        d, "mac", Path("x.json"), "sha", "")
    assert not any(c.metric.startswith("codec-") for c in claims)
    assert any("round_files" in r.reason for r in refusals)


def test_per_round_samples_present_accepted():
    claims, refusals = rtc.extract_claims(
        _doc(round_files=["r%02d.json" % i for i in range(1, 8)]),
        "mac", Path("x.json"), "sha", "")
    assert any(c.metric.startswith("codec-") for c in claims)


# ---------------------------------------------------------------------------
# Refusal / statement: semantic proxy=True
# ---------------------------------------------------------------------------

def test_refusal_proxy_semantic():
    claims, refusals = rtc.extract_claims(
        _doc(proxy=True), "mac", Path("x.json"), "sha", "")
    assert not any(c.metric.startswith("semantic") for c in claims)
    assert any(r.metric == "semantic" and "proxy" in r.reason
               for r in refusals)


def test_non_proxy_emit_semantic_note():
    # Real-data shape: scope.semantic_claim_status == "WITHDRAWN_SCOPE_B" and
    # semantic.status == "NOT_MEASURED_SCOPE_B" are distinct fields.  The
    # semantic WITHDRAWN note fires from the block status, not the scope status.
    claims, refusals = rtc.extract_claims(
        _doc(proxy=False), "mac", Path("x.json"), "sha", "")
    assert any("semantic" in c.metric.lower() for c in claims)
    assert any("WITHDRAWN" in c.value for c in claims
               if "semantic" in c.metric.lower())


# ---------------------------------------------------------------------------
# D-007 scope B: 1.3x must be explicitly WITHDRAWN
# ---------------------------------------------------------------------------

def test_refusal_13x_not_withdrawn_scope():
    claims, refusals = rtc.extract_claims(
        _doc(e3="B", sem_claim_status="ASSERTABLE_SCOPE_A", scope_claims=False),
        "mac", Path("x.json"), "sha", "")
    assert any("semantic" in r.metric and "WITHDRAWN" in r.reason
               for r in refusals)


def test_refusal_13x_missing_claims_entry():
    claims, refusals = rtc.extract_claims(
        _doc(e3="B", sem_claim_status="WITHDRAWN_SCOPE_B", scope_claims=False),
        "mac", Path("x.json"), "sha", "")
    assert any("semantic_1_3x" in r.reason for r in refusals)


def test_13x_stated_and_withdrawn_accepted():
    claims, refusals = rtc.extract_claims(
        _doc(e3="B", sem_claim_status="WITHDRAWN_SCOPE_B", scope_claims=True),
        "mac", Path("x.json"), "sha", "")
    assert not any("1.3x" in r.metric and "WITHDRAWN" in r.reason
                   for r in refusals)


# ---------------------------------------------------------------------------
# Missing wheel SHA256
# ---------------------------------------------------------------------------

def test_refusal_missing_wheel_hash():
    claims, refusals = rtc.extract_claims(
        _doc(wheel={"memdio_rs": "zzz"}),  # non-hex -> treated as missing
        "mac", Path("x.json"), "sha", "")
    assert claims == []
    assert any("wheel" in r.reason for r in refusals)


# ---------------------------------------------------------------------------
# Input errors (exit 3)
# ---------------------------------------------------------------------------

def test_missing_results_dir(tmp_path):
    r = _run_cli(tmp_path / "does-not-exist")
    assert r.returncode == rtc.EXIT_INPUT
    assert "not a directory" in r.stderr


def test_missing_summary_md(tmp_path):
    d = tmp_path / "results"
    d.mkdir()
    p = d / "postfix-parity-mac.json"
    p.write_text(json.dumps(_doc()), encoding="utf-8")
    r = _run_cli(d)
    assert r.returncode == rtc.EXIT_INPUT
    assert "postfix-parity-summary.md" in r.stderr


def test_malformed_json(tmp_path):
    d = tmp_path / "results"
    d.mkdir()
    (d / "postfix-parity-mac.json").write_text("{not json", encoding="utf-8")
    (d / "postfix-parity-summary.md").write_text("x\n", encoding="utf-8")
    r = _run_cli(d)
    assert r.returncode == rtc.EXIT_INPUT
    assert "malformed JSON" in r.stderr


def test_wrong_schema(tmp_path):
    d = tmp_path / "results"
    d.mkdir()
    p = dict(_doc())
    p["schema"] = "postfix-parity-v0"
    (d / "postfix-parity-mac.json").write_text(json.dumps(p), encoding="utf-8")
    (d / "postfix-parity-summary.md").write_text("x\n", encoding="utf-8")
    r = _run_cli(d)
    assert r.returncode == rtc.EXIT_INPUT
    assert "schema" in r.stderr


def test_manifest_sha_mismatch(tmp_path):
    b = _bundle(tmp_path, _doc())
    mp = b["dir"] / "postfix-MANIFEST.txt"
    bad = "0" * 64 + "  100  results/postfix-parity-mac.json  mac  long  " \
          "summary  2026-12-12T12:03:00Z"
    mp.write_text(bad + "\n", encoding="utf-8")
    r = _run_cli(b["dir"])
    assert r.returncode == rtc.EXIT_INPUT
    assert "manifest sha256" in r.stderr


# ---------------------------------------------------------------------------
# --check mode: catching bare numeric timing statements
# ---------------------------------------------------------------------------

def _good_md(tmp_path):
    d = tmp_path / "results"
    d.mkdir()
    p = d / "postfix-parity-mac.json"
    p.write_text(json.dumps(_doc()), encoding="utf-8")
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    (d / "postfix-MANIFEST.txt").write_text(
        sha + "  100  results/postfix-parity-mac.json  mac  long  "
        "summary  2026-12-12T12:03:00Z\n", encoding="utf-8")
    return d


def test_check_catches_bare_statement(tmp_path):
    d = _good_md(tmp_path)
    md = d / "postfix-parity-summary.md"
    md.write_text(
        "# summary\n\nX is 2x faster than Y, running in 5.5 ms on host.\n",
        encoding="utf-8")
    r = _run_cli(d, "--check", str(md))
    assert r.returncode == rtc.EXIT_REFUSAL
    assert "line" in r.stderr and "FAIL" in r.stderr


def test_check_passes_with_full_context(tmp_path):
    d = _good_md(tmp_path)
    md = d / "postfix-parity-summary.md"
    md.write_text(
        "# summary\n\n"
        "codec median 3.133 ms (IQR [3.089, 3.153], n=5, host=mac, long, "
        "wheel " + "a" * 64 + "; postfix-parity-mac.json)\n",
        encoding="utf-8")
    r = _run_cli(d, "--check", str(md))
    assert r.returncode == rtc.EXIT_OK
    assert "OK" in r.stderr


def test_check_no_numeric_statement_passes(tmp_path):
    d = _good_md(tmp_path)
    md = d / "postfix-parity-summary.md"
    md.write_text("# summary\n\nNo timings here, just prose.\n",
                  encoding="utf-8")
    r = _run_cli(d, "--check", str(md))
    assert r.returncode == rtc.EXIT_OK


# ---------------------------------------------------------------------------
# Determinism
# ---------------------------------------------------------------------------

def test_deterministic_output(tmp_path):
    b = _bundle(tmp_path, _doc())
    r1 = subprocess.run(
        [sys.executable, str(SCRIPT), "--results-dir", str(b["dir"])],
        capture_output=True, text=True)
    r2 = subprocess.run(
        [sys.executable, str(SCRIPT), "--results-dir", str(b["dir"])],
        capture_output=True, text=True)
    assert r1.returncode == r2.returncode
    assert r1.stdout == r2.stdout
    assert "Approved claims" in r1.stdout


def test_deterministic_out_file(tmp_path):
    b = _bundle(tmp_path, _doc())
    out1 = tmp_path / "o1.md"
    out2 = tmp_path / "o2.md"
    subprocess.run([sys.executable, str(SCRIPT), "--results-dir",
                    str(b["dir"]), "--out", str(out1)],
                   capture_output=True, text=True)
    subprocess.run([sys.executable, str(SCRIPT), "--results-dir",
                    str(b["dir"]), "--out", str(out2)],
                   capture_output=True, text=True)
    assert out1.read_text() == out2.read_text()