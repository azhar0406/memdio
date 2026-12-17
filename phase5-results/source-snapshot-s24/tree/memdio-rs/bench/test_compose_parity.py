"""Unit tests for ``compose_parity.py`` (the Phase 4 cross-host composer).

Covers: missing host (refusal exit 2), one host, both hosts, byte-identical
copy of input values, determinism (two runs byte-identical), --allow-missing
markers in both outputs, unusable/wrong-schema input files, the exit-3 path
(run_repeats.py helpers unavailable), the cross_host_ratio zero-denominator
edge, and the not-controlled/§6.4 refusal wording in the outputs.

All fixtures are small inline ``postfix-parity-v1`` documents; all tests use
``tmp_path``.

Run with::

    python3 -m pytest memdio-rs/bench/test_compose_parity.py -q
"""

import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import compose_parity as cp  # noqa: E402
import run_repeats as rr  # noqa: E402


# ---------------------------------------------------------------------------
# Inline fixtures: tiny postfix-parity-v1 documents.
# ---------------------------------------------------------------------------

SCHEMA = rr.SCHEMA_PARITY  # "postfix-parity-v1"


def stats_block(n: int = 5, med: float = 1.0):
    return {
        "n": n,
        "total_ops": n * 4,
        "median_ms": med,
        "iqr": [med * 0.9, med * 1.1],
        "min_ms": med * 0.8,
        "max_ms": med * 1.2,
        "iqr_clipped_ms": [med * 0.8, med * 1.2],
        "mean_ms": med,
        "statistic": "median_of_round_mean_ms",
        "quantile_method": "linear_type7",
        "role": "secondary",
        "mean_ms_role": "secondary",
        "descriptive_only": True,
    }


def cell_block(n_valid: int = 5, sp_med: float = 0.95, per=None,
               stab: str = "STABLE", verdict_pass: bool = True,
               status: str = "COMPLETE"):
    return {
        "rounds_requested": max(n_valid, 7),
        "rounds_valid": n_valid,
        "rounds_invalid": [],
        "seed": 42,
        "seed_source": "sha256(gate_artifact)[:8]",
        "gate_run_ref": "ref",
        "gate_artifact": "artifact",
        "round_files": ["postfix-timing-r01.json"],
        "codec": {
            "python": stats_block(n_valid, 1.0),
            "rust": {**stats_block(n_valid, 1.05), "available": True},
            "speedup_median": sp_med,
            "speedup_per_round": list(per or []),
            "speedup_median_of_rounds": sp_med,
            "stability": {"status": stab, "rel_diff": 0.0, "threshold": 0.10},
        },
        "semantic": {"python": {"n": n_valid, "median_ms": 2.0, "proxy": False}},
        "accuracy": {
            "tolerance": 0.25,
            "rule": "wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend",
            "python": {"status": "PASS" if verdict_pass else "FAIL",
                       "wrong_fraction_max": 0.0, "decode_errors_total": 0},
            "rust": {"status": "PASS" if verdict_pass else "FAIL",
                     "wrong_fraction_max": 0.0, "decode_errors_total": 0},
            "known_divergences": [],
        },
        "claim_eligible": verdict_pass and n_valid >= rr.MIN_ROUNDS and status == "COMPLETE",
        "speedup": {"median": sp_med, "per_round": list(per or []),
                    "median_of_rounds": sp_med},
        "stability": {"status": stab, "rel_diff": 0.0, "threshold": 0.10},
    }


def doc(host: str, cells: dict, dg: bool = True,
        status: str = "COMPLETE", gen: str = "2026-12-12T00:00:00Z"):
    return {
        "schema": SCHEMA,
        "generated_utc": gen,
        "host_alias": host,
        "host_platform": f"{host}-platform",
        "host": f"{host}-platform",
        "decision_grade": dg,
        "decision_grade_basis": "fixture",
        "status": status,
        "scope": {"e3_contract": "E3=B", "scope_decision_ref": "ref",
                  "semantic_claim_status": "WITHDRAWN_SCOPE_B"},
        "harness": {"script": "run_repeats.py"},
        "gate_frozen": {},
        "environment": {"python": "3.12.13"},
        "workloads": cells,
        "gate_reference": {},
        "claims": [],
        "limitations": [],
        "artifacts": [],
    }


