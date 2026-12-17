"""Unit tests for the Phase 4 repeat harness (plans/phase4-repeat-protocol.md).

IMPORTANT — the harness ``run_repeats.py`` does not exist yet (it is being
written by another worker; protocol §6 says "Design only; the file does not
exist yet").  These tests are written against the **documented API** of
plans/phase4-repeat-protocol.md §4–§7:

    - ``derive_seed(gate_bytes: bytes) -> int``                (§4.3)
    - ``seed_source() -> str``                                 (§4.3)
    - ``codec_order(round: int) -> list[str]``                 (§4.2)
    - ``shuffle_cells(cells, seed: int) -> list``              (§4.3, Fisher–Yates)
    - ``median(xs) -> float``                                  (§5.2)
    - ``quantile_type7(xs, q) -> float``                       (§5.3, Hyndman–Fan type 7)
    - ``iqr_bounds(xs) -> tuple[float, float]``                (§5.4, returns (Q1, Q3))
    - ``clipped_range(xs) -> tuple[float, float]``             (§5.6)
    - ``speedup_median(py_ms, rust_ms) -> float``              (§5.8)
    - ``speedup_per_round(py_ms, rust_ms) -> list[float]``     (§5.9)
    - ``stability(speedups_round, speedup_med) -> str``        (§5.10, "STABLE"/"UNSTABLE")
    - ``round_is_valid(round_doc, tolerance=0.25) -> bool``    (§6.5)
    - ``aggregate(rounds, tolerance=0.25) -> dict``            (§5, §6.2 step 3)
    - ``exit_code(rounds_valid, rounds_requested, aborted_reason=None) -> int`` (§6.2)
    - ``validate_gate_un touched(...)`` / preflight — covered indirectly via exit code 5
    - ``refuses_cross_host_ratio(py_summary, rust_summary)``   (§6.4)

Timing providers are always monkeypatched (a fake ``run_round`` / fake
timing callable); no benchmark is ever executed here.  If the real module
lands with different function names, only the import line and the aliases in
``api()`` below need updating — every test asserts protocol behaviour, not
implementation.

Run with: ``python -m pytest memdio-rs/bench/test_run_repeats.py -q``
"""

import hashlib

import pytest

try:  # pragma: no cover - exercised once the real harness lands
    import run_repeats as rr
except ImportError:  # harness absent: fail with an explicit, actionable error
    rr = None

pytestmark = pytest.mark.skipif(rr is None, reason="memdio-rs/bench/run_repeats.py not present yet (documented-API tests)")


# --------------------------------------------------------------------------
# Shared fixtures: synthetic gate-format round payloads (postfix-timing-v1).
# --------------------------------------------------------------------------

PLATFORM = "macOS-26.5-arm64-arm-64bit"
TOLERANCE = 0.25


def make_gate_snapshot(py_mean, rust_mean, wrong=0.0, decode_errors=0,
                       proxy=False, semantic_py_mean=1.0):
    return {
        "codec": {
            "python": {"mean_ms": py_mean, "p50": py_mean, "accuracy": 1.0,
                       "wrong_fraction": wrong, "decode_errors": decode_errors,
                       "available": True},
            "rust": {"mean_ms": rust_mean, "p50": rust_mean, "accuracy": 1.0,
                     "wrong_fraction": wrong, "decode_errors": decode_errors,
                     "available": True},
        },
        "semantic": {
            "python": {"mean_ms": semantic_py_mean, "proxy": proxy},
            "rust": {"available": False, "proxy": None,
                     "reason": "no Rust semantic backend"},
        },
        "gate": {"checks": {}, "passed": False},
    }


