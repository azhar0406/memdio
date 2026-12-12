#!/usr/bin/env python3
"""Phase 4 repeat harness — see ``plans/phase4-repeat-protocol.md`` §4-§7.

This module turns the one-shot E6 gate runs into a repeatable measurement
program. It is deliberately split into

  * **pure functions** (statistics, seeding, ordering, aggregation, exit-code
    mapping) that are importable and unit-testable without running any
    benchmark, and
  * **I/O paths** (``run_round`` invoking ``run_bench.py``, preflight /
    attestation checks, file emission) that are exercised only by a real,
    explicitly-authorized remote session.

Nothing in this file runs a benchmark at import time. ``--dry-run`` emits the
full per-round envelopes and the per-host summary from a *synthetic* timing
provider, so the whole pipeline is testable locally and offline. ``--selftest``
asserts the pure-function invariants and needs no filesystem.

Design norms (all normative, from the protocol):

  §4.2  Alternation: odd rounds plan ``["python","rust"]``, even rounds plan
        ``["rust","python"]``; semantic is ``["python"]`` only. The frozen
        ``run_bench.py`` has no order control, so the executed order is fixed
        python-then-rust: every round records ``order.realised = null`` and
        ``order.not_controlled = true`` and the summary carries the limitation.
  §4.3  ``seed = int(sha256(gate JSON bytes).hexdigest()[:8], 16)``;
        ``seed_source == "sha256(gate_artifact)[:8]"``; the seed drives a
        Fisher-Yates shuffle of the *cell* order.
  §5.2  Median: middle element (odd n) or mean of the two middle (even n).
  §5.3  Quartiles: Hyndman-Fan **type 7** linear interpolation only.
  §5.6  IQR-clipped range ``[max(min, Q1-1.5*IQR), min(max, Q3+1.5*IQR)]``;
        outliers are never removed.
  §5.8-10 Speedup of medians, per-round speedups paired by round, and a
        stability test at rel_diff > 0.10.
  §6.2  Exit codes: 0 all valid; 3 some invalid but >= 5 valid; 4
        INSUFFICIENT_N (< 5 valid); 5 integrity/environment abort.
  §6.4  Cross-host ratios are refused outright.
  §6.5  At most one retry per round (``attempt`` 1 or 2); invalid rounds are
        kept and never imputed; under E3=B a valid round exits 1 (exit 0 means
        the gate contract changed underneath us). The retry is implemented in
        the CLI loop; aggregation de-duplicates per round.
  §4.4  The operator environment is enforced, never normalised: tolerance
        must be explicitly 0.25, MEMDIO_USE_RUST and all proxies unset.
  §6.2  All four gate artifacts are hashed pre-session and re-hashed
        post-session (VC-10 is measured, never asserted); the staged wheel
        set is hashed (VC-8); ``postfix-MANIFEST.txt`` is appended (§7.4) and
        summary ``artifacts[]`` carry measured bytes+sha256. Aborted summaries
        aggregate only real rounds — never synthetic timings.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform as _platform
import random
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

# --------------------------------------------------------------------------
# Frozen constants (protocol §2, §4)
# --------------------------------------------------------------------------

SCHEMA_TIMING = "postfix-timing-v1"
SCHEMA_PARITY = "postfix-parity-v1"
SEED_SOURCE = "sha256(gate_artifact)[:8]"

MIN_ROUNDS = 5            # §4.2 floor
DEFAULT_ROUNDS = 7        # §4.2 target
TOLERANCE_DEFAULT = 0.25  # §4.4 / §6.5
STABILITY_THRESHOLD = 0.10
OPS_PER_ROUND = 4         # §4.5 n_ops inherited from the gate
E6_GATE_EXIT_CODE = 1     # E6 gate runs exited 1 under E3=B (postfix execution records)
SOURCE_HASHES_RELPATH = ".cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt"

# Exit codes (§6.2). Intentionally disjoint from the gate's {0,1,2}.
EXIT_OK = 0
EXIT_PARTIAL = 3
EXIT_INSUFFICIENT_N = 4
EXIT_ABORT = 5

# Gate artifact SHA256 pins (§2). Keyed by (host_alias, workload).
GATE_SHA256 = {
    ("mac", "short"): "bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba",
    ("mac", "long"): "616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448",
    ("a37", "short"): "bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826",
    ("a37", "long"): "c7826e2f8f5c86d723c73d89aaf19a929939526bef8215904ea814d75c1acb54",
}
GATE_ARTIFACT = {
    ("mac", "short"): "docs/releases/phase0/postfix-gate-mac-short.json",
    ("mac", "long"): "docs/releases/phase0/postfix-gate-mac-long.json",
    ("a37", "short"): "docs/releases/phase0/postfix-gate-a37-short.json",
    ("a37", "long"): "docs/releases/phase0/postfix-gate-a37-long.json",
}

# §4.1 host roles.
HOST_PLATFORM = {
    "mac": "macOS-26.5-arm64-arm-64bit",
    "a37": "Linux-4.19.0-gvisor-x86_64-with-glibc2.36",
}
HOST_PYTHON = {"mac": "3.12.13", "a37": "3.11.2"}
DECISION_GRADE_DEFAULT = {
    "mac": True,
    "a37": False,  # only true under a user-authorized matched-condition session
}

# §4.4 workload parameters.
WORKLOAD_PARAMS = {
    "short": {"roundtrips": 20, "semantic_memories": 20},
    "long": {"roundtrips": 200, "semantic_memories": 200},
}

# §7.1 harness pin for run_bench.py.
RUN_BENCH_MD5 = "bd648092b2ddb460c0c6d392df47c6e6"
RUN_BENCH_PATH = "memdio-rs/bench/run_bench.py"
HARNESS_SCRIPT = "memdio-rs/bench/run_repeats.py"

E3_CONTRACT = "B"
SCOPE_DECISION_REF = "decisions.md \u00a7D-007 (USER-RATIFIED 2026-12-11)"

# Proxy environment variables that must be unset (§4.4).
PROXY_VARS = (
    "http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY",
    "ALL_PROXY", "NO_PROXY",
)

# Paths inside a postfix-timing-v1 doc used by the aggregator (§7.1 table).
_PATH_CODEC_PY_MEAN = ("gate_snapshot", "codec", "python", "mean_ms")
_PATH_CODEC_RUST_MEAN = ("gate_snapshot", "codec", "rust", "mean_ms")
_PATH_CODEC_RUST_AVAIL = ("gate_snapshot", "codec", "rust", "available")


class ProtocolError(RuntimeError):
    """Raised when the protocol contract is violated (invalid input/abort)."""


# --------------------------------------------------------------------------
# Small path helper
# --------------------------------------------------------------------------

def _dig(doc, path, default=None):
    """Return doc[path[0]][path[1]]... or ``default`` if any link is missing."""
    cur = doc
    for key in path:
        if not isinstance(cur, dict) or key not in cur:
            return default
        cur = cur[key]
    return cur


# --------------------------------------------------------------------------
# §4.2 / §4.3 — ordering and seeding
# --------------------------------------------------------------------------

def codec_order(round_no: int) -> list[str]:
    """Within-round codec order flips by round parity (§4.2)."""
    return ["python", "rust"] if round_no % 2 == 1 else ["rust", "python"]


def semantic_order(_round_no: int = 1) -> list[str]:
    """Semantic is Python-only while no Rust semantic backend exists (§4.2)."""
    return ["python"]


def derive_seed(gate_bytes: bytes) -> int:
    """§4.3: seed = int(sha256(gate JSON bytes).hexdigest()[:8], 16)."""
    return int(hashlib.sha256(gate_bytes).hexdigest()[:8], 16)


def seed_source() -> str:
    """§4.3: the string recorded in every seed_source field."""
    return SEED_SOURCE


def shuffle_cells(cells, seed: int) -> list:
    """Deterministic Fisher-Yates shuffle of the cell list driven by ``seed``.

    Same seed => same order (protocol §4.3). Returns a new list; the input is
    not mutated.
    """
    out = list(cells)
    rnd = random.Random(int(seed))
    for i in range(len(out) - 1, 0, -1):
        j = rnd.randint(0, i)
        out[i], out[j] = out[j], out[i]
    return out


# --------------------------------------------------------------------------
# §5.2-§5.6 — descriptive statistics (all type-7 per §5.3)
# --------------------------------------------------------------------------

def median(xs) -> float:
    """Median (§5.2). Non-mutating; raises on empty input."""
    s = sorted(xs)
    n = len(s)
    if n == 0:
        raise ValueError("median of empty sequence")
    mid = n // 2
    if n % 2 == 1:
        return float(s[mid])
    return (s[mid - 1] + s[mid]) / 2.0


def quantile_type7(xs, q: float) -> float:
    """Hyndman-Fan type-7 quantile (§5.3).

    ``h = (n-1)q``; ``Q = x[floor(h)] + (h-floor(h)) * (x[floor(h)+1] - x[floor(h)])``.
    """
    if not 0.0 <= q <= 1.0:
        raise ValueError("q must be in [0, 1]")
    s = sorted(xs)
    n = len(s)
    if n == 0:
        raise ValueError("quantile of empty sequence")
    if n == 1:
        return float(s[0])
    h = (n - 1) * q
    lo = int(math.floor(h))
    hi = min(lo + 1, n - 1)
    frac = h - lo
    return float(s[lo] + frac * (s[hi] - s[lo]))


def iqr_bounds(xs) -> tuple[float, float]:
    """IQR quartiles ``(Q1, Q3)`` via type-7 (§5.3/§5.4)."""
    return (quantile_type7(xs, 0.25), quantile_type7(xs, 0.75))


def clipped_range(xs) -> tuple[float, float]:
    """IQR-clipped range ``[max(min, Q1-1.5*IQR), min(max, Q3+1.5*IQR)]`` (§5.6).

    Used only to flag extremes; observed data is never removed or truncated
    beyond the observed min/max.
    """
    s = sorted(xs)
    if not s:
        raise ValueError("clipped_range of empty sequence")
    q1, q3 = iqr_bounds(s)
    iqr = q3 - q1
    lo = max(s[0], q1 - 1.5 * iqr)
    hi = min(s[-1], q3 + 1.5 * iqr)
    return (float(lo), float(hi))


def _stats_block(values) -> dict:
    """Build the per-backend statistics block (§5 items 1-7)."""
    vals = [float(v) for v in values]
    n = len(vals)
    if n == 0:
        return {
            "n": 0, "total_ops": 0, "median_ms": None, "iqr": None,
            "min_ms": None, "max_ms": None, "iqr_clipped_ms": None,
            "mean_ms": None, "statistic": "median_of_round_mean_ms",
            "quantile_method": "linear_type7", "role": "secondary",
            "mean_ms_role": "secondary",
            "descriptive_only": True,
        }
    q1, q3 = iqr_bounds(vals)
    lo, hi = clipped_range(vals)
    return {
        "n": n,
        "total_ops": n * OPS_PER_ROUND,
        "median_ms": median(vals),
        "iqr": [q1, q3],
        "min_ms": min(vals),
        "max_ms": max(vals),
        "iqr_clipped_ms": [lo, hi],
        "mean_ms": sum(vals) / n,
        "statistic": "median_of_round_mean_ms",
        "quantile_method": "linear_type7",
        "role": "secondary",
        "mean_ms_role": "secondary",
        "descriptive_only": True,
    }


# --------------------------------------------------------------------------
# §5.8-§5.10 — speedup and stability
# --------------------------------------------------------------------------

def speedup_median(py_ms, rust_ms):
    """Ratio of medians, defined only when both medians exist and are > 0 (§5.8)."""
    if not py_ms or not rust_ms:
        return None
    mp = median(py_ms)
    mr = median(rust_ms)
    if mp <= 0 or mr <= 0:
        return None
    return mp / mr


def speedup_per_round(py_ms, rust_ms) -> list[float]:
    """Per-round ``py[r] / rust[r]``; the two vectors must be paired (§5.9)."""
    if len(py_ms) != len(rust_ms):
        raise ValueError("speedup_per_round requires equal-length paired vectors")
    out = []
    for p, r in zip(py_ms, rust_ms):
        if r <= 0:
            raise ValueError("rust mean_ms must be > 0 for a per-round speedup")
        out.append(p / r)
    return out


def stability(speedups_round, speedup_med) -> str:
    """``STABLE`` iff rel_diff <= 0.10, else ``UNSTABLE`` (§5.10)."""
    if not speedups_round or speedup_med in (None, 0):
        return "UNSTABLE"
    mrr = median(speedups_round)
    rel = abs(mrr - speedup_med) / speedup_med
    return "STABLE" if rel <= STABILITY_THRESHOLD else "UNSTABLE"


# --------------------------------------------------------------------------
# §6.5 — validity
# --------------------------------------------------------------------------

def round_is_valid(doc, tolerance: float = TOLERANCE_DEFAULT) -> bool:
    """Correctness of a single round per §6.5.

    Invalid iff any of: explicitly marked invalid, the gate contract changed
    (exit 0) or the harness errored (exit 2), a proxy variable was set, the
    semantic measurement was a proxy, or any available codec backend exceeds
    the accuracy tolerance or reports a decode error.
    """
    if doc.get("valid") is False:
        return False

    exit_code = doc.get("exit_code")
    if exit_code is not None and exit_code != 1:
        # Under E3=B a valid round exits 1; 0 => contract changed, 2 => errored.
        return False

    env = doc.get("environment", {}) or {}
    if env.get("proxy_vars_unset") is False:
        return False
    if "use_rust_env" in env and env["use_rust_env"] is not None:
        return False
    tol = env.get("accuracy_tolerance", tolerance)

    snap = doc.get("gate_snapshot", {}) or {}
    if _dig(snap, ("semantic", "python", "proxy")) is True:
        return False

    codec = snap.get("codec", {}) or {}
    for side in ("python", "rust"):
        block = codec.get(side, {}) or {}
        if block.get("available") is False:
            continue
        wrong = block.get("wrong_fraction")
        if wrong is not None and wrong > tol + 1e-9:
            return False
        if block.get("decode_errors", 0) not in (0, None):
            return False
    return True


def _invalid_reason(doc) -> str:
    if doc.get("invalid_reason"):
        return str(doc["invalid_reason"])
    if doc.get("valid") is False:
        return "marked_invalid"
    exit_code = doc.get("exit_code")
    if exit_code == 0:
        return "gate_exit_0_contract_changed"
    if exit_code == 2:
        return "bench_exit_2"
    env = doc.get("environment", {}) or {}
    if env.get("proxy_vars_unset") is False:
        return "proxy_set"
    snap = doc.get("gate_snapshot", {}) or {}
    if _dig(snap, ("semantic", "python", "proxy")) is True:
        return "semantic_proxy"
    return "accuracy_or_decode_error"


# --------------------------------------------------------------------------
# §5 / §6.2 / §7.2 — aggregation into postfix-parity-v1
# --------------------------------------------------------------------------

def _harness_block() -> dict:
    """Metadata of the program itself (§7.1 ``harness``). Deterministic."""
    script_sha = _sha256_of_file(_script_path())
    return {
        "script": HARNESS_SCRIPT,
        "script_sha256": script_sha,
        "script_commit": _git_rev(),
        "run_bench_md5": RUN_BENCH_MD5,
        "run_bench_md5_measured": _md5_of_file(_repo_path(RUN_BENCH_PATH)),
        "run_bench_sha256": _sha256_of_file(_repo_path(RUN_BENCH_PATH)),
    }


def _script_path() -> Path:
    return Path(__file__).resolve()


def _repo_path(rel: str) -> Path:
    # run_repeats.py lives at <repo>/memdio-rs/bench/; walk up three levels.
    return _script_path().parents[2] / rel


def _sha256_of_file(path: Path) -> str:
    try:
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return "unavailable"


def _git_rev() -> str:
    try:
        import subprocess
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(_script_path().parents[2]),
            capture_output=True, text=True, timeout=5,
        )
        rev = out.stdout.strip()
        return rev or "uncommitted"
    except Exception:
        return "uncommitted"


def _accuracy_block(valid_rounds, tolerance: float) -> dict:
    """Per-workload accuracy/parity block (§5 item 12, §7.2)."""
    per_side = {
        "python": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "rust": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
    }
    divergences = []
    for doc in valid_rounds:
        snap = doc.get("gate_snapshot", {}) or {}
        codec = snap.get("codec", {}) or {}
        for side in ("python", "rust"):
            block = codec.get(side, {}) or {}
            if block.get("available") is False:
                continue
            wf = block.get("wrong_fraction")
            de = block.get("decode_errors", 0) or 0
            if wf is not None:
                per_side[side]["wrong_fraction_max"] = max(
                    per_side[side]["wrong_fraction_max"], float(wf)
                )
                if wf > tolerance + 1e-9:
                    per_side[side]["status"] = "FAIL"
                    divergences.append({
                        "round": doc.get("round"),
                        "backend": side,
                        "sample_class": "codec",
                        "wrong_fraction": float(wf),
                    })
            per_side[side]["decode_errors_total"] += int(de)
            if de:
                per_side[side]["status"] = "FAIL"
    return {
        "tolerance": tolerance,
        "rule": "wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend",
        "python": per_side["python"],
        "rust": per_side["rust"],
        "known_divergences": divergences,
        "wrong_fraction_max": max(per_side[s]["wrong_fraction_max"] for s in ("python", "rust")),
        "worst_round": _worst_round(valid_rounds),
    }


def _worst_round(valid_rounds):
    """Round number with the largest wrong_fraction over available backends (§7.2)."""
    worst, worst_r = -1.0, None
    for doc in valid_rounds:
        codec = _dig(doc, ("gate_snapshot", "codec"), {}) or {}
        for side in ("python", "rust"):
            wf = (codec.get(side) or {}).get("wrong_fraction")
            if wf is not None and float(wf) > worst:
                worst, worst_r = float(wf), doc.get("round")
    return worst_r


def _semantic_block(valid_rounds, workload: str) -> dict:
    """Per-workload semantic block (§7.2). Python-only today."""
    params = WORKLOAD_PARAMS[workload]
    py_means = []
    proxy_seen = False
    for doc in valid_rounds:
        sem = _dig(doc, ("gate_snapshot", "semantic", "python"), {}) or {}
        if sem.get("proxy") is True:
            proxy_seen = True
            continue
        if sem.get("mean_ms") is not None:
            py_means.append(sem["mean_ms"])
    py_block = _stats_block(py_means)
    py_block.update({
        "available": bool(py_means),
        "proxy": proxy_seen,
        "n_memories": params["semantic_memories"],
        "top_k": 5,
    })
    if not py_means:
        status = "INSUFFICIENT_N"
    elif proxy_seen:
        status = "INSUFFICIENT_N"
    else:
        status = "NOT_MEASURED_SCOPE_B"
    return {
        "python": py_block,
        "rust": {
            "measured": False,
            "proxy": False,
            "reason": "no Rust semantic backend in frozen source (62096dd)",
        },
        "status": status,
    }


def _select_round_samples(rounds, tolerance: float = TOLERANCE_DEFAULT):
    """One sample per round (§6.5): the lowest-numbered *valid* attempt.

    A failed attempt 1 replaced by a valid attempt 2 contributes one sample,
    never two; when no attempt is valid the lowest attempt stands in so the
    round is still reported invalid and is never imputed.
    """
    by_round = {}
    for doc in rounds:
        by_round.setdefault(doc.get("round"), []).append(doc)
    selected = []
    for _round, docs in by_round.items():
        ok = [d for d in docs if round_is_valid(d, tolerance)]
        selected.append(min(ok or docs, key=lambda d: d.get("attempt", 1)))
    return sorted(selected, key=lambda d: (d.get("round") is None, d.get("round")))


def _workload_block(rounds, workload: str, tolerance: float) -> dict:
    """Aggregate one (host, workload) cell (§5, §7.2)."""
    rounds_requested = rounds[0].get("rounds_total", len(rounds)) if rounds else 0

    selected = _select_round_samples(rounds, tolerance)
    valid = [d for d in selected if round_is_valid(d, tolerance)]
    invalid = [d for d in rounds if not round_is_valid(d, tolerance)]

    py_means, rust_means, paired = [], [], []
    for doc in valid:
        py = _dig(doc, _PATH_CODEC_PY_MEAN)
        rust = _dig(doc, _PATH_CODEC_RUST_MEAN)
        rust_avail = _dig(doc, _PATH_CODEC_RUST_AVAIL, True)
        if py is not None:
            py_means.append(py)
        if rust_avail and rust is not None:
            rust_means.append(rust)
            if py is not None:
                paired.append((py, rust))

    py_block = _stats_block(py_means)
    rust_block = _stats_block(rust_means)
    rust_block["available"] = bool(rust_means)

    sp_med = speedup_median(py_means, rust_means) if rust_means else None
    per_round = []
    if paired:
        try:
            per_round = speedup_per_round([p for p, _ in paired], [r for _, r in paired])
        except ValueError:
            per_round = []
    sp_med_rounds = median(per_round) if per_round else None
    stab_status = stability(per_round, sp_med) if sp_med else "UNSTABLE"
    rel_diff = 0.0
    if per_round and sp_med:
        rel_diff = abs(median(per_round) - sp_med) / sp_med

    codec = {
        "python": py_block,
        "rust": rust_block,
        "speedup_median": sp_med,
        "speedup_per_round": per_round,
        "speedup_median_of_rounds": sp_med_rounds,
        "stability": {
            "status": stab_status,
            "rel_diff": rel_diff,
            "threshold": STABILITY_THRESHOLD,
        },
    }

    semantic = _semantic_block(valid, workload)
    semantic_proxy_void = any(
        _dig(d, ("gate_snapshot", "semantic", "python", "proxy")) is True for d in rounds
    )
    semantic["python"]["proxy"] = semantic_proxy_void

    rounds_invalid = [
        {
            "round": d.get("round"),
            "attempt": d.get("attempt", 1),
            "reason": _invalid_reason(d),
        }
        for d in invalid
    ]

    return {
        "rounds_requested": rounds_requested,
        "rounds_valid": len(valid),
        "rounds_invalid": rounds_invalid,
        "seed": rounds[0].get("seed") if rounds else None,
        "seed_source": rounds[0].get("seed_source", SEED_SOURCE) if rounds else SEED_SOURCE,
        "gate_run_ref": rounds[0].get("gate_run_ref") if rounds else None,
        "gate_artifact": rounds[0].get("gate_artifact") if rounds else None,
        "round_files": [f"{d.get('run_id')}.json" for d in valid],
        "codec": codec,
        "semantic": semantic,
        "accuracy": _accuracy_block(valid, tolerance),
        "claim_eligible": False,  # set by aggregate() once the session status is known
        "speedup": {
            "median": sp_med,
            "per_round": per_round,
            "median_of_rounds": sp_med_rounds,
        },
        "stability": codec["stability"],
    }


def aggregate(rounds, tolerance: float = TOLERANCE_DEFAULT, *,
              generated_utc: str | None = None, gate_integrity=None,
              artifacts=None, host_alias: str | None = None,
              status: str | None = None, aborted_reason: str | None = None) -> dict:
    """Aggregate per-round docs into a ``postfix-parity-v1`` summary (§5/§7.2).

    Pure function of its inputs: calling it twice on equal inputs yields equal
    dicts. Neighbouring workloads (``short``/``long``) are grouped automatically.
    The CLI injects the measured facts it owns: ``gate_integrity=(pre, post)``
    snapshots (r2 item 2), the measured ``artifacts`` list (r2 item 3), and the
    final ``status``/``aborted_reason`` on abort (r2 item 5 — only real rounds
    are ever aggregated, never a synthetic stub).
    """
    rounds = list(rounds)
    for doc in rounds:
        att = doc.get("attempt", 1)
        if att not in (1, 2):
            raise ProtocolError(
                f"round {doc.get('round')} has attempt={att}; at most one retry "
                "(attempt 1 or 2) is permitted (§6.5)"
            )
        if doc.get("schema") not in (None, SCHEMA_TIMING):
            raise ProtocolError(
                f"round doc schema {doc.get('schema')!r} is not {SCHEMA_TIMING!r}"
            )

    if rounds:
        host_alias = host_alias or rounds[0].get("host_alias", "mac")
        host_platform = rounds[0].get("host_platform", HOST_PLATFORM.get(host_alias))
    else:
        host_alias = host_alias or "mac"
        host_platform = HOST_PLATFORM.get(host_alias, HOST_PLATFORM["mac"])

    by_workload: dict[str, list] = {}
    for doc in rounds:
        by_workload.setdefault(doc.get("workload", "short"), []).append(doc)

    workloads = {}
    for wl, docs in by_workload.items():
        workloads[wl] = _workload_block(docs, wl, tolerance)
    # Ensure a stable key order for both standard workloads when present.
    workloads = {k: workloads[k] for k in ("short", "long") if k in workloads} or workloads

    all_valid = all(w["rounds_valid"] >= MIN_ROUNDS for w in workloads.values()) if workloads else False
    final_status = status or ("COMPLETE" if all_valid else "INSUFFICIENT_N")
    # §7.2 claim_eligible: rounds_valid >= 5 AND status COMPLETE AND no voiding proxy.
    for w in workloads.values():
        w["claim_eligible"] = bool(
            w["rounds_valid"] >= MIN_ROUNDS and final_status == "COMPLETE"
            and not w["semantic"]["python"]["proxy"]
        )

    if generated_utc is None:
        # Deterministic default keeps aggregate() pure; the CLI injects the
        # wall clock explicitly.
        fins = [d.get("finished_utc") for d in rounds if d.get("finished_utc")]
        generated_utc = max(fins) if fins else None

    limitations = [
        "no per-op sample arrays in the gate schema (n_ops inherited from the gate)",
        "median of round means, not of pooled samples",
        "a37 timings are non-decision-grade by default",
        "locale inherited from the host baseline; the harness adds no workaround",
        "within-round codec alternation is planned, not executed: the frozen "
        "run_bench.py has no order control (fixed python-then-rust); order.realised "
        "is null and order.not_controlled is true in every round (§4.2 deviation)",
    ]
    if gate_integrity is None:
        limitations.append(
            "gate integrity was not measured in this aggregation path; "
            "all_match_provenance/untouched_after_session are false until a measured "
            "pre/post hash pass is supplied (§6.2 step 4, VC-10)"
        )

    summary = {
        "schema": SCHEMA_PARITY,
        "generated_utc": generated_utc,
        "host_alias": host_alias,
        "host_platform": host_platform,
        "host": host_platform,
        "decision_grade": DECISION_GRADE_DEFAULT.get(host_alias, False),
        "decision_grade_basis": (
            f"{host_alias}: stable host, per rebuild-readiness-checklist §5"
            if host_alias == "mac"
            else f"{host_alias}: functional/parity by default; decision-grade only under a "
                 "user-authorized matched-condition session §4.1"
        ),
        "status": final_status,
        "scope": {
            "e3_contract": E3_CONTRACT,
            "scope_decision_ref": SCOPE_DECISION_REF,
            "semantic_claim_status": "WITHDRAWN_SCOPE_B",
        },
        "harness": _harness_block(),
        "gate_frozen": _gate_frozen_block(rounds, gate_integrity),
        "environment": _environment_block(rounds, host_alias),
        "workloads": workloads,
        "gate_reference": _gate_reference_block(rounds),
        "claims": [
            {
                "id": "codec_speedup",
                "text": "descriptive only; median of round means with IQR; not a variance claim",
                "assertable": False,
            },
            {
                "id": "semantic_1_3x",
                "text": "withdrawn under E3=B (D-007); no Rust semantic backend in frozen source",
                "assertable": False,
            },
        ],
        "limitations": limitations,
        "artifacts": list(artifacts) if artifacts else [],
    }
    if aborted_reason is not None:
        summary["aborted_reason"] = aborted_reason
    return summary


def _gate_frozen_block(rounds, integrity=None) -> dict:
    """§7.2 gate_frozen — measured, never asserted (r2 item 2).

    With ``(pre, post)`` integrity snapshots the booleans are computed from
    real hashes: ``all_match_provenance`` requires the pre pass to match the
    §2 pins (and the post pass too, when present); ``untouched_after_session``
    requires a post pass with identical pre/post hashes.
    Without measurement (pure aggregation path) both are ``False``.
    """
    if integrity is not None:
        pre, post = integrity
        artifacts = [
            {k: a[k] for k in ("file", "bytes", "sha256", "gate_passed", "exit_code")}
            for a in pre["artifacts"]
        ]
        # Provenance match is established by the pre pass; a post pass (when
        # present) must also match. "untouched" additionally needs the post pass.
        all_match = bool(pre["all_match"]) and (post is None or bool(post["all_match"]))
        untouched = False
        if post is not None:
            pre_sha = {a["file"]: a["sha256"] for a in pre["artifacts"]}
            post_sha = {a["file"]: a["sha256"] for a in post["artifacts"]}
            untouched = pre_sha == post_sha and None not in pre_sha.values()
        return {
            "all_match_provenance": all_match,
            "untouched_after_session": untouched,
            "artifacts": artifacts,
        }
    # Pure/unmeasured path (unit tests, dry-run): descriptive refs only.
    artifacts = []
    seen = set()
    for doc in rounds:
        art = doc.get("gate_artifact")
        ref = doc.get("gate_run_ref")
        if not art or art in seen:
            continue
        seen.add(art)
        artifacts.append({
            "file": art,
            "bytes": None,
            "sha256": ref,
            "gate_passed": False,
            "exit_code": E6_GATE_EXIT_CODE,
        })
    return {
        "all_match_provenance": False,
        "untouched_after_session": False,
        "artifacts": artifacts,
    }


def _environment_block(rounds, host_alias) -> dict:
    env0 = (rounds[0].get("environment") if rounds else {}) or {}
    return {
        "python": env0.get("python", HOST_PYTHON.get(host_alias)),
        "os": env0.get("platform", HOST_PLATFORM.get(host_alias)),
        "accuracy_tolerance": env0.get("accuracy_tolerance", TOLERANCE_DEFAULT),
        "use_rust_env": env0.get("use_rust_env", None),
        "proxy_vars_unset": env0.get("proxy_vars_unset", True),
        "wheel_sha256": env0.get("wheel_sha256", {"memdio_rs": None, "memdio": None}),
        "source_rev": _git_rev(),
        "locale": os.environ.get("LC_ALL", "inherited"),
        "fresh_instance": None,
        "instance_nonce": None,
    }


def _gate_reference_block(rounds) -> dict:
    """Descriptive single-run values copied verbatim (§3 CC-3). Never pooled."""
    values = {}
    for doc in rounds:
        wl = doc.get("workload", "short")
        snap = doc.get("gate_snapshot", {}) or {}
        codec = snap.get("codec", {}) or {}
        sem = snap.get("semantic", {}) or {}
        if wl in values:
            continue
        values[wl] = {
            "codec_speedup": (codec.get("speedup") if isinstance(codec, dict) else None),
            "python_codec_mean_ms": _dig(codec, ("python", "mean_ms")),
            "rust_codec_mean_ms": _dig(codec, ("rust", "mean_ms")),
            "python_semantic_mean_ms": _dig(sem, ("python", "mean_ms")),
            "semantic_rust_available": bool(_dig(sem, ("rust", "available"), False)),
        }
    return {
        "label": "descriptive_single_run",
        "note": "Frozen E6 values, copied verbatim. Not a claim. Not pooled with repeats.",
        "values": values,
    }


# --------------------------------------------------------------------------
# §6.2 — exit-code mapping
# --------------------------------------------------------------------------

def exit_code(rounds_valid: int, rounds_requested: int, aborted_reason=None) -> int:
    """Map session outcome to the repeat harness exit code (§6.2).

    ``0`` all requested valid; ``3`` some invalid but >= 5 valid; ``4``
    insufficient N (< 5 valid); ``5`` integrity/environment abort. These are
    disjoint from the gate's {0,1,2}.
    """
    if aborted_reason is not None:
        return EXIT_ABORT
    if rounds_valid >= MIN_ROUNDS and rounds_valid >= rounds_requested:
        return EXIT_OK
    if rounds_valid >= MIN_ROUNDS:
        return EXIT_PARTIAL
    return EXIT_INSUFFICIENT_N


# --------------------------------------------------------------------------
# §6.4 — cross-host ratio refusal
# --------------------------------------------------------------------------

def cross_host_ratio(summary_a, summary_b):
    """Refuse to compute a ratio spanning two hosts (§6.4).

    Speedups are always within one ``(host, workload)`` cell. This function
    exists only to make the refusal explicit and machine-checkable.
    """
    host_a = summary_a.get("host_alias") if isinstance(summary_a, dict) else None
    host_b = summary_b.get("host_alias") if isinstance(summary_b, dict) else None
    raise ProtocolError(
        "cross-host ratios are out of scope (protocol \u00a76.4): "
        f"refusing to divide host {host_a!r} by host {host_b!r}; speedup is within "
        "one (host, workload) cell only"
    )


# Name used by the test suite (plan §6.4 wording).
refuses_cross_host_ratio = cross_host_ratio


# --------------------------------------------------------------------------
# §6.1 / §6.3 / §6.5 — preflight, attestation, environment (I/O)
# --------------------------------------------------------------------------

def read_attestation(path) -> dict:
    """Load and shape-check the remote attestation file (§6.3).

    The file is produced on the remote host by the provisioning step and must
    contain ``{platform, python, nonce, created_utc, workdir_kind}``. A local
    run has no such file and therefore fails here.
    """
    p = Path(path)
    if not p.is_file():
        raise ProtocolError(f"attestation file not found: {p} (local execution is refused, §6.3)")
    try:
        data = json.loads(p.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        raise ProtocolError(f"attestation file unreadable: {exc}") from exc
    required = ("platform", "python", "nonce", "created_utc", "workdir_kind")
    missing = [k for k in required if k not in data]
    if missing:
        raise ProtocolError(f"attestation missing keys: {missing}")
    if data.get("workdir_kind") != "remote-$WORK":
        raise ProtocolError(
            "attestation workdir_kind must be 'remote-$WORK'; a local run is refused (§6.3)"
        )
    return data


def preflight(host: str, workload: str, *, gate_dir, attestation, workdir=None) -> str | None:
    """Run all §6.2-step-1 / §4.4 checks. Returns an abort reason or ``None``.

    Any non-``None`` return is a session abort (exit code 5). This never runs a
    benchmark; it only reads pinned files and the environment.
    """
    if host not in HOST_PLATFORM:
        return f"unknown host {host!r}"
    if workload not in WORKLOAD_PARAMS:
        return f"unknown workload {workload!r}"

    # CC-1: all four gate artifacts must match the §2 provenance pins.
    snapshot = gate_integrity_snapshot(gate_dir)
    if not snapshot["all_match"]:
        bad = [a["file"] for a in snapshot["artifacts"] if not a["matches_pin"]]
        return f"GATE_REF_MISMATCH: gate artifacts do not match provenance: {bad}"

    # r2 item 7: the run_bench.py MD5 pin is verified before any round.
    pin_abort = verify_run_bench_pin()
    if pin_abort is not None:
        return pin_abort

    # Attestation: refuse local execution (§6.3).
    try:
        att = read_attestation(attestation)
    except ProtocolError as exc:
        return f"ATTESTATION: {exc}"
    if att.get("platform") != HOST_PLATFORM[host]:
        return f"PLATFORM_MISMATCH: attestation {att.get('platform')!r} != {HOST_PLATFORM[host]!r}"
    if att.get("python") != HOST_PYTHON[host]:
        return f"PYTHON_MISMATCH: attestation {att.get('python')!r} != {HOST_PYTHON[host]!r}"

    # Environment (§4.4): enforced; the tolerance must be explicit (r2 item 8).
    return check_round_env()


def _sha256_of_file_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _md5_of_file(path: Path) -> str:
    try:
        h = hashlib.md5()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return "unavailable"


def verify_run_bench_pin() -> str | None:
    """§7.1 / r2 item 7: the run_bench.py MD5 pin is verified, not just emitted."""
    measured = _md5_of_file(_repo_path(RUN_BENCH_PATH))
    if measured != RUN_BENCH_MD5:
        return (f"RUN_BENCH_PIN_MISMATCH: {RUN_BENCH_PATH} md5 {measured}, "
                f"expected {RUN_BENCH_MD5}")
    return None


def gate_integrity_snapshot(gate_dir) -> dict:
    """Measure all four frozen gate artifacts (CC-1, §6.2 steps 1 and 4).

    Returns per-artifact bytes/sha256 plus ``all_match`` against the §2 pins.
    Called pre-session and re-hashed post-session so VC-10 is falsifiable
    (r2 item 2). ``gate_passed`` is read from the artifact itself; the E6
    exit code is the documented descriptive constant (the gate JSON carries
    no exit-code field).
    """
    artifacts = []
    all_match = True
    for key in (("mac", "short"), ("mac", "long"), ("a37", "short"), ("a37", "long")):
        rel = GATE_ARTIFACT[key]
        path = Path(gate_dir) / Path(rel).name
        try:
            data = path.read_bytes()
            digest = _sha256_of_file_bytes(data)
            size = len(data)
            try:
                passed = json.loads(data).get("gate", {}).get("passed")
            except (json.JSONDecodeError, UnicodeDecodeError):
                passed = None
        except OSError:
            digest, size, passed = None, None, None
        matches = digest == GATE_SHA256[key]
        all_match = all_match and matches
        artifacts.append({
            "file": rel,
            "bytes": size,
            "sha256": digest,
            "gate_passed": passed,
            "exit_code": E6_GATE_EXIT_CODE,
            "matches_pin": matches,
        })
    return {"artifacts": artifacts, "all_match": all_match}


def _source_hashes_pins(workdir) -> dict:
    """Wheel SHA256 pins from postfix-SOURCE_HASHES.txt, when available."""
    candidates = [
        Path(workdir) / "postfix-SOURCE_HASHES.txt",
        _repo_path(SOURCE_HASHES_RELPATH),
    ]
    pins: dict = {}
    for cand in candidates:
        try:
            text = cand.read_text()
        except OSError:
            continue
        for line in text.splitlines():
            m = re.search(r"`([^`]+\.whl)`.*?SHA256\s*`([0-9a-f]{64})`", line)
            if m:
                pins.setdefault(m.group(1), m.group(2))
        if pins:
            break
    return pins


def collect_wheel_hashes(host: str, workdir) -> tuple[dict | None, str | None]:
    """Measure the staged wheel set (VC-8, §7.2 environment.wheel_sha256).

    Wheels are inputs staged by the runbook (``$WORK/wheels/``). The native
    wheel must match the host's platform tag and CPython minor; the pure
    wheel is ``py3-none-any``. Measured hashes are cross-checked against
    postfix-SOURCE_HASHES.txt pins when that manifest is available. A missing
    or ambiguous wheel set aborts: VC-8 must never be unevaluable (r2 item 6).
    """
    cp_tag = "cp" + "".join(HOST_PYTHON[host].split(".")[:2])  # 3.12.13 -> cp312
    plat_tags = ("macosx", "arm64") if host == "mac" else ("manylinux", "x86_64")
    search_dirs = [Path(workdir) / "wheels", Path(workdir)]
    natives, pures = [], []
    for d in search_dirs:
        if not d.is_dir():
            continue
        for whl in sorted(d.glob("*.whl")):
            name = whl.name
            if name.startswith("memdio_rs-"):
                if cp_tag in name and all(t in name for t in plat_tags):
                    natives.append(whl)
            elif name.startswith("memdio-") and "py3-none-any" in name:
                pures.append(whl)
    natives = sorted(set(natives))
    pures = sorted(set(pures))
    if len(natives) != 1 or len(pures) != 1:
        return None, (f"WHEEL_SET_MISSING: expected exactly one {cp_tag} native wheel "
                      f"({'/'.join(plat_tags)}) and one py3-none-any pure wheel staged "
                      f"under {workdir}; found {len(natives)} native, {len(pures)} pure")
    pins = _source_hashes_pins(workdir)
    hashes = {}
    for label, whl in (("memdio_rs", natives[0]), ("memdio", pures[0])):
        digest = _sha256_of_file(whl)
        pin = pins.get(whl.name)
        if pin is not None and pin != digest:
            return None, (f"WHEEL_HASH_MISMATCH: {whl.name} hashes {digest}, "
                          f"postfix-SOURCE_HASHES.txt pins {pin}")
        hashes[label] = digest
    return hashes, None


def check_round_env() -> str | None:
    """§4.4 environment, enforced (never normalised) — r2 item 8.

    The tolerance must be *explicitly* set to 0.25 (the gate ran with it
    explicit); MEMDIO_USE_RUST and every proxy variable must be unset.
    """
    if os.environ.get("MEMDIO_ACCURACY_TOLERANCE") != str(TOLERANCE_DEFAULT):
        return ("TOLERANCE_MISMATCH: MEMDIO_ACCURACY_TOLERANCE must be explicitly "
                "set to 0.25 (§4.4)")
    if "MEMDIO_USE_RUST" in os.environ:
        return "USE_RUST_SET: MEMDIO_USE_RUST must be unset"
    set_proxies = [v for v in PROXY_VARS if os.environ.get(v)]
    if set_proxies:
        return f"PROXY_SET: {set_proxies} must be unset"
    return None


def _relpath(path: Path, base: Path) -> str:
    try:
        return str(Path(path).relative_to(base))
    except ValueError:
        return Path(path).name


def _artifact_entry(path: Path, base: Path, host_alias: str, workload: str,
                    role: str, generated_utc: str) -> dict:
    """One measured summary ``artifacts[]`` entry (§7.2: bytes+sha256)."""
    p = Path(path)
    return {
        "file": _relpath(p, base),
        "bytes": p.stat().st_size,
        "sha256": _sha256_of_file(p),
        "host_alias": host_alias,
        "workload": workload,
        "role": role,
        "generated_utc": generated_utc,
    }


def _append_manifest(out: Path, lines: list) -> str:
    """Append §7.4 lines to postfix-MANIFEST.txt (never rewritten); return its hash."""
    mp = Path(out) / "postfix-MANIFEST.txt"
    with open(mp, "a", encoding="ascii") as fh:
        for ln in lines:
            fh.write(ln + "\n")
    return _sha256_of_file(mp)


def _write_summary_bundle(summary: dict, out: Path, base: Path, host: str,
                          workload: str, arts: list, ts: str) -> tuple[str, int]:
    """Write summary JSON + §7.3 Markdown, append §7.4 manifest lines.

    Shared by the complete and the aborted path: an aborted session is a record
    (§6.5), so its real artifacts are manifested exactly like a complete one.
    Returns (manifest sha256, number of lines appended).
    """
    summary_path = out / f"postfix-parity-{host}.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    gen = summary.get("generated_utc") or ts
    mlines = [manifest_line(sha256=a["sha256"], size_bytes=a["bytes"], path=a["file"],
                            host_alias=host, workload=workload, role=a["role"],
                            generated_utc=gen) for a in arts]
    mlines.append(manifest_line(sha256=_sha256_of_file(summary_path),
                                size_bytes=summary_path.stat().st_size,
                                path=_relpath(summary_path, base),
                                host_alias=host, workload=workload,
                                role="summary", generated_utc=gen))
    md_path = out / "postfix-parity-summary.md"
    md_path.write_text(render_summary_md(summary, manifest_lines=mlines) + "\n")
    mlines.append(manifest_line(sha256=_sha256_of_file(md_path),
                                size_bytes=md_path.stat().st_size,
                                path=_relpath(md_path, base),
                                host_alias=host, workload=workload,
                                role="summary", generated_utc=gen))
    return _append_manifest(out, mlines), len(mlines)


# --------------------------------------------------------------------------
# §7.1 / §7.4 — envelope + manifest construction (pure)
# --------------------------------------------------------------------------

def build_timing_envelope(*, host_alias, workload, round_no, rounds_total, seed,
                          gate_run_ref, gate_artifact, gate_snapshot,
                          python_version, platform_str, wheel_sha256=None,
                          backend=None, started_utc=None, finished_utc=None,
                          attempt=1, valid=None, invalid_reason=None,
                          exit_code_val=1, order=None, env_measured=None,
                          workdir_kind="remote-$WORK", order_controlled=False,
                          order_realised=None) -> dict:
    """Assemble a ``postfix-timing-v1`` per-round envelope (§7.1).

    ``env_measured`` carries the *observed* operator environment (r2 item 8):
    when supplied, its values are recorded verbatim instead of the compliant
    defaults used by the synthetic provider. ``order`` records the planned
    alternation plus ``realised``/``controlled``/``not_controlled`` so the
    envelope never claims an execution order that did not happen (r2 item 1).
    Attempt 2 gets a distinct ``run_id`` so the original file is kept (§6.5).
    """
    params = WORKLOAD_PARAMS.get(workload, {"roundtrips": 20, "semantic_memories": 20})
    measured = env_measured or {}
    env0 = {
        "python": python_version,
        "platform": platform_str,
        "accuracy_tolerance": measured.get("accuracy_tolerance", TOLERANCE_DEFAULT),
        "use_rust_env": measured.get("use_rust_env", None),
        "proxy_vars_unset": measured.get("proxy_vars_unset", True),
        "workdir_kind": measured.get("workdir_kind", workdir_kind),
        "wheel_sha256": wheel_sha256 or {"memdio_rs": None, "memdio": None},
        "backend": backend or {"active": "rust", "rust_active": True, "rust_reason": None},
    }
    ord0 = dict(order or {"codec": codec_order(round_no), "semantic": semantic_order(round_no)})
    ord0.setdefault("realised", order_realised)
    ord0.setdefault("controlled", order_controlled)
    ord0.setdefault("not_controlled", not order_controlled)
    run_id = f"postfix-timing-{host_alias}-{workload}-r{round_no:02d}"
    if attempt and attempt > 1:
        run_id += f"-a{attempt}"
    doc = {
        "schema": SCHEMA_TIMING,
        "run_id": run_id,
        "host_alias": host_alias,
        "host_platform": platform_str,
        "workload": workload,
        "workload_params": {"roundtrips": params["roundtrips"],
                            "semantic_memories": params["semantic_memories"]},
        "round": round_no,
        "rounds_total": rounds_total,
        "attempt": attempt,
        "started_utc": started_utc,
        "finished_utc": finished_utc,
        "wall_s": _wall_seconds(started_utc, finished_utc),
        "order": ord0,
        "seed": seed,
        "seed_source": SEED_SOURCE,
        "gate_run_ref": gate_run_ref,
        "gate_artifact": gate_artifact,
        "harness": _harness_block(),
        "environment": env0,
        "valid": round_is_valid({"gate_snapshot": gate_snapshot,
                                 "environment": env0,
                                 "exit_code": exit_code_val}) if valid is None else valid,
        "invalid_reason": invalid_reason,
        "exit_code": exit_code_val,
        "gate_snapshot": gate_snapshot,
    }
    return doc


def _wall_seconds(started, finished):
    try:
        s = datetime.strptime(started, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        f = datetime.strptime(finished, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        return (f - s).total_seconds()
    except (TypeError, ValueError):
        return 0.0


def manifest_line(*, sha256, size_bytes, path, host_alias, workload, role, generated_utc) -> str:
    """One ``postfix-MANIFEST.txt`` line (§7.4). ``role`` is ``rNN`` or ``summary``."""
    return f"{sha256}  {size_bytes}  {path}  {host_alias}  {workload}  {role}  {generated_utc}"


# --------------------------------------------------------------------------
# Synthetic timing provider (for --dry-run only; never a real benchmark)
# --------------------------------------------------------------------------

def synthetic_gate_snapshot(*, seed: int, round_no: int, workload: str,
                            host_alias: str = "mac") -> dict:
    """A deterministic, synthetically-generated gate-format snapshot.

    No benchmark is run. Values are derived from the seed and round number so
    a dry-run is byte-stable and exercises the whole aggregation path.
    """
    rnd = random.Random((int(seed) << 8) ^ (round_no * 2654435761) ^ hash(workload) & 0xFFFFFFFF)
    base = 3.2 if host_alias == "mac" else 11.8
    py = base + rnd.uniform(-0.2, 0.2)
    rust = py / (1.0 + rnd.uniform(0.0, 0.05))  # rust slightly faster
    sem = 2.1 + rnd.uniform(-0.1, 0.1)
    return {
        "backend": {"active": "rust", "python": "python", "rust_active": True,
                    "rust_reason": None},
        "tolerance": TOLERANCE_DEFAULT,
        "codec": {
            "python": {"n_ops": OPS_PER_ROUND, "mean_ms": py, "p50": py, "p95": py * 1.1,
                       "accuracy": 1.0, "wrong_fraction": 0.0, "decode_errors": 0,
                       "available": True, "samples": 4},
            "rust": {"n_ops": OPS_PER_ROUND, "mean_ms": rust, "p50": rust, "p95": rust * 1.1,
                     "accuracy": 1.0, "wrong_fraction": 0.0, "decode_errors": 0,
                     "available": True, "samples": 4},
            "speedup": py / rust,
        },
        "semantic": {
            "python": {"mean_ms": sem, "proxy": False, "n_memories": WORKLOAD_PARAMS[workload]["semantic_memories"]},
            "rust": {"available": False, "proxy": False,
                     "reason": "no Rust semantic backend in frozen source (62096dd)"},
        },
        "gate": {"passed": False, "failures": ["deferred"], "checks": {}},
    }


def synthetic_round(*, host_alias, workload, round_no, rounds_total, seed,
                    gate_run_ref, gate_artifact) -> dict:
    """Build a full postfix-timing-v1 envelope from the synthetic provider."""
    ts = _utc_now()
    snap = synthetic_gate_snapshot(seed=seed, round_no=round_no, workload=workload,
                                   host_alias=host_alias)
    return build_timing_envelope(
        host_alias=host_alias, workload=workload, round_no=round_no,
        rounds_total=rounds_total, seed=seed, gate_run_ref=gate_run_ref,
        gate_artifact=gate_artifact, gate_snapshot=snap,
        python_version=HOST_PYTHON[host_alias], platform_str=HOST_PLATFORM[host_alias],
        started_utc=ts, finished_utc=ts, exit_code_val=1,
    )


def run_round(host_alias, workload, round_no, *, gate_artifact, gate_run_ref, seed,
              workdir, out_dir, rounds_total=DEFAULT_ROUNDS, attempt=1,
              wheel_sha256=None, workdir_kind="remote-$WORK"):
    """Run ``run_bench.py`` once and wrap its JSON in a postfix-timing-v1 doc.

    This is the ONLY function that shells out to a benchmark and is never
    called by ``--dry-run`` or ``--selftest``. Under the E3=B contract a valid
    round must exit 1; exit 0 raises ``GATE_CONTRACT_CHANGED`` and exit 2 marks
    the round invalid (retained, never imputed).

    The operator environment is ENFORCED, not normalised (r2 item 8): a
    non-conforming environment aborts the session instead of being repaired
    and then recorded as compliant. The measured wheel set (r2 item 6) and
    the honest order record (r2 item 1) are stamped into the envelope.
    """
    import subprocess
    env_abort = check_round_env()
    if env_abort is not None:
        raise ProtocolError(f"ENV_NONCONFORMING: {env_abort}")
    params = WORKLOAD_PARAMS[workload]
    round_dir = Path(out_dir) / f"raw-{host_alias}-{workload}-r{round_no:02d}-a{attempt}"
    round_dir.mkdir(parents=True, exist_ok=True)
    started = _utc_now()
    env = dict(os.environ)  # unmodified: compliance was just enforced
    cmd = [
        sys.executable, RUN_BENCH_PATH,
        "--roundtrips", str(params["roundtrips"]),
        "--semantic-memories", str(params["semantic_memories"]),
        "--out-dir", str(round_dir),
    ]
    proc = subprocess.run(cmd, cwd=str(workdir), env=env, capture_output=True, text=True)
    finished = _utc_now()
    json_path = round_dir / "bench_gate.json"
    try:
        snap = json.loads(json_path.read_text())
        parse_ok = True
    except (OSError, json.JSONDecodeError):
        snap = {}
        parse_ok = False

    ec = proc.returncode
    valid, reason = True, None
    if ec == 0:
        raise ProtocolError(
            "GATE_CONTRACT_CHANGED: run_bench exited 0 (gate passed) under E3=B, "
            "which expects exit 1; aborting the session (§6.5)"
        )
    if ec == 2 or not parse_ok:
        valid, reason = False, "bench_exit_2" if ec == 2 else "unparseable_json"

    env_measured = {
        "accuracy_tolerance": float(os.environ["MEMDIO_ACCURACY_TOLERANCE"]),
        "use_rust_env": os.environ.get("MEMDIO_USE_RUST"),
        "proxy_vars_unset": not any(os.environ.get(v) for v in PROXY_VARS),
        "workdir_kind": workdir_kind,
    }
    return build_timing_envelope(
        host_alias=host_alias, workload=workload, round_no=round_no,
        rounds_total=rounds_total, seed=seed, gate_run_ref=gate_run_ref,
        gate_artifact=gate_artifact, gate_snapshot=snap,
        python_version=_platform.python_version(),
        platform_str=_platform.platform(),
        backend=snap.get("backend"),
        started_utc=started, finished_utc=finished,
        attempt=attempt, valid=valid, invalid_reason=reason, exit_code_val=ec,
        wheel_sha256=wheel_sha256, env_measured=env_measured,
        workdir_kind=workdir_kind, order_controlled=False,
    )


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# --------------------------------------------------------------------------
# Dry-run pipeline (synthetic timing provider only)
# --------------------------------------------------------------------------

def dry_run(host: str, workload: str, rounds: int, seed_value: int, out_dir) -> dict:
    """Emit per-round envelopes and a per-host summary from a synthetic provider.

    Writes into ``out_dir`` and returns the summary. Runs no benchmark, reads no
    remote host, and needs no attestation — it exists so the whole pipeline is
    locally testable. Gate integrity is unmeasured here (booleans stay False)
    and the alternation limitation applies: synthetic output is pipeline
    evidence, never measurement evidence.
    """
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    gate_ref = GATE_SHA256[(host, workload)]
    gate_art = GATE_ARTIFACT[(host, workload)]
    ts = _utc_now()
    documents = [
        synthetic_round(host_alias=host, workload=workload, round_no=r,
                        rounds_total=rounds, seed=seed_value,
                        gate_run_ref=gate_ref, gate_artifact=gate_art)
        for r in range(1, rounds + 1)
    ]
    artifacts = []
    for doc in documents:
        p = out / f"{doc['run_id']}.json"
        p.write_text(json.dumps(doc, indent=2) + "\n")
        artifacts.append(_artifact_entry(p, out, host, workload, f"r{doc['round']:02d}", ts))

    summary = aggregate(documents, generated_utc=_utc_now(), artifacts=artifacts,
                        host_alias=host)
    summary_path = out / f"postfix-parity-{host}.json"
    summary_path.write_text(json.dumps(summary, indent=2) + "\n")
    gen = summary.get("generated_utc") or ts
    mlines = [manifest_line(sha256=a["sha256"], size_bytes=a["bytes"], path=a["file"],
                            host_alias=host, workload=workload, role=a["role"],
                            generated_utc=gen) for a in artifacts]
    mlines.append(manifest_line(sha256=_sha256_of_file(summary_path),
                                size_bytes=summary_path.stat().st_size,
                                path=_relpath(summary_path, out),
                                host_alias=host, workload=workload,
                                role="summary", generated_utc=gen))
    md_path = out / "postfix-parity-summary.md"
    md_path.write_text(render_summary_md(summary, manifest_lines=mlines) + "\n")
    mlines.append(manifest_line(sha256=_sha256_of_file(md_path),
                                size_bytes=md_path.stat().st_size,
                                path=_relpath(md_path, out),
                                host_alias=host, workload=workload,
                                role="summary", generated_utc=gen))
    _append_manifest(out, mlines)
    return summary


def render_summary_md(summary: dict, manifest_lines=None) -> str:
    """Render the nine required §7.3 Markdown sections, in order (r2 item 9).

    ``manifest_lines`` are the exact lines appended to postfix-MANIFEST.txt
    (injected by the CLI so §7.3 item 9 shows the same lines).
    """
    env = summary.get("environment", {})
    harness = summary.get("harness", {})
    gf = summary.get("gate_frozen", {})
    workloads = summary.get("workloads", {})
    lines = ["# Postfix parity summary", ""]

    lines.append("## Header")
    lines.append(f"- generated UTC: {summary.get('generated_utc')}")
    lines.append(f"- host: {summary.get('host_alias')} ({summary.get('host_platform')})")
    lines.append(f"- interpreter: {env.get('python')}")
    lines.append(f"- decision_grade: {summary.get('decision_grade')} "
                 f"({summary.get('decision_grade_basis')})")
    lines.append(f"- frozen source rev: {env.get('source_rev')}")
    wheels = env.get("wheel_sha256") or {}
    lines.append(f"- wheel SHA256: memdio_rs={wheels.get('memdio_rs')} "
                 f"memdio={wheels.get('memdio')}")
    lines.append(f"- harness commit: {harness.get('script_commit')}; "
                 f"run_bench.py MD5: {harness.get('run_bench_md5')}")
    lines.append(f"- status: {summary.get('status')}")
    if summary.get("aborted_reason"):
        lines.append(f"- aborted_reason: {summary['aborted_reason']}")
    lines.append("")

    lines.append("## Frozen E6 reference")
    for a in gf.get("artifacts", []):
        lines.append(f"- {a.get('file')}: sha256 {a.get('sha256')} ({a.get('bytes')} B); "
                     f"gate_passed={a.get('gate_passed')}, exit_code={a.get('exit_code')} "
                     "(descriptive single-run)")
    lines.append(f"- all_match_provenance: {gf.get('all_match_provenance')}; "
                 f"untouched_after_session: {gf.get('untouched_after_session')}")
    lines.append("- These are descriptive single-run values from the E6 gate; they are not a "
                 "variance estimate and not a speedup claim (`provenance.md` §Disclosed caveats).")
    lines.append("")

    lines.append("## Method")
    for wl, block in workloads.items():
        lines.append(f"- {wl}: rounds_valid={block['rounds_valid']}/"
                     f"{block['rounds_requested']}, seed={block['seed']} "
                     f"({block.get('seed_source')})")
    lines.append("- within-round alternation: planned odd=[python,rust], even=[rust,python]; "
                 "semantic=[python]. Executed order is fixed python-then-rust in the frozen "
                 "run_bench.py (no order control): order.realised=null, "
                 "order.not_controlled=true in every round.")
    lines.append("- statistic: median_of_round_mean_ms; quantile_method: linear_type7; "
                 f"stability threshold {STABILITY_THRESHOLD}")
    lines.append("")

    lines.append("## Results")
    lines.append("| workload | backend | n | total_ops | median ms | IQR | "
                 "IQR-clipped min-max | mean ms (desc.) |")
    lines.append("|---|---|---:|---:|---:|---|---|---:|")
    for wl, block in workloads.items():
        for side in ("python", "rust"):
            b = block["codec"][side]
            if b.get("n", 0) == 0:
                continue
            lines.append(
                f"| {wl} | codec {side} | {b['n']} | {b['total_ops']} | "
                f"{_fmt(b['median_ms'])} | {_fmt_pair(b['iqr'])} | "
                f"{_fmt_pair(b['iqr_clipped_ms'])} | {_fmt(b['mean_ms'])} |"
            )
        sem = block["semantic"]["python"]
        if sem.get("n", 0):
            lines.append(
                f"| {wl} | semantic python | {sem['n']} | {sem['total_ops']} | "
                f"{_fmt(sem['median_ms'])} | {_fmt_pair(sem['iqr'])} | "
                f"{_fmt_pair(sem['iqr_clipped_ms'])} | {_fmt(sem['mean_ms'])} |"
            )
    lines.append("")

    lines.append("## Speedup")
    for wl, block in workloads.items():
        sp = block["codec"]
        pr = sp.get("speedup_per_round") or []
        rng = f"[{_fmt(min(pr))}, {_fmt(max(pr))}]" if pr else "n/a"
        lines.append(f"- {wl}: speedup_median={_fmt(sp['speedup_median'])}, "
                     f"per-round range={rng}, stability={sp['stability']['status']}")
    lines.append("- Codec speedup is a separate, clearly labelled claim and is never presented "
                 "as the semantic claim (`plans/phase4-bench-parity.md` §4 clause 6).")
    lines.append("")

    lines.append("## Parity ledger")
    for wl, block in workloads.items():
        acc = block["accuracy"]
        for side in ("python", "rust"):
            s = acc[side]
            lines.append(f"- {wl} {side}: status={s['status']}, "
                         f"wrong_fraction_max={_fmt(s['wrong_fraction_max'])}, "
                         f"decode_errors_total={s['decode_errors_total']}")
        for dv in acc.get("known_divergences", []):
            lines.append(f"- divergence: round={dv.get('round')} backend={dv.get('backend')} "
                         f"sample_class={dv.get('sample_class')} "
                         f"wrong_fraction={_fmt(dv.get('wrong_fraction'))}")
        lines.append(f"- {wl}: rule=\"{acc['rule']}\"")
    lines.append("")

    lines.append("## Claim status")
    sem_status = summary.get("scope", {}).get("semantic_claim_status")
    unstable = any(b["codec"]["stability"]["status"] == "UNSTABLE"
                   for b in workloads.values())
    suffix = " UNSTABLE" if unstable else ""
    lines.append(f"- semantic_1_3x: {sem_status}{suffix} ({SCOPE_DECISION_REF})")
    lines.append("")

    lines.append("## Limitations and non-claims")
    for lim in summary.get("limitations", []):
        lines.append(f"- {lim}")
    lines.append("")

    lines.append("## Artifact manifest")
    if manifest_lines:
        for ln in manifest_lines:
            lines.append(f"    {ln}")
    else:
        for art in summary.get("artifacts", []):
            lines.append(f"- {art.get('file')} ({art.get('bytes')} B, "
                         f"sha256 {art.get('sha256')})")
    return "\n".join(lines)


def _fmt(x):
    return "n/a" if x is None else f"{x:.6g}"


def _fmt_pair(xs):
    if not xs:
        return "n/a"
    return "[" + ", ".join(_fmt(x) for x in xs) + "]"


# --------------------------------------------------------------------------
# --selftest : assert the pure-function invariants (no filesystem, no I/O)
# --------------------------------------------------------------------------

def _selftest() -> None:
    # Numeric expectations are numpy-verified type-7 values.
    assert median([3.0, 1.0, 2.0]) == 2.0
    assert median([4.0, 1.0, 3.0, 2.0]) == 2.5
    xs = [3.0, 1.0, 2.0]
    median(xs)
    assert xs == [3.0, 1.0, 2.0], "median must not mutate its input"

    assert quantile_type7([1, 2, 3, 4, 5], 0.25) == 2.0
    assert abs(quantile_type7([1, 2, 3, 4], 0.25) - 1.75) < 1e-12
    assert abs(quantile_type7([1, 2, 3, 4], 0.75) - 3.25) < 1e-12
    # numpy.percentile([1..7], [25,75]) == [2.5, 5.5]
    assert iqr_bounds([1, 2, 3, 4, 5, 6, 7]) == (2.5, 5.5)
    # Plan §5.6 formula: [max(min,Q1-1.5IQR), min(max,Q3+1.5IQR)]
    lo, hi = clipped_range([1, 2, 3, 4, 100])
    assert lo == 1.0 and abs(hi - 7.0) < 1e-12

    assert derive_seed(b"abc") == int(hashlib.sha256(b"abc").hexdigest()[:8], 16)
    assert 0 <= derive_seed(b"x") < 2 ** 32
    assert derive_seed(b"abc") != derive_seed(b"abd")
    assert seed_source() == "sha256(gate_artifact)[:8]"

    assert codec_order(1) == ["python", "rust"]
    assert codec_order(2) == ["rust", "python"]
    assert semantic_order(9) == ["python"]

    cells = ["mac-short", "mac-long", "a37-short", "a37-long"]
    assert shuffle_cells(cells, 42) == shuffle_cells(cells, 42)
    assert sorted(shuffle_cells(cells, 42)) == sorted(cells)

    assert abs(speedup_median([2.0, 4.0], [1.0, 1.0]) - 3.0) < 1e-12
    assert speedup_median([1.0], [0.0]) is None
    assert speedup_per_round([2.0, 6.0], [1.0, 2.0]) == [2.0, 3.0]
    try:
        speedup_per_round([2.0], [1.0, 1.0])
        raise AssertionError("length mismatch must raise")
    except ValueError:
        pass
    assert stability([2.0, 3.0], 2.5) == "STABLE"
    assert stability([2.0, 4.0], 2.5) == "UNSTABLE"

    assert exit_code(7, 7) == EXIT_OK
    assert exit_code(5, 7) == EXIT_PARTIAL
    assert exit_code(4, 7) == EXIT_INSUFFICIENT_N
    assert exit_code(0, 7, aborted_reason="gate_mismatch") == EXIT_ABORT

    # Aggregate is a pure function of its input.
    doc = synthetic_round(host_alias="mac", workload="short", round_no=1, rounds_total=6,
                          seed=derive_seed(b"gate"), gate_run_ref=GATE_SHA256[("mac", "short")],
                          gate_artifact=GATE_ARTIFACT[("mac", "short")])
    docs = [dict(doc, round=r) for r in range(1, 7)]
    a1 = aggregate([dict(d) for d in docs])
    a2 = aggregate([dict(d) for d in docs])
    assert a1 == a2, "aggregate must be deterministic for equal inputs"
    assert a1["schema"] == SCHEMA_PARITY
    assert a1["workloads"]["short"]["codec"]["python"]["statistic"] == "median_of_round_mean_ms"
    assert a1["workloads"]["short"]["codec"]["python"]["quantile_method"] == "linear_type7"

    # Cross-host ratios are refused.
    try:
        cross_host_ratio(a1, a1)
        raise AssertionError("cross_host_ratio must always raise")
    except ProtocolError:
        pass

    # r2 item 4: per-round de-duplication — a valid attempt 2 replaces an
    # invalid attempt 1 and the round counts once.
    d1 = synthetic_round(host_alias="mac", workload="short", round_no=1, rounds_total=7,
                         seed=1, gate_run_ref=GATE_SHA256[("mac", "short")],
                         gate_artifact=GATE_ARTIFACT[("mac", "short")])
    d1 = dict(d1, valid=False, invalid_reason="bench_exit_2", exit_code=2)
    d2 = dict(d1, attempt=2, valid=True, invalid_reason=None, exit_code=1,
              run_id=d1["run_id"] + "-a2")
    sel = _select_round_samples([d1, d2])
    assert len(sel) == 1 and sel[0]["attempt"] == 2
    # r2 item 2: unmeasured integrity is never asserted true.
    assert a1["gate_frozen"]["all_match_provenance"] is False
    assert a1["gate_frozen"]["untouched_after_session"] is False

    print("SELFTEST OK")


# --------------------------------------------------------------------------
# CLI (§6.1)
# --------------------------------------------------------------------------

def _parse_seed(value: str, gate_bytes_reader) -> int:
    if value == "auto":
        data = gate_bytes_reader()
        return derive_seed(data)
    return int(value)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Phase 4 repeat harness (plans/phase4-repeat-protocol.md §4-§7)."
    )
    parser.add_argument("--host", choices=sorted(HOST_PLATFORM), help="host alias")
    parser.add_argument("--workload", choices=sorted(WORKLOAD_PARAMS), help="workload")
    parser.add_argument("--rounds", type=int, default=DEFAULT_ROUNDS,
                        help=f"rounds to run (>= {MIN_ROUNDS}, default {DEFAULT_ROUNDS})")
    parser.add_argument("--seed", default="auto",
                        help="'auto' => sha256(gate json)[:8]; or a numeric seed")
    parser.add_argument("--gate-dir", default="docs/releases/phase0",
                        help="directory holding the archived gate JSONs")
    parser.add_argument("--workdir", default=None, help="$WORK on the remote host")
    parser.add_argument("--attestation", default=None,
                        help="remote attestation file (.bench-host-ok.json)")
    parser.add_argument("--out", default=None, help="output directory")
    parser.add_argument("--dry-run", action="store_true",
                        help="emit envelopes from a synthetic timing provider; runs no benchmark")
    parser.add_argument("--selftest", action="store_true",
                        help="assert the pure-function invariants and exit")
    args = parser.parse_args(argv)

    if args.selftest:
        _selftest()
        return EXIT_OK

    if args.rounds < MIN_ROUNDS:
        print(f"error: --rounds must be >= {MIN_ROUNDS} (§4.2)", file=sys.stderr)
        return EXIT_ABORT

    if args.dry_run:
        host = args.host or "mac"
        workload = args.workload or "short"
        out = args.out or tempfile.mkdtemp(prefix="postfix-dryrun-")
        if args.seed == "auto":
            seed_val = derive_seed(GATE_SHA256[(host, workload)].encode())
        else:
            seed_val = int(args.seed)
        summary = dry_run(host, workload, args.rounds, seed_val, out)
        valid = summary["workloads"][workload]["rounds_valid"]
        print(f"[dry-run] wrote {args.rounds} envelopes + summary to {out}")
        print(f"[dry-run] rounds_valid={valid}/{args.rounds} status={summary['status']}")
        return exit_code(valid, args.rounds)

    # Real (non-dry-run) path: requires host/workload/attestation.
    missing = [n for n, v in (("--host", args.host), ("--workload", args.workload),
                              ("--attestation", args.attestation)) if not v]
    if missing:
        print(f"error: real runs require {missing} (protocol §6.1/§6.3)", file=sys.stderr)
        return EXIT_ABORT

    workdir = args.workdir or os.getcwd()
    abort = preflight(args.host, args.workload, gate_dir=args.gate_dir,
                      attestation=args.attestation, workdir=workdir)
    if abort is not None:
        print(f"ABORT: {abort}", file=sys.stderr)
        return EXIT_ABORT

    # r2 item 6: measure the staged wheel set before any round (VC-8).
    wheels, wheel_abort = collect_wheel_hashes(args.host, workdir)
    if wheel_abort is not None:
        print(f"ABORT: {wheel_abort}", file=sys.stderr)
        return EXIT_ABORT
    att = read_attestation(args.attestation)

    gate_ref = GATE_SHA256[(args.host, args.workload)]
    gate_art = GATE_ARTIFACT[(args.host, args.workload)]
    out = Path(args.out or (Path(workdir) / "results"))
    out.mkdir(parents=True, exist_ok=True)

    if args.seed == "auto":
        gate_bytes = (Path(args.gate_dir) / Path(gate_art).name).read_bytes()
        seed_val = derive_seed(gate_bytes)
    else:
        seed_val = int(args.seed)

    # r2 item 2: measured pre-session integrity of all four gate artifacts.
    pre_integrity = gate_integrity_snapshot(args.gate_dir)
    ts = _utc_now()
    documents = []
    written = []  # (path, round_no, attempt) — every envelope file, retries included

    def _emit_abort(exc):
        # r2 item 5: aggregate ONLY real rounds; never a synthetic stub.
        post = gate_integrity_snapshot(args.gate_dir)
        arts = [_artifact_entry(p, Path(workdir), args.host, args.workload,
                                f"r{rn:02d}", ts) for p, rn, _a in written]
        reason = str(exc)
        status = ("GATE_CONTRACT_CHANGED" if reason.startswith("GATE_CONTRACT_CHANGED")
                  else "ABORTED")
        summary = aggregate(documents, generated_utc=_utc_now(),
                            gate_integrity=(pre_integrity, post), artifacts=arts,
                            host_alias=args.host, status=status, aborted_reason=reason)
        _write_summary_bundle(summary, out, Path(workdir), args.host, args.workload,
                              arts, ts)
        print(f"ABORT: {reason}", file=sys.stderr)
        return EXIT_ABORT

    for r in range(1, args.rounds + 1):
        try:
            doc = run_round(args.host, args.workload, r, gate_artifact=gate_art,
                            gate_run_ref=gate_ref, seed=seed_val,
                            workdir=workdir, out_dir=out, rounds_total=args.rounds,
                            wheel_sha256=wheels, workdir_kind=att["workdir_kind"])
        except ProtocolError as exc:
            return _emit_abort(exc)
        p = out / f"{doc['run_id']}.json"
        p.write_text(json.dumps(doc, indent=2) + "\n")
        documents.append(doc)
        written.append((p, r, 1))
        # §6.5 single retry (r2 item 4): an exit-2/unparseable round gets one
        # attempt-2 run; the original file is kept and aggregation counts the
        # round once (_select_round_samples).
        if not doc["valid"] and doc.get("invalid_reason") in ("bench_exit_2", "unparseable_json"):
            try:
                doc2 = run_round(args.host, args.workload, r, gate_artifact=gate_art,
                                 gate_run_ref=gate_ref, seed=seed_val,
                                 workdir=workdir, out_dir=out, rounds_total=args.rounds,
                                 attempt=2, wheel_sha256=wheels,
                                 workdir_kind=att["workdir_kind"])
            except ProtocolError as exc:
                return _emit_abort(exc)
            p2 = out / f"{doc2['run_id']}.json"
            p2.write_text(json.dumps(doc2, indent=2) + "\n")
            documents.append(doc2)
            written.append((p2, r, 2))

    # r2 item 2: post-session re-hash of all four gate artifacts (VC-10).
    post_integrity = gate_integrity_snapshot(args.gate_dir)
    pre_sha = {a["file"]: a["sha256"] for a in pre_integrity["artifacts"]}
    post_sha = {a["file"]: a["sha256"] for a in post_integrity["artifacts"]}
    if not post_integrity["all_match"] or pre_sha != post_sha:
        return _emit_abort(ProtocolError(
            "GATE_INTEGRITY_CHANGED: post-session re-hash of the four gate JSONs "
            "differs from the pre-session snapshot (§6.2 step 4, VC-10)"))
    arts = [_artifact_entry(p, Path(workdir), args.host, args.workload, f"r{rn:02d}", ts)
            for p, rn, _a in written]
    summary = aggregate(documents, generated_utc=_utc_now(),
                        gate_integrity=(pre_integrity, post_integrity), artifacts=arts,
                        host_alias=args.host)
    # r2 item 3: manifest lines (§7.4) for every round file and the summary.
    manifest_sha, nlines = _write_summary_bundle(summary, out, Path(workdir),
                                                 args.host, args.workload, arts, ts)
    print(f"postfix-MANIFEST.txt sha256={manifest_sha} ({nlines} lines appended)")
    valid = summary["workloads"][args.workload]["rounds_valid"]
    return exit_code(valid, args.rounds)


if __name__ == "__main__":
    sys.exit(main())