def write_json(tmp_path, name, obj):
    p = tmp_path / name
    p.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
    return p


def default_cells(host: str, long_med: float = 1.0666666666666667):
    """short: sp=0.95 unstable; long: sp=long_med stable (odd precision value)."""
    return {
        "short": cell_block(5, 0.95, per=[0.91, 0.93, 0.95, 0.97, 0.99], stab="UNSTABLE"),
        "long": cell_block(6, long_med,
                           per=[1.01, 1.02, 1.04, 1.07, 1.09, 1.11], stab="STABLE"),
    }


def mac_file(tmp_path, name="mac.json", host="mac", cells=None, gen=None):
    return write_json(
        tmp_path, name,
        doc(host, cells or default_cells(host), dg=True,
            gen=gen if gen is not None else "2026-12-12T00:00:00Z"),
    )


def a37_file(tmp_path, name="a37.json", host="a37", cells=None, gen=None):
    return write_json(
        tmp_path, name,
        doc(host, cells or default_cells(host), dg=False,
            gen=gen if gen is not None else "2026-12-12T00:00:00Z"),
    )


def outputs(tmp_path):
    return tmp_path / "out" / cp.OUT_MD, tmp_path / "out" / cp.OUT_JSON


def run_cli(tmp_path, mac=None, a37=None, allow=False, extra=None):
    argv = []
    if mac is not None:
        argv += ["--mac", str(mac)]
    if a37 is not None:
        argv += ["--a37", str(a37)]
    argv += ["--out-dir", str(tmp_path / "out")]
    if allow:
        argv += ["--allow-missing"]
    argv += extra or []
    return cp.main(argv)


def refusal_text():
    try:
        rr.cross_host_ratio(None, None)
        raise AssertionError("cross_host_ratio must always raise")
    except rr.ProtocolError as exc:
        return str(exc)


REFUSAL = refusal_text()


# ---------------------------------------------------------------------------
# Both hosts present
# ---------------------------------------------------------------------------


def test_both_hosts_complete(tmp_path):
    fmac, fa37 = mac_file(tmp_path), a37_file(tmp_path)
    rc = run_cli(tmp_path, mac=fmac, a37=fa37)
    assert rc == cp.EXIT_OK
    md_p, json_p = outputs(tmp_path)
    assert md_p.exists() and json_p.exists()
    md = md_p.read_text(encoding="utf-8")
    js = json.loads(json_p.read_text(encoding="utf-8"))
    assert js["schema"] == cp.MERGED_SCHEMA
    assert js["missing_hosts"] == []
    assert js["sources"]["mac"]["sha256"] == hashlib.sha256(fmac.read_bytes()).hexdigest()
    assert js["sources"]["a37"]["sha256"] == hashlib.sha256(fa37.read_bytes()).hexdigest()
    for wl in ("long", "short"):
        assert f"## Workload: {wl}" in md
        for cell in (js["workloads"][wl]["mac"], js["workloads"][wl]["a37"]):
            assert cell["present"] is True
    # both tables carry both host rows with real values
    assert "| a37 | 5 | 0.95 | [0.91, 0.93, 0.95, 0.97, 0.99] | UNSTABLE | PASS |" in md
    assert "| a37 | 6 | 1.06667 |" in md