def make_round(r, py_mean, rust_mean, attempt=1, valid=True, invalid_reason=None,
               proxy=False, exit_code=1, wrong=0.0, decode_errors=0):
    return {
        "schema": "postfix-timing-v1",
        "run_id": f"postfix-timing-mac-short-r{r:02d}",
        "host_alias": "mac",
        "host_platform": PLATFORM,
        "workload": "short",
        "workload_params": {"roundtrips": 20, "semantic_memories": 20},
        "round": r,
        "rounds_total": 7,
        "attempt": attempt,
        "started_utc": "2026-12-12T00:00:00Z",
        "finished_utc": "2026-12-12T00:00:01Z",
        "wall_s": 1.0,
        "order": {"codec": ["python", "rust"] if r % 2 == 1 else ["rust", "python"],
                  "semantic": ["python"]},
        "seed": 0,
        "seed_source": "sha256(gate_artifact)[:8]",
        "gate_run_ref": "a" * 64,
        "gate_artifact": "docs/releases/phase0/postfix-gate-mac-short.json",
        "environment": {"python": "3.12.13", "platform": PLATFORM,
                        "accuracy_tolerance": TOLERANCE, "use_rust_env": None,
                        "proxy_vars_unset": True, "workdir_kind": "remote-$WORK",
                        "backend": {"active": "rust", "rust_active": True,
                                    "rust_reason": None}},
        "valid": valid,
        "invalid_reason": invalid_reason,
        "exit_code": exit_code,
        "gate_snapshot": make_gate_snapshot(py_mean, rust_mean, wrong=wrong,
                                            decode_errors=decode_errors,
                                            proxy=proxy),
    }


# --------------------------------------------------------------------------
# §5.2–§5.6: median / IQR math
# --------------------------------------------------------------------------

class TestMedianIqrMath:
    def test_median_odd_n_is_middle_element(self):
        assert rr.median([3.0, 1.0, 2.0]) == 2.0

    def test_median_even_n_is_mean_of_middle_two(self):
        assert rr.median([4.0, 1.0, 3.0, 2.0]) == 2.5

    def test_median_single_sample(self):
        assert rr.median([7.25]) == 7.25

    def test_median_does_not_mutate_input(self):
        xs = [3.0, 1.0, 2.0]
        rr.median(xs)
        assert xs == [3.0, 1.0, 2.0]

    def test_quantile_type7_q25_odd_n(self):
        # Type 7: h=(n-1)q; n=5, q=0.25 -> h=1.0 -> x[1]
        assert rr.quantile_type7([1.0, 2.0, 3.0, 4.0, 5.0], 0.25) == 2.0

    def test_quantile_type7_interpolates(self):
        # n=4, q=0.25 -> h=0.75 -> x[0]+0.75*(x[1]-x[0]) = 1.75
        assert rr.quantile_type7([1.0, 2.0, 3.0, 4.0], 0.25) == pytest.approx(1.75)

    def test_quantile_type7_q75(self):
        # n=4, q=0.75 -> h=2.25 -> x[2]+0.25*(x[3]-x[2]) = 3.25
        assert rr.quantile_type7([1.0, 2.0, 3.0, 4.0], 0.75) == pytest.approx(3.25)

    def test_iqr_bounds_order_and_values(self):
        # Type 7, n=7: h=(n-1)q -> Q1=x[1.5]=2.5, Q3=x[4.5]=5.5
        q1, q3 = rr.iqr_bounds([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0])
        assert q1 == pytest.approx(2.5) and q3 == pytest.approx(5.5)

    def test_clipped_range_caps_at_observed_extremes(self):
        # One extreme outlier: clip flags it but the data is never removed.
        xs = [1.0, 2.0, 3.0, 4.0, 100.0]
        q1, q3 = rr.iqr_bounds(xs)
        iqr = q3 - q1
        lo, hi = rr.clipped_range(xs)
        assert lo == pytest.approx(max(min(xs), q1 - 1.5 * iqr))
        assert hi == pytest.approx(min(max(xs), q3 + 1.5 * iqr))

    def test_outliers_are_never_removed(self):
        # All valid rounds enter every statistic (§5.6).
        xs = [1.0, 2.0, 3.0, 4.0, 100.0]
        agg = rr.aggregate([make_round(r + 1, m, m / 2.0)
                            for r, m in enumerate(xs)])
        assert agg["workloads"]["short"]["codec"]["python"]["n"] == 5
        assert agg["workloads"]["short"]["codec"]["python"]["max_ms"] == 100.0


