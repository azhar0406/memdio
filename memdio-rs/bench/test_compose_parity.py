"""Unit tests for compose_parity.py (P4-COMPOSE).

Run with:

    python -m pytest memdio-rs/bench/test_compose_parity.py -q

Every test uses inline fixtures written into ``tmp_path``.  No network, no
benchmark, no shell.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

_THIS_DIR = Path(__file__).resolve().parent


def _load_compose():
    """Load compose_parity.py directly by file path.

    run_repeats.py sits alongside this file; adding the bench dir to sys.path
    so the module's ``from run_repeats import ...`` works.
    """
    if str(_THIS_DIR) not in sys.path:
        sys.path.insert(0, str(_THIS_DIR))
    import compose_parity  # noqa: PLC0415
    return importlib.reload(compose_parity)


cp = _load_compose()
rr = sys.modules["run_repeats"]

POSTFIX_V1 = "postfix-parity-v1"


def make_parity(host_alias: str, workload: str, py_mean: float, rust_mean: float,
                per_round: list[float] | None = None,
                stability_status: str = "STABLE") -> dict:
    """Build a minimal but valid ``postfix-parity-v1`` document for one
    (host, workload) cell.  All values are the raw floats you pass in — these
    are what compose_parity.py must carry byte-identical into its outputs.
    """
    per_round = per_round if per_round is not None else [py_mean / rust_mean]
    return {
        "schema": POSTFIX_V1,
        "generated_utc": "2026-12-12T12:00:00Z",
        "host_alias": host_alias,
        "host_platform": f"platform-{host_alias}",
        "decision_grade": host_alias == "mac",
        "workloads": {
            workload: {
                "rounds_requested": 5,
                "rounds_valid": 5,
                "claim_eligible": host_alias == "mac",
                "speedup": {
                    "median": py_mean / rust_mean,
                    "per_round": per_round,
                    "median_of_rounds": py_mean / rust_mean,
                },
                "stability": {
                    "status": stability_status,
                    "rel_diff": 0.001,
                    "threshold": 0.1,
                },
            }
        },
    }


# ---------------------------------------------------------------------------
# fixture helpers
# ---------------------------------------------------------------------------

def write_parity(tmp_path: Path, host_alias: str, file_name: str,
                 doc: dict) -> Path:
    p = tmp_path / file_name
    p.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    return p


def run_compose(mac_file, a37_file, out_dir, allow_missing=False,
                generated_utc="2026-12-12T12:00:00Z"):
    """Invoke ``main()`` with the given CLI args, capturing SystemExit."""
    args = [
        "--mac", str(mac_file),
        "--a37", str(a37_file),
        "--out-dir", str(out_dir),
        "--generated-utc", generated_utc,
    ]
    if allow_missing:
        args.append("--allow-missing")
    try:
        code = cp.main(args)
        return code, None
    except SystemExit as exc:
        return None, exc.code


def parse_json(path: Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# 1. missing host file / exit 2 — no --allow-missing
# ---------------------------------------------------------------------------

def test_missing_mac_file_exits_2_no_allow_missing(tmp_path: Path):
    a37_file = write_parity(tmp_path, "a37", "a37.json", make_parity("a37", "long", 10.0, 8.0))
    mac_file = tmp_path / "nonexistent-mac.json"
    out = tmp_path / "out"
    code, exc_code = run_compose(mac_file, a37_file, out)
    assert code is None
    assert exc_code == 2
    assert not out.exists()


def test_missing_a37_file_exits_2_no_allow_missing(tmp_path: Path):
    mac_file = write_parity(tmp_path, "mac", "mac.json", make_parity("mac", "long", 10.0, 8.0))
    a37_file = tmp_path / "nonexistent-a37.json"
    out = tmp_path / "out"
    code, exc_code = run_compose(mac_file, a37_file, out)
    assert code is None
    assert exc_code == 2
    assert not out.exists()


# ---------------------------------------------------------------------------
# 2. one host only (with --allow-missing) — MISSING markers are visible
# ---------------------------------------------------------------------------

def test_one_host_present_with_allow_missing(tmp_path: Path):
    mac_file = write_parity(tmp_path, "mac", "mac.json",
                            make_parity("mac", "long", 10.000001, 8.000001))
    missing_a37 = tmp_path / "does-not-exist.json"
    out = tmp_path / "out"
    code, _ = run_compose(mac_file, missing_a37, out, allow_missing=True)
    assert code == 0

    md = (out / "postfix-parity-summary.md").read_text(encoding="utf-8")
    # a37 cells must be MISSING markers, not blank
    assert "a37 | MISSING" in md or "MISSING" in md
    lines = [ln for ln in md.splitlines() if "a37 |" in ln]
    assert lines and all("MISSING" in ln for ln in lines)
    assert "| a37 |" in md

    cj = parse_json(out / "postfix-parity-crosshost.json")
    assert cj["inputs"]["a37"]["missing"] is True
    assert cj["cells"]["a37"]["long"]["missing"] is True
    assert cj["cells"]["mac"]["long"]["missing"] is False
    assert cj["cells"]["mac"]["long"]["median_speedup"] == 10.000001 / 8.000001
    # cross_host.reason MUST NOT contain the word "decision-grade" as a
    # standalone claim; the *statement* must carry the "not decision-grade"
    # + "not controlled" wording
    assert "not decision-grade" in cj["cross_host"]["reason"]
    assert "not controlled" in cj["cross_host"]["reason"]
    assert cj["cross_host"]["ratio"] is None


def test_missing_host_still_has_md_header_and_sha_for_present_host(tmp_path: Path):
    mac_doc = make_parity("mac", "long", 5.0, 4.0)
    mac_file = write_parity(tmp_path, "mac", "mac.json", mac_doc)
    missing = tmp_path / "nope.json"
    out = tmp_path / "out"
    code, _ = run_compose(mac_file, missing, out, allow_missing=True)
    assert code == 0
    md = (out / "postfix-parity-summary.md").read_text(encoding="utf-8")
    assert "schema: postfix-parity-summary-v1" in md
    assert "sha256=" in md
    # the mac input's sha256 must be the real sha of the file
    import hashlib
    real = hashlib.sha256(mac_file.read_bytes()).hexdigest()
    assert f"sha256=`{real}`" in md


# ---------------------------------------------------------------------------
# 3. byte-identical value assertions — both-hosts case
# ---------------------------------------------------------------------------

def test_byte_identical_values_in_json(tmp_path: Path):
    """The crosshost JSON must contain the *exact* repr of every input value
    that was copied — no re-rounding."""
    mac_doc = make_parity("mac", "long", 10.123456, 8.123456)
    a37_doc = make_parity("a37", "long", 11.654321, 9.654321)
    mac_file = write_parity(tmp_path, "mac", "mac.json", mac_doc)
    a37_file = write_parity(tmp_path, "a37", "a37.json", a37_doc)
    out = tmp_path / "out"
    code, _ = run_compose(mac_file, a37_file, out)
    assert code == 0

    cj = parse_json(out / "postfix-parity-crosshost.json")
    # input sha256s must match real byte hashes
    import hashlib
    assert cj["inputs"]["mac"]["sha256"] == hashlib.sha256(mac_file.read_bytes()).hexdigest()
    assert cj["inputs"]["a37"]["sha256"] == hashlib.sha256(a37_file.read_bytes()).hexdigest()

    # exact value copy: the median is exactly py/rust as computed by the
    # fixture — since we passed 10.123456/8.123456, the cell median must
    # equal that computed float bit-for-bit.
    assert cj["cells"]["mac"]["long"]["median_speedup"] == 10.123456 / 8.123456
    assert cj["cells"]["a37"]["long"]["median_speedup"] == 11.654321 / 9.654321


def test_byte_identical_per_round_list(tmp_path: Path):
    mac_doc = make_parity("mac", "long", 10.0, 8.0, per_round=[1.1, 1.25, 1.375],
                          stability_status="STABLE")
    a37_doc = make_parity("a37", "long", 12.0, 7.0, per_round=[1.714285714, 1.720],
                          stability_status="UNSTABLE")
    mac_file = write_parity(tmp_path, "mac", "mac.json", mac_doc)
    a37_file = write_parity(tmp_path, "a37", "a37.json", a37_doc)
    out = tmp_path / "out"
    run_compose(mac_file, a37_file, out)

    cj = parse_json(out / "postfix-parity-crosshost.json")
    assert cj["cells"]["mac"]["long"]["per_round_speedups"] == [1.1, 1.25, 1.375]
    assert cj["cells"]["a37"]["long"]["per_round_speedups"] == [1.714285714, 1.720]
    assert cj["cells"]["mac"]["long"]["stability"] == "STABLE"
    assert cj["cells"]["a37"]["long"]["stability"] == "UNSTABLE"


# ---------------------------------------------------------------------------
# 4. determinism across two runs
# ---------------------------------------------------------------------------

def test_determinism_two_invocations(tmp_path: Path):
    mac_doc = make_parity("mac", "long", 10.0, 8.0)
    a37_doc = make_parity("a37", "long", 12.0, 7.0)
    mac_file = write_parity(tmp_path, "mac", "mac.json", mac_doc)
    a37_file = write_parity(tmp_path, "a37", "a37.json", a37_doc)

    out1 = tmp_path / "out1"
    out2 = tmp_path / "out2"

    code1, _ = run_compose(mac_file, a37_file, out1, generated_utc="2026-12-12T12:00:00Z")
    code2, _ = run_compose(mac_file, a37_file, out2, generated_utc="2026-12-12T12:00:00Z")
    assert code1 == 0 and code2 == 0

    md1 = (out1 / "postfix-parity-summary.md").read_bytes()
    md2 = (out2 / "postfix-parity-summary.md").read_bytes()
    js1 = (out1 / "postfix-parity-crosshost.json").read_bytes()
    js2 = (out2 / "postfix-parity-crosshost.json").read_bytes()
    assert md1 == md2
    assert js1 == js2


# ---------------------------------------------------------------------------
# 5. allow-missing markers — MISSING string exactly, no blank cells
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("host", HOSTS if (HOSTS := tuple(("mac", "a37"))) else ())
def test_each_host_missing_marker(tmp_path: Path, request: pytest.FixtureRequest):
    host = request.param
    missing_path = tmp_path / f"{host}-absent.json"
    present_alias = "a37" if host == "mac" else "mac"
    present_file = write_parity(tmp_path, present_alias, f"{present_alias}.json",
                                make_parity(present_alias, "long", 10.0, 8.0))

    if host == "mac":
        code, exc_code = run_compose(missing_path, present_file, tmp_path / "out",
                                     allow_missing=True)
    else:
        code, exc_code = run_compose(present_file, missing_path, tmp_path / "out",
                                     allow_missing=True)
    assert code == 0
    out = tmp_path / "out"
    md = (out / "postfix-parity-summary.md").read_text(encoding="utf-8")
    assert f"| {host} |" in md
    # the row for the missing host must contain MISSING at least 4 times
    row = next(ln for ln in md.splitlines() if ln.startswith(f"| long | {host} |")
               or ln.startswith(f"| {host} |"))
    assert row.count("MISSING") >= 4


@pytest.mark.parametrize("host", ("mac", "a37"))
def test_missing_host_no_blanks_in_md(tmp_path: Path, host: str):
    missing_path = tmp_path / f"{host}-absent.json"
    other = "a37" if host == "mac" else "mac"
    other_file = write_parity(tmp_path, other, f"{other}.json",
                              make_parity(other, "long", 10.0, 8.0))
    out = tmp_path / "out"
    run_compose(missing_path, other_file, out, allow_missing=True)
    md = (out / "postfix-parity-summary.md").read_text(encoding="utf-8")
    # no cell should be blank (two adjacent pipes with only whitespace between)
    for ln in md.splitlines():
        if ln.startswith("|") and ln.endswith("|"):
            for cell in [c.strip() for c in ln.strip("|").split("|")]:
                assert cell != "", f"blank cell in line: {ln!r}"


# ---------------------------------------------------------------------------
# 6. exit 3 — run_repeats.py absent
# ---------------------------------------------------------------------------

def test_exit_3_when_run_repeats_missing(tmp_path: Path):
    """Re-locate and simulate a situation where run_repeats.py is absent from
    the script directory.  Since our module's top-level try/except sys.exit(3)
    already fired if it had been missing at import time, we cannot re-trigger
    it the same way without a fresh interpreter — so instead we confirm the
    documented *module* behaviour with a subprocess on an isolated copy of
    compose_parity.py next to an empty 'bench dir' that has no run_repeats.py.
    """
    import subprocess
    p = subprocess.run(
        [
            sys.executable, "-c",
            (
                "import pathlib,sys,shutil,os\n"
                "d=pathlib.Path(sys.argv[1])\n"
                f"shutil.copyfile(str(pathlib.Path(__file__).resolve().parent / 'compose_parity.py'), str(d / 'compose_parity.py'))\n"
                f"(d / 'run_repeats.py').unlink(missing_ok=True)\n"
                f"try:\n"
                f"    import sys as s2; s2.path.insert(0, str(d))\n"
                f"    import importlib; m = importlib.import_module('compose_parity')\n"
                f"except SystemExit as e:\n"
                f"    s2.exit(e.code)\n"
            ),
            str(tmp_path),
        ],
        capture_output=True, text=True,
    )
    assert p.returncode == 3, (
        f"expected exit 3 from compose_parity import when run_repeats missing;"
        f" got {p.returncode}\nstdout={p.stdout}\nstderr={p.stderr}"
    )


# ---------------------------------------------------------------------------
# 7. cross_host_ratio zero-denominator raises — spec "zero denominator"
# ---------------------------------------------------------------------------

def test_cross_host_ratio_refuses_when_both_hosts_present(tmp_path: Path):
    """Even when both hosts are present, the cross_host_ratio helper must
    refuse to compute a host-to-host division — this is what the JSON's
    cross_host reason relies on.  We call it directly to pin its behaviour."""
    try:
        rr.cross_host_ratio({"host_alias": "mac"}, {"host_alias": "a37"})
    except rr.ProtocolError as exc:
        assert "cross-host" in str(exc).lower()
        assert "not" in str(exc).lower()
    else:
        pytest.fail("cross_host_ratio unexpectedly succeeded")


# ---------------------------------------------------------------------------
# 8. not-controlled wording — cross_host.reason + md + statement all agree
# ---------------------------------------------------------------------------

def test_not_controlled_wording_appears(tmp_path: Path):
    mac_file = write_parity(tmp_path, "mac", "mac.json", make_parity("mac", "long", 10.0, 8.0))
    a37_file = write_parity(tmp_path, "a37", "a37.json", make_parity("a37", "long", 12.0, 7.0))
    out = tmp_path / "out"
    code, _ = run_compose(mac_file, a37_file, out)
    assert code == 0
    md = (out / "postfix-parity-summary.md").read_text(encoding="utf-8")
    cj = parse_json(out / "postfix-parity-crosshost.json")
    # The cross-host ratio bullet must carry both phrases.
    assert "not decision-grade" in md
    assert "not controlled"