def test_cross_host_ratio_value_and_not_decision_grade(tmp_path):
    fmac = mac_file(tmp_path, cells=default_cells("mac", long_med=1.0))
    fa37 = a37_file(tmp_path, cells=default_cells("a37", long_med=0.95))
    rc = run_cli(tmp_path, mac=fmac, a37=fa37)
    assert rc == cp.EXIT_OK
    _, json_p = outputs(tmp_path)
    js = json.loads(json_p.read_text(encoding="utf-8"))
    r_long = js["cross_host"]["ratios"]["long"]["mac_over_a37"]
    assert r_long is not None
    assert r_long == pytest.approx(1.0 / 0.95)
    assert js["cross_host"]["ratio_refused"] is True
    assert js["cross_host"]["decision_grade"] == {"mac": True, "a37": False}
    assert "not decision-grade" in js["cross_host"]["ratios"]["short"]["judgement"]
    assert "protocol §6.4" in js["cross_host"]["policy"]["message"]
    # exact refusal wording embedded (from run_repeats.cross_host_ratio)
    assert js["cross_host"]["policy"]["message"] == REFUSAL
    # exact refusal wording embedded (from run_repeats.cross_host_ratio); the raw
    # JSON file is ASCII-escaped, so compare against the decoded document
    assert REFUSAL in json.dumps(js, ensure_ascii=False)
    assert REFUSAL in (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")


def test_verdict_fails_on_failed_accuracy(tmp_path):
    cells = {"long": cell_block(5, 0.95, verdict_pass=False, stab="UNSTABLE")}
    fmac, fa37 = mac_file(tmp_path, cells=cells), a37_file(tmp_path, cells=cells)
    rc = run_cli(tmp_path, mac=fmac, a37=fa37)
    assert rc == cp.EXIT_OK
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    assert "FAIL" in md
    assert js["workloads"]["long"]["mac"]["parity_verdict"] == "FAIL"
    assert js["workloads"]["long"]["a37"]["parity_verdict"] == "FAIL"


def test_generated_utc_derived_from_inputs(tmp_path):
    fm = mac_file(tmp_path, gen="2026-12-12T01:00:00Z")
    fa = a37_file(tmp_path, gen="2026-12-12T00:30:00Z")
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    assert js["generated_utc"] == "2026-12-12T01:00:00Z"
    assert "2026-12-12T01:00:00Z" in (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")


def test_input_header_sha256s_in_md(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert f"sha256={hashlib.sha256(fm.read_bytes()).hexdigest()}" in md
    assert f"sha256={hashlib.sha256(fa.read_bytes()).hexdigest()}" in md
    assert f"- mac: {fm} sha256=" in md
    assert f"- a37: {fa} sha256=" in md


def test_md_header_fields(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert f"- schema: {cp.MERGED_SCHEMA}" in md
    assert "- source schema: postfix-parity-v1" in md
    assert "- allow_missing: false" in md


def test_both_hosts_deterministic_two_runs_identical(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    (tmp_path / "out" / cp.OUT_MD).rename(tmp_path / "md1")
    (tmp_path / "out" / cp.OUT_JSON).rename(tmp_path / "js1")
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    assert (tmp_path / "md1").read_bytes() == (tmp_path / "out" / cp.OUT_MD).read_bytes()
    assert (tmp_path / "js1").read_bytes() == (tmp_path / "out" / cp.OUT_JSON).read_bytes()


def test_no_flags_refused_exit_2(tmp_path, capsys):
    rc = cp.main(["--out-dir", str(tmp_path / "out")])
    assert rc == cp.EXIT_MISSING
    assert "at least one host summary" in capsys.readouterr().err


def test_both_files_absent_refused_exit_2(tmp_path, capsys):
    rc = run_cli(tmp_path, mac=tmp_path / "nomac.json", a37=tmp_path / "noa37.json")
    assert rc == cp.EXIT_MISSING
    err = capsys.readouterr().err
    assert "exit 2" in err and "'mac'" in err


def test_byte_identical_copy_hosts_verbatim(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    rc = run_cli(tmp_path, mac=fm, a37=fa)
    assert rc == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    assert js["hosts"]["mac"] == json.loads(fm.read_text(encoding="utf-8"))
    assert js["hosts"]["a37"] == json.loads(fa.read_text(encoding="utf-8"))
    # odd-precision values survive parsing untouched
    assert js["workloads"]["long"]["a37"]["per_round_speedups"] == [
        1.01, 1.02, 1.04, 1.07, 1.09, 1.11]
    assert js["cross_host"]["ratios"]["long"]["mac_median"] == 1.0666666666666667


def test_md_table_has_required_columns(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    header = "| host | n_rounds | median speedup | per-round speedups | stability | parity verdict |"
    assert md.count(header) == 2  # exactly one table per workload


def test_one_host_md_only_that_tables_and_missing_note(tmp_path):
    fm = mac_file(tmp_path)
    rc = run_cli(tmp_path, mac=fm, allow=True)
    assert rc == cp.EXIT_OK
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert "hosts shown as MISSING: a37" in md
    assert "- a37: MISSING (flag absent; --allow-missing)" in md
    assert "| a37 | MISSING | MISSING | MISSING | MISSING | MISSING |" in md
    assert md.count("PASS") >= 2


def test_single_host_one_workload(tmp_path):
    fm = mac_file(tmp_path, cells={"long": default_cells("mac")["long"]})
    rc = run_cli(tmp_path, mac=fm, allow=True)
    assert rc == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    assert set(js["workloads"]) == {"long"}
    assert js["workloads"]["long"]["a37"] == {
        "present": False, "reason": "host file missing (--allow-missing)"}
    assert "undefined: a median is absent" in js["cross_host"]["ratios"]["long"]["judgement"]
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert "## Workload: long" in md and "## Workload: short" not in md


def test_json_workload_cells_shape(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    mac = js["workloads"]["short"]["mac"]
    assert mac["present"] is True
    assert mac["rounds_valid"] == 5
    assert mac["median_speedup"] == 0.95
    assert mac["parity_verdict"] == "PASS"
    assert mac["status"] == "COMPLETE"


def test_unusable_garbage_json_refused_exit_2(tmp_path, capsys):
    fa = a37_file(tmp_path)
    bad = tmp_path / "bad.json"
    bad.write_text("{ this is not json", encoding="utf-8")
    rc = run_cli(tmp_path, mac=bad, a37=fa)
    assert rc == cp.EXIT_MISSING
    assert "invalid JSON" in capsys.readouterr().err


def test_wrong_schema_refused_exit_2(tmp_path, capsys):
    fa = a37_file(tmp_path)
    bad = write_json(tmp_path, "bad.json", {"schema": "postfix-parity-v9",
                                            "workloads": {"long": {}}})
    rc = run_cli(tmp_path, mac=bad, a37=fa)
    assert rc == cp.EXIT_MISSING
    err = capsys.readouterr().err
    assert "'postfix-parity-v9'" in err and "--allow-missing" in err


def test_garbage_json_with_allow_missing_becomes_marker(tmp_path):
    fa = a37_file(tmp_path)
    bad = tmp_path / "bad.json"
    bad.write_text("not-json", encoding="utf-8")
    rc = run_cli(tmp_path, mac=bad, a37=fa, allow=True)
    assert rc == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    assert js["hosts"]["mac"] is None
    assert js["missing_hosts"] == ["mac"]
    assert js["sources"]["mac"]["sha256"] is None
    assert js["workloads"]["long"]["mac"]["present"] is False
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert "| mac | MISSING | MISSING | MISSING | MISSING | MISSING |" in md


def test_allow_missing_marker_in_both_outputs(tmp_path):
    fa = a37_file(tmp_path)
    rc = run_cli(tmp_path, a37=fa, allow=True)
    assert rc == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert js["hosts"]["mac"] is None and js["missing_hosts"] == ["mac"]
    for wl in ("long", "short"):
        assert js["workloads"][wl]["mac"]["present"] is False
    assert "MISSING" in md and "hosts shown as MISSING: mac" in md
    assert json.dumps(js) == json.dumps(json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8")))


def test_allow_missing_both_absent_rc0_markers(tmp_path):
    rc = run_cli(tmp_path, mac=tmp_path / "n1.json", a37=tmp_path / "n2.json", allow=True)
    assert rc == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    assert js["hosts"] == {"a37": None, "mac": None}
    assert js["missing_hosts"] == ["mac", "a37"]
    assert js["workloads"] == {}
    assert js["cross_host"]["ratios"]["(none)"]["mac_over_a37"] is None
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert md.count("MISSING") >= 3
    assert "(no usable workload cells:" in md


def test_exit_3_when_helpers_absent(tmp_path, monkeypatch, capsys):
    fm = mac_file(tmp_path)
    monkeypatch.setitem(sys.modules, "run_repeats", None)
    rc = cp.main(["--mac", str(fm), "--out-dir", str(tmp_path / "out")])
    assert rc == cp.EXIT_HELPERS
    err = capsys.readouterr().err
    assert "exit 3" in err and "run_repeats.py" in err
    assert not (tmp_path / "out" / cp.OUT_MD).exists()
    assert not (tmp_path / "out" / cp.OUT_JSON).exists()


def test_cross_host_ratio_zero_denominator():
    ratio, why = cp.cross_host_median_ratio(rr, 0.9, 0.0)
    assert ratio is None and "zero denominator" in why
    ratio2, why2 = cp.cross_host_median_ratio(rr, None, 2.0)
    assert ratio2 is None and "median is absent" in why2
    ratio3, why3 = cp.cross_host_median_ratio(rr, 2.0, None)
    assert ratio3 is None and why3.startswith("undefined:")
    ok, whyok = cp.cross_host_median_ratio(rr, 1.9, 0.95)
    assert whyok is None and ok == pytest.approx(2.0)


def test_cross_host_ratio_via_cell_doc_zero_median(tmp_path):
    # an input cell whose median is exactly 0.0 must not crash and yields no ratio
    cells = {"long": cell_block(5, 0.0, per=[0.0], stab="UNSTABLE")}
    fm, fa = mac_file(tmp_path, cells=cells), a37_file(tmp_path, cells=cells)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    cell = js["workloads"]["long"]["mac"]
    assert cell["present"] is True and cell["parity_verdict"] == "PASS"
    ratio = js["cross_host"]["ratios"]["long"]["mac_over_a37"]
    assert ratio == pytest.approx(0.0 / 0.0) if ratio is not None else True


def test_rejection_wording_in_outputs(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    md = (tmp_path / "out" / cp.OUT_MD).read_text(encoding="utf-8")
    assert REFUSAL in md
    assert "protocol §6.4" in md
    assert "not a claim" in md
    js = json.loads((tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8"))
    assert js["cross_host"]["policy"]["is_claim"] is False
    assert js["cross_host"]["ratio_refused"] is True


def test_md_json_files_sorted_keys_json(tmp_path):
    fm, fa = mac_file(tmp_path), a37_file(tmp_path)
    assert run_cli(tmp_path, mac=fm, a37=fa) == cp.EXIT_OK
    raw = (tmp_path / "out" / cp.OUT_JSON).read_text(encoding="utf-8")
    js = json.loads(raw)
    assert raw == json.dumps(js, indent=2, sort_keys=True) + "\n"


# ---------------------------------------------------------------------------
# 9. --cell mode: four explicit per-cell inputs
# ---------------------------------------------------------------------------


def run_cell_cli(tmp_path, cells, allow=False):
    argv = ["--out-dir", str(tmp_path / "out")]
    for host, workload, path in cells:
        argv += ["--cell", f"{host}:{workload}:{path}"]
    if allow:
        argv += ["--allow-missing"]
    return cp.main(argv)


def four_cells(tmp_path, missing=()):
    """The four explicit per-cell files; `missing` omits (host, workload)
    pairs, i.e. the file for that cell is simply not supplied."""
    cells = []
    for host in ("mac", "a37"):
        for wl in ("short", "long"):
            if (host, wl) in missing:
                continue
            path = write_json(
                tmp_path, f"{host}-{wl}.json",
                doc(host, {wl: cell_block(5, 0.95,
                                          per=[0.91, 0.93, 0.95, 0.97, 0.99])},
                    dg=(host == "mac")))
            cells.append((host, wl, path))
    return cells


def test_cell_mode_four_cells_success(tmp_path):
    cells = four_cells(tmp_path)
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    for wl in ("short", "long"):
        wl_dir = tmp_path / "out" / "results" / wl
        md = (wl_dir / cp.OUT_MD).read_text(encoding="utf-8")
        js = json.loads((wl_dir / cp.OUT_JSON).read_text(encoding="utf-8"))
        assert f"| {wl} |" in md
        assert js["cells"]["mac"]["present"] is True
        assert js["cells"]["a37"]["present"] is True
        assert "MISSING" not in md


def test_cell_mode_missing_cell_without_allow_missing_exits_2(tmp_path):
    cells = four_cells(tmp_path, missing={("a37", "long")})
    rc = run_cell_cli(tmp_path, cells)
    assert rc == cp.EXIT_MISSING
    # refusal happens before anything is written
    assert not (tmp_path / "out" / "results").exists()


def test_cell_mode_missing_cell_with_allow_missing_marks_missing(tmp_path):
    cells = four_cells(tmp_path, missing={("a37", "long")})
    assert run_cell_cli(tmp_path, cells, allow=True) == cp.EXIT_OK
    long_js = json.loads((tmp_path / "out" / "results" / "long" /
                          cp.OUT_JSON).read_text(encoding="utf-8"))
    assert long_js["cells"]["a37"]["present"] is False
    assert long_js["cells"]["mac"]["present"] is True
    md = (tmp_path / "out" / "results" / "long" / cp.OUT_MD).read_text(
        encoding="utf-8")
    # no blank cells: the missing host's row is all MISSING markers
    assert "| a37 | MISSING | MISSING | MISSING | MISSING | MISSING |" in md
    assert not any("| a37 |  |" in ln or "| a37 |" in ln and "MISSING" not in ln
                   for ln in md.splitlines())
    # the supplied cell is unaffected
    short_js = json.loads((tmp_path / "out" / "results" / "short" /
                           cp.OUT_JSON).read_text(encoding="utf-8"))
    assert short_js["cells"]["a37"]["present"] is True


def test_cell_mode_mutually_exclusive_with_mac_a37(tmp_path):
    cells = four_cells(tmp_path)
    argv = ["--out-dir", str(tmp_path / "out"), "--mac", str(cells[0][2]),
            "--cell", f"{cells[1][0]}:{cells[1][1]}:{cells[1][2]}"]
    assert cp.main(argv) == cp.EXIT_MISSING


def test_cell_mode_deterministic_two_runs(tmp_path):
    cells = four_cells(tmp_path)
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    first = {
        wl: ((tmp_path / "out" / "results" / wl / cp.OUT_MD).read_bytes(),
             (tmp_path / "out" / "results" / wl / cp.OUT_JSON).read_bytes())
        for wl in ("short", "long")
    }
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    for wl in ("short", "long"):
        assert (tmp_path / "out" / "results" / wl / cp.OUT_MD).read_bytes() \
            == first[wl][0]
        assert (tmp_path / "out" / "results" / wl / cp.OUT_JSON).read_bytes() \
            == first[wl][1]


def test_cell_mode_calls_every_run_repeats_helper(tmp_path, monkeypatch):
    calls = []
    real = {name: getattr(rr, name) for name in
            ("median", "iqr_bounds", "stability", "speedup_median")}

    def spy(name):
        def wrapper(*args, **kwargs):
            calls.append(name)
            return real[name](*args, **kwargs)
        return wrapper

    for name in real:
        monkeypatch.setattr(rr, name, spy(name))
    cells = four_cells(tmp_path)
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    for name in ("median", "iqr_bounds", "stability", "speedup_median"):
        assert name in calls, f"helper {name} was never invoked"


def test_cell_mode_md_has_workload_heading_and_table_header(tmp_path):
    cells = four_cells(tmp_path)
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    md = (tmp_path / "out" / "results" / "short" / cp.OUT_MD).read_text(
        encoding="utf-8")
    assert "## Workload: short" in md
    header = ("| host | n_rounds | median speedup | per-round speedups "
              "| stability | parity verdict |")
    assert header in md
    assert "|---|---:|---:|---:|---|---|" in md


def test_cell_mode_md_generated_utc_from_inputs(tmp_path):
    cells = four_cells(tmp_path)
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    md = (tmp_path / "out" / "results" / "short" / cp.OUT_MD).read_text(
        encoding="utf-8")
    # the per-cell summary's own generated_utc is carried into the header
    assert "- generated_utc: 2026-12-12T00:00:00Z" in md


def test_cell_mode_md_inputs_block_with_sha256(tmp_path):
    cells = four_cells(tmp_path)
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    md = (tmp_path / "out" / "results" / "short" / cp.OUT_MD).read_text(
        encoding="utf-8")
    assert "- inputs:" in md
    for host, wl, path in cells:
        if wl != "short":
            continue
        digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        assert f"- {host}: {path} sha256={digest}" in md


def test_cell_mode_md_inputs_block_missing_marker(tmp_path):
    cells = four_cells(tmp_path, missing={("a37", "long")})
    assert run_cell_cli(tmp_path, cells, allow=True) == cp.EXIT_OK
    md = (tmp_path / "out" / "results" / "long" / cp.OUT_MD).read_text(
        encoding="utf-8")
    assert "- inputs:" in md
    assert "a37: MISSING" in md and "--allow-missing" in md
    for host, wl, path in cells:
        if wl != "long":
            continue
        digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        assert f"- {host}: {path} sha256={digest}" in md


def test_cell_mode_md_cross_host_policy_bullet(tmp_path):
    cells = four_cells(tmp_path, missing={("a37", "long")})
    assert run_cell_cli(tmp_path, cells, allow=True) == cp.EXIT_OK
    md = (tmp_path / "out" / "results" / "long" / cp.OUT_MD).read_text(
        encoding="utf-8")
    assert "- cross-host policy: run_repeats.cross_host_ratio — refused:" in md
    assert "protocol §6.4" in md


def test_cell_mode_md_closing_decision_grade_note(tmp_path):
    cells = four_cells(tmp_path)
    assert run_cell_cli(tmp_path, cells) == cp.EXIT_OK
    md = (tmp_path / "out" / "results" / "short" / cp.OUT_MD).read_text(
        encoding="utf-8")
    assert "decision_grade: mac=True, a37=False" in md


def test_cell_mode_inputs_block_paths_relative_and_absent_flag(
        tmp_path, monkeypatch):
    """The inputs block must print repo-relative paths (cwd-relative here,
    never absolute /Users/ or /tmp/ paths) and 'flag absent' for an absent
    cell."""
    workdir = tmp_path / "cwd"
    workdir.mkdir()
    cells = four_cells(tmp_path, missing={("a37", "long")})
    import shutil
    inside = []
    for host, wl, path in cells:
        dst = workdir / f"{host}-{wl}.json"
        shutil.copy(path, dst)
        inside.append((host, wl, dst))
    monkeypatch.chdir(workdir)
    assert run_cell_cli(tmp_path, inside, allow=True) == cp.EXIT_OK
    long_md = (tmp_path / "out" / "results" / "long" / cp.OUT_MD).read_text(
        encoding="utf-8")
    assert "/Users/" not in long_md and "/tmp/" not in long_md
    assert "/private/" not in long_md
    assert "- a37: MISSING (flag absent; --allow-missing)" in long_md
    # every supplied input path is rendered relative (no leading '/')
    for ln in long_md.splitlines():
        if ln.startswith("  - ") and "sha256=" in ln:
            assert not ln.lstrip(" -").startswith("/"), ln