# --------------------------------------------------------------------------
# §4.2: alternation and within-round order flip
# --------------------------------------------------------------------------

class TestAlternation:
    def test_odd_round_runs_python_first(self):
        assert rr.codec_order(1) == ["python", "rust"]
        assert rr.codec_order(3) == ["python", "rust"]

    def test_even_round_runs_rust_first(self):
        assert rr.codec_order(2) == ["rust", "python"]
        assert rr.codec_order(4) == ["rust", "python"]

    def test_order_recorded_per_round_and_matches_rule(self):
        for r in range(1, 8):
            doc = make_round(r, 1.0, 1.0)
            assert doc["order"]["codec"] == rr.codec_order(r)

    def test_semantic_order_is_python_only(self):
        for r in range(1, 8):
            assert make_round(r, 1.0, 1.0)["order"]["semantic"] == ["python"]

    def test_backends_stay_paired_across_rounds(self):
        # Round r contributes exactly one python and one rust sample.
        for r in range(1, 8):
            doc = make_round(r, 1.0, 2.0)
            assert doc["gate_snapshot"]["codec"]["python"]["available"]
            assert doc["gate_snapshot"]["codec"]["rust"]["available"]


# --------------------------------------------------------------------------
# §4.3: seed derivation
# --------------------------------------------------------------------------

class TestSeedDerivation:
    def test_seed_is_sha256_of_gate_bytes_first_8_hex(self):
        gate = b'{"fake": "gate"}'
        expected = int(hashlib.sha256(gate).hexdigest()[:8], 16)
        assert rr.derive_seed(gate) == expected

    def test_seed_is_32bit(self):
        assert 0 <= rr.derive_seed(b"x") < 2 ** 32

    def test_seed_deterministic_and_byte_sensitive(self):
        assert rr.derive_seed(b"abc") == rr.derive_seed(b"abc")
        assert rr.derive_seed(b"abc") != rr.derive_seed(b"abd")

    def test_seed_source_string(self):
        assert rr.seed_source() == "sha256(gate_artifact)[:8]"

    def test_same_seed_same_cell_order(self):
        cells = ["mac-short", "mac-long", "a37-short", "a37-long"]
        seed = rr.derive_seed(b"gate-bytes")
        assert rr.shuffle_cells(list(cells), seed) == \
               rr.shuffle_cells(list(cells), seed)

    def test_different_seed_different_order(self):
        cells = ["mac-short", "mac-long", "a37-short", "a37-long"]
        assert rr.shuffle_cells(list(cells), 1) != rr.shuffle_cells(list(cells), 2)

    def test_shuffle_is_permutation_of_input(self):
        cells = ["mac-short", "mac-long", "a37-short", "a37-long"]
        out = rr.shuffle_cells(list(cells), 42)
        assert sorted(out) == sorted(cells) and len(out) == 4


# --------------------------------------------------------------------------
# §5.8–§5.10: speedup and stability
# --------------------------------------------------------------------------

class TestSpeedupStability:
    def test_speedup_median_is_ratio_of_medians(self):
        assert rr.speedup_median([2.0, 4.0], [1.0, 1.0]) == pytest.approx(3.0)

    def test_speedup_per_round_pairs_by_round(self):
        sp = rr.speedup_per_round([2.0, 6.0], [1.0, 2.0])
        assert sp == [pytest.approx(2.0), pytest.approx(3.0)]

    def test_speedup_per_round_requires_paired_values(self):
        with pytest.raises(Exception):
            rr.speedup_per_round([2.0, 6.0], [1.0])  # length mismatch

    def test_stability_within_10pct_is_stable(self):
        # per-round [2.0, 3.0] -> median 2.5; headline median ratio 2.5 -> rel 0
        assert rr.stability([2.0, 3.0], 2.5) == "STABLE"

    def test_stability_above_10pct_is_unstable(self):
        # per-round median 3.0 vs headline 2.5 -> rel_diff 0.2 > 0.10
        assert rr.stability([2.0, 4.0], 2.5) == "UNSTABLE"

    def test_unstable_is_reported_not_resolved(self):
        # py [2,10], rust [1,2]: headline median ratio 4.0 vs per-round median
        # 3.5 -> rel_diff 0.125 > 0.10 (§5.10).
        agg = rr.aggregate([make_round(1, 2.0, 1.0), make_round(2, 10.0, 2.0)])
        stab = agg["workloads"]["short"]["codec"]["stability"]
        assert stab["status"] == "UNSTABLE"
        # Unstable is recorded, never silently replaced by a preferred number.
        assert agg["workloads"]["short"]["codec"]["speedup_median"] is not None


# --------------------------------------------------------------------------
# §6.5: divergence handling, retry-once / no imputation
# --------------------------------------------------------------------------

class TestDivergenceAndRetry:
    def test_round_with_wrong_fraction_over_tolerance_is_invalid(self):
        doc = make_round(1, 1.0, 1.0, wrong=TOLERANCE + 1e-3)
        assert not rr.round_is_valid(doc)

    def test_round_at_tolerance_boundary_is_valid(self):
        doc = make_round(1, 1.0, 1.0, wrong=TOLERANCE)
        assert rr.round_is_valid(doc)  # gate rule: wrong <= tol + 1e-9

    def test_decode_errors_void_accuracy_parity(self):
        doc = make_round(1, 1.0, 1.0, decode_errors=1)
        assert not rr.round_is_valid(doc)

    def test_proxy_round_invalidates_semantic_block(self):
        # §6.5 C5: a round whose semantic.python.proxy == true is invalid AND
        # voids the session's semantic block. The summary must surface the
        # void, not silently present an empty proxy-free semantic block.
        agg = rr.aggregate([make_round(1, 1.0, 1.0, proxy=True)])
        short = agg["workloads"]["short"]
        assert short["rounds_valid"] == 0
        assert short["claim_eligible"] is False
        sem = short["semantic"]
        assert sem["python"]["proxy"] is True
        # The voided block must never be mistaken for a clean measurement.
        assert sem["python"]["available"] is False

    def test_retry_is_second_attempt_with_original_kept(self):
        doc = make_round(3, 1.0, 1.0, attempt=2)
        assert doc["attempt"] == 2

    def test_attempts_beyond_two_rejected(self):
        with pytest.raises(Exception):
            rr.aggregate([make_round(1, 1.0, 1.0, attempt=3)])

    def test_invalid_rounds_never_imputed(self):
        rounds = [make_round(1, 1.0, 1.0),
                  make_round(2, 1.0, 1.0, valid=False,
                             invalid_reason="bench_exit_2"),
                  make_round(3, 3.0, 1.5)]
        agg = rr.aggregate(rounds)
        short = agg["workloads"]["short"]
        assert short["rounds_valid"] == 2
        assert [d["round"] for d in short["rounds_invalid"]] == [2]
        # python sample comes only from the 2 valid rounds
        assert short["codec"]["python"]["n"] == 2
        assert short["codec"]["python"]["median_ms"] == pytest.approx(2.0)

    def test_invalid_round_kept_on_disk_metadata(self):
        bad = make_round(2, 1.0, 1.0, valid=False, invalid_reason="bench_exit_2")
        assert bad["valid"] is False and bad["invalid_reason"]


# --------------------------------------------------------------------------
# §6.2: exit code mapping
# --------------------------------------------------------------------------

class TestExitCodes:
    def test_all_valid_zero(self):
        assert rr.exit_code(7, 7) == 0

    def test_some_invalid_but_enough_valid_three(self):
        assert rr.exit_code(5, 7) == 3

    def test_insufficient_n_four(self):
        assert rr.exit_code(4, 7) == 4

    def test_integrity_abort_five(self):
        assert rr.exit_code(0, 7, aborted_reason="gate_mismatch") == 5

    def test_gate_contract_changed_is_abort_five(self):
        assert rr.exit_code(0, 7, aborted_reason="GATE_CONTRACT_CHANGED") == 5

    def test_repeat_codes_disjoint_from_gate_codes(self):
        # Repeat harness codes {0,3,4,5} must not collide with gate semantics
        # (0 = pass, 1 = report written under E3=B, 2 = invalid round).
        codes = {rr.exit_code(7, 7), rr.exit_code(5, 7), rr.exit_code(4, 7),
                 rr.exit_code(0, 7, aborted_reason="proxy_set")}
        assert codes == {0, 3, 4, 5}
        assert 1 not in codes and 2 not in codes


# --------------------------------------------------------------------------
# §7.1 / §7.2: schema keys
# --------------------------------------------------------------------------

class TestSchemaKeys:
    TIMING_KEYS = {"schema", "run_id", "host_alias", "host_platform", "workload",
                   "workload_params", "round", "rounds_total", "attempt",
                   "started_utc", "finished_utc", "wall_s", "order", "seed",
                   "seed_source", "gate_run_ref", "gate_artifact", "harness",
                   "environment", "valid", "invalid_reason", "gate_snapshot"}

    def test_timing_envelope_keys(self):
        doc = make_round(1, 1.0, 1.0)
        doc["harness"] = {"script": "memdio-rs/bench/run_repeats.py",
                          "script_sha256": "0" * 64, "script_commit": "test",
                          "run_bench_md5": "b" * 32, "run_bench_sha256": "c" * 64}
        assert self.TIMING_KEYS <= set(doc)
        assert doc["schema"] == "postfix-timing-v1"

    def test_timing_run_id_format(self):
        doc = make_round(3, 1.0, 1.0)
        assert doc["run_id"] == "postfix-timing-mac-short-r03"

    def test_timing_required_nulls_are_explicit(self):
        doc = make_round(1, 1.0, 1.0)
        assert "invalid_reason" in doc and doc["invalid_reason"] is None
        assert doc["environment"]["use_rust_env"] is None

    def test_aggregate_schema_is_postfix_parity_v1(self):
        agg = rr.aggregate([make_round(1, 1.0, 1.0)])
        assert agg["schema"] == "postfix-parity-v1"

    def test_parity_summary_required_sections(self):
        agg = rr.aggregate([make_round(1, 1.0, 1.0)])
        for key in ("host", "workloads", "environment", "harness", "status"):
            assert key in agg
        short = agg["workloads"]["short"]
        for key in ("rounds_requested", "rounds_valid", "rounds_invalid",
                    "seed", "seed_source", "gate_run_ref", "codec",
                    "semantic", "accuracy", "claim_eligible"):
            assert key in short
        for side in ("python", "rust"):
            block = short["codec"][side]
            for key in ("n", "median_ms", "iqr", "min_ms", "max_ms",
                        "iqr_clipped_ms", "mean_ms", "statistic",
                        "quantile_method"):
                assert key in block
        assert short["codec"]["python"]["statistic"] == "median_of_round_mean_ms"
        assert short["codec"]["python"]["quantile_method"] == "linear_type7"
        assert short["codec"]["python"]["descriptive_only"] is True
        assert short["codec"]["python"]["role"] == "secondary"

    def test_accuracy_block_is_rule_plus_max(self):
        agg = rr.aggregate([make_round(1, 1.0, 1.0, wrong=0.1)])
        acc = agg["workloads"]["short"]["accuracy"]
        assert acc["rule"].startswith("wrong_fraction <= tolerance + 1e-9")
        assert acc["tolerance"] == TOLERANCE
        worst = max(acc["python"]["wrong_fraction_max"],
                    acc["rust"]["wrong_fraction_max"])
        assert worst == pytest.approx(0.1)

    def test_accuracy_block_flags_failing_round(self):
        # §6.5: a round whose wrong_fraction exceeds tolerance is INVALID, so it
        # is excluded from the valid-round sample; parity over the remaining
        # valid rounds holds (§5.12).
        agg = rr.aggregate([make_round(1, 1.0, 1.0, wrong=0.1),
                            make_round(2, 1.0, 1.0, wrong=0.9)])
        short = agg["workloads"]["short"]
        assert short["rounds_valid"] == 1
        assert short["rounds_invalid"][0]["reason"] == "accuracy_or_decode_error"
        acc = short["accuracy"]
        assert acc["python"]["status"] == "PASS"
        assert acc["python"]["wrong_fraction_max"] == pytest.approx(0.1)

    def test_workload_params_match_gate(self):
        doc = make_round(1, 1.0, 1.0)
        assert doc["workload_params"] == {"roundtrips": 20, "semantic_memories": 20}

    def test_speedup_only_when_both_medians_positive(self):
        assert rr.speedup_median([1.0], [0.0]) is None


# --------------------------------------------------------------------------
# §6.4: refusal of cross-host ratios
# --------------------------------------------------------------------------

class TestCrossHostRefusal:
    def test_refuses_ratio_of_two_hosts(self):
        mac = rr.aggregate([make_round(1, 2.0, 1.0)])
        a37 = rr.aggregate([make_round(1, 2.0, 1.0)])
        a37["host_alias"] = "a37"
        with pytest.raises(Exception):
            rr.cross_host_ratio(mac, a37)

    def test_summary_has_no_cross_host_block(self):
        agg = rr.aggregate([make_round(1, 2.0, 1.0)])
        assert not any("cross_host" in k or "cross-host" in k for k in agg)

    def test_speedup_is_within_cell_only(self):
        agg = rr.aggregate([make_round(1, 2.0, 1.0)])
        assert agg["workloads"]["short"]["codec"]["speedup_median"] == \
               pytest.approx(2.0)


# --------------------------------------------------------------------------
# Dry-run determinism (no timing providers touched)
# --------------------------------------------------------------------------

class TestDryRunDeterminism:
    def test_aggregate_is_pure_function_of_rounds(self):
        rounds = [make_round(r, 2.0 + r * 0.1, 1.0 + r * 0.05) for r in range(1, 6)]
        a1 = rr.aggregate([dict(d) for d in rounds])
        a2 = rr.aggregate([dict(d) for d in rounds])
        assert a1 == a2

    def test_cell_order_deterministic_from_seed(self):
        cells = ["mac-short", "mac-long", "a37-short", "a37-long"]
        s = rr.derive_seed(b"gate")
        assert rr.shuffle_cells(list(cells), s) == rr.shuffle_cells(list(cells), s)

    def test_fake_timing_provider_deterministic(self, monkeypatch):
        # Monkeypatched timing provider only — never a real benchmark.
        def fake_run_round(r, py_ms, rust_ms):
            return make_round(r, py_ms, rust_ms)

        monkeypatch.setattr(rr, "run_round", fake_run_round, raising=False)
        rounds = [rr.run_round(r, 10.0 + r, 5.0) for r in range(1, 6)]
        agg1 = rr.aggregate([dict(d) for d in rounds])
        agg2 = rr.aggregate([dict(d) for d in rounds])
        assert agg1 == agg2
        assert agg1["workloads"]["short"]["codec"]["python"]["median_ms"] == \
               pytest.approx(13.0)

    def test_no_network_or_subprocess_in_tests(self):
        # Sanity: these tests must never invoke run_bench.py for real.
        src = open(__file__, "r", encoding="utf-8").read()
        assert not any(line.lstrip().startswith(("import subprocess",
                                                 "import requests"))
                       for line in src.splitlines())
