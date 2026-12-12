#!/usr/bin/env python3
"""Property tests: ``stats_reference`` vs ``run_repeats`` vs NumPy.

These tests prove that the independent reference implementations in
``memdio-rs/bench/stats_reference.py`` agree with the live Phase 4 harness
``memdio-rs/bench/run_repeats.py`` on **seeded random inputs**, and (when
NumPy is importable) with NumPy's type-7 quantile as a third oracle.

No benchmark is executed, imported, or scheduled.  Every input is synthetic
and generated from a fixed ``random.Random(seed)`` so the run is reproducible.

Run with::

    .venv/bin/python -m pytest memdio-rs/bench/test_stats_reference.py -q
"""
from __future__ import annotations

import math
import random

import pytest

try:  # pragma: no cover - exercised when the harness is present
    import run_repeats as rr
except ImportError:  # harness absent: skip with an explicit reason
    rr = None

try:
    import numpy as np
except ImportError:  # pragma: no cover - numpy is optional for this oracle
    np = None

import stats_reference as ref

pytestmark = pytest.mark.skipif(
    rr is None, reason="memdio-rs/bench/run_repeats.py not present"
)

SEEDS = [0, 1, 2, 7, 42, 123, 2026, 987654321]
QS = [0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def _rand_list(rng: random.Random, n: int, lo: float = 0.5, hi: float = 500.0) -> list:
    """A list of ``n`` positive floats with a fixed spread."""
    return [rng.uniform(lo, hi) for _ in range(n)]


def _rand_int_list(rng: random.Random, n: int, lo: int = 1, hi: int = 500) -> list:
    return [float(rng.randint(lo, hi)) for _ in range(n)]


# ---------------------------------------------------------------------------
# §5.2 — median
# ---------------------------------------------------------------------------
class TestMedian:
    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 8, 13, 50])
    def test_matches_harness(self, seed: int, n: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, n)
        assert ref.median(xs) == pytest.approx(rr.median(xs))

    @pytest.mark.parametrize("seed", SEEDS)
    def test_matches_numpy(self, seed: int) -> None:
        if np is None:
            pytest.skip("numpy not importable")
        rng = random.Random(seed)
        xs = _rand_list(rng, 17)
        assert ref.median(xs) == pytest.approx(float(np.median(np.array(xs))))

    @pytest.mark.parametrize("seed", SEEDS)
    def test_does_not_mutate(self, seed: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, 9)
        before = list(xs)
        ref.median(xs)
        assert xs == before

    def test_empty_raises_like_harness(self) -> None:
        with pytest.raises(ValueError):
            ref.median([])
        with pytest.raises(ValueError):
            rr.median([])

    def test_odd_is_middle(self) -> None:
        assert ref.median([3.0, 1.0, 2.0]) == 2.0

    def test_even_is_mean_of_middle_two(self) -> None:
        assert ref.median([4.0, 1.0, 3.0, 2.0]) == 2.5

    def test_single_element(self) -> None:
        assert ref.median([7.25]) == 7.25


# ---------------------------------------------------------------------------
# §5.3 — type-7 quantile
# ---------------------------------------------------------------------------
class TestQuantileType7:
    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 7, 8, 16, 33])
    @pytest.mark.parametrize("q", QS)
    def test_matches_harness(self, seed: int, n: int, q: float) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, n)
        assert ref.quantile_type7(xs, q) == pytest.approx(rr.quantile_type7(xs, q))

    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [2, 3, 4, 5, 8, 17, 64])
    @pytest.mark.parametrize("q", QS)
    def test_matches_numpy(self, seed: int, n: int, q: float) -> None:
        if np is None:
            pytest.skip("numpy not importable")
        rng = random.Random(seed)
        xs = _rand_list(rng, n)
        expected = float(np.quantile(np.array(xs), q, method="linear"))
        assert ref.quantile_type7(xs, q) == pytest.approx(expected)

    @pytest.mark.parametrize("seed", SEEDS)
    def test_monotone_in_q(self, seed: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, 25)
        vals = [ref.quantile_type7(xs, q) for q in [i / 20 for i in range(21)]]
        assert all(a <= b + 1e-12 for a, b in zip(vals, vals[1:]))

    @pytest.mark.parametrize("q", [-0.1, 1.0001, 2.0])
    def test_out_of_range_q_raises_like_harness(self, q: float) -> None:
        with pytest.raises(ValueError):
            ref.quantile_type7([1.0, 2.0, 3.0], q)
        with pytest.raises(ValueError):
            rr.quantile_type7([1.0, 2.0, 3.0], q)

    def test_empty_raises_like_harness(self) -> None:
        with pytest.raises(ValueError):
            ref.quantile_type7([], 0.25)
        with pytest.raises(ValueError):
            rr.quantile_type7([], 0.25)

    def test_known_type7_values(self) -> None:
        # Hand-computed Hyndman-Fan type-7 anchors.
        assert ref.quantile_type7([1.0, 2.0, 3.0, 4.0, 5.0], 0.25) == 2.0
        assert ref.quantile_type7([1.0, 2.0, 3.0, 4.0], 0.25) == pytest.approx(1.75)
        assert ref.quantile_type7([1.0, 2.0, 3.0, 4.0], 0.75) == pytest.approx(3.25)


# ---------------------------------------------------------------------------
# §5.4 — IQR bounds
# ---------------------------------------------------------------------------
class TestIqrBounds:
    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 7, 8, 16, 40])
    def test_matches_harness(self, seed: int, n: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, n)
        assert ref.iqr_bounds(xs) == pytest.approx(rr.iqr_bounds(xs))

    @pytest.mark.parametrize("seed", SEEDS)
    def test_bounds_ordered_and_within_range(self, seed: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, 20)
        q1, q3 = ref.iqr_bounds(xs)
        assert q1 <= q3
        assert min(xs) <= q1 <= max(xs)
        assert min(xs) <= q3 <= max(xs)

    @pytest.mark.parametrize("seed", SEEDS)
    def test_matches_numpy_percentiles(self, seed: int) -> None:
        if np is None:
            pytest.skip("numpy not importable")
        rng = random.Random(seed)
        xs = _rand_list(rng, 21)
        q1, q3 = ref.iqr_bounds(xs)
        assert q1 == pytest.approx(float(np.percentile(np.array(xs), 25, method="linear")))
        assert q3 == pytest.approx(float(np.percentile(np.array(xs), 75, method="linear")))

    def test_iqr_non_negative(self) -> None:
        for xs in ([1.0, 2.0, 3.0, 4.0, 5.0], [5.0, 5.0, 5.0], [1.0, 100.0]):
            q1, q3 = ref.iqr_bounds(xs)
            assert q3 - q1 >= 0.0


# ---------------------------------------------------------------------------
# §5.6 — IQR-clipped range
# ---------------------------------------------------------------------------
class TestClippedRange:
    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 7, 8, 16, 40])
    def test_matches_harness(self, seed: int, n: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, n)
        assert ref.clipped_range(xs) == pytest.approx(rr.clipped_range(xs))

    @pytest.mark.parametrize("seed", SEEDS)
    def test_with_outlier_matches_harness(self, seed: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, 9) + [rng.uniform(1000.0, 5000.0)]
        assert ref.clipped_range(xs) == pytest.approx(rr.clipped_range(xs))

    @pytest.mark.parametrize("seed", SEEDS)
    def test_invariants(self, seed: int) -> None:
        rng = random.Random(seed)
        xs = _rand_list(rng, 15)
        lo, hi = ref.clipped_range(xs)
        assert lo <= hi
        assert lo >= min(xs) - 1e-12
        assert hi <= max(xs) + 1e-12

    def test_empty_raises_like_harness(self) -> None:
        with pytest.raises(ValueError):
            ref.clipped_range([])
        with pytest.raises(ValueError):
            rr.clipped_range([])

    def test_constant_input(self) -> None:
        lo, hi = ref.clipped_range([5.0, 5.0, 5.0, 5.0])
        assert lo == pytest.approx(5.0)
        assert hi == pytest.approx(5.0)

    def test_outliers_never_removed_from_stats(self) -> None:
        # The clipped range flags extremes; it must not feed back into median.
        xs = [1.0, 2.0, 3.0, 4.0, 100.0]
        lo, hi = ref.clipped_range(xs)
        assert (lo, hi) == pytest.approx(rr.clipped_range(xs))
        # The extreme still participates in the median/IQR.
        assert ref.median(xs) == 3.0
        assert ref.iqr_bounds(xs) == pytest.approx(rr.iqr_bounds(xs))


# ---------------------------------------------------------------------------
# §5.8 — speedup, median
# ---------------------------------------------------------------------------
class TestSpeedupMedian:
    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [1, 2, 5, 7, 12])
    def test_matches_harness(self, seed: int, n: int) -> None:
        rng = random.Random(seed)
        py = _rand_list(rng, n, 10.0, 200.0)
        rust = _rand_list(rng, n, 5.0, 150.0)
        assert ref.speedup_median(py, rust) == pytest.approx(rr.speedup_median(py, rust))

    def test_none_when_rust_empty(self) -> None:
        assert ref.speedup_median([1.0, 2.0], []) is None
        assert rr.speedup_median([1.0, 2.0], []) is None

    def test_none_when_python_empty(self) -> None:
        assert ref.speedup_median([], [1.0, 2.0]) is None
        assert rr.speedup_median([], [1.0, 2.0]) is None

    def test_none_when_median_not_positive(self) -> None:
        assert ref.speedup_median([1.0], [0.0]) is None
        assert rr.speedup_median([1.0], [0.0]) is None
        assert ref.speedup_median([0.0], [1.0]) is None
        assert rr.speedup_median([0.0], [1.0]) is None

    def test_ratio_of_medians_not_median_of_ratios(self) -> None:
        # A case where the two definitions differ, to pin the §5.8 choice.
        py = [2.0, 4.0]
        rust = [1.0, 1.0]
        assert ref.speedup_median(py, rust) == pytest.approx(3.0)
        assert ref.speedup_median(py, rust) == pytest.approx(rr.speedup_median(py, rust))


# ---------------------------------------------------------------------------
# §5.9 — speedup, per round
# ---------------------------------------------------------------------------
class TestSpeedupPerRound:
    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [1, 2, 5, 7, 12])
    def test_matches_harness(self, seed: int, n: int) -> None:
        rng = random.Random(seed)
        py = _rand_list(rng, n, 10.0, 200.0)
        rust = _rand_list(rng, n, 5.0, 150.0)
        assert ref.speedup_per_round(py, rust) == pytest.approx(
            rr.speedup_per_round(py, rust)
        )

    def test_length_mismatch_raises_like_harness(self) -> None:
        with pytest.raises(ValueError):
            ref.speedup_per_round([2.0, 6.0], [1.0])
        with pytest.raises(ValueError):
            rr.speedup_per_round([2.0, 6.0], [1.0])

    def test_non_positive_rust_raises_like_harness(self) -> None:
        with pytest.raises(ValueError):
            ref.speedup_per_round([2.0], [0.0])
        with pytest.raises(ValueError):
            rr.speedup_per_round([2.0], [0.0])
        with pytest.raises(ValueError):
            ref.speedup_per_round([2.0], [-1.0])
        with pytest.raises(ValueError):
            rr.speedup_per_round([2.0], [-1.0])

    def test_pairs_by_round(self) -> None:
        assert ref.speedup_per_round([2.0, 6.0], [1.0, 2.0]) == pytest.approx([2.0, 3.0])

    def test_all_positive_for_positive_inputs(self) -> None:
        rng = random.Random(7)
        py = _rand_list(rng, 10, 1.0, 100.0)
        rust = _rand_list(rng, 10, 1.0, 100.0)
        assert all(v > 0 for v in ref.speedup_per_round(py, rust))


# ---------------------------------------------------------------------------
# §5.10 — stability
# ---------------------------------------------------------------------------
class TestStability:
    @pytest.mark.parametrize("seed", SEEDS)
    @pytest.mark.parametrize("n", [2, 3, 5, 7, 12])
    def test_matches_harness(self, seed: int, n: int) -> None:
        rng = random.Random(seed)
        per_round = _rand_list(rng, n, 0.8, 3.0)
        speedup_med = rng.uniform(0.8, 3.0)
        assert ref.stability(per_round, speedup_med) == rr.stability(per_round, speedup_med)

    def test_stable_within_threshold(self) -> None:
        # median([2,3]) = 2.5; rel_diff = 0
        assert ref.stability([2.0, 3.0], 2.5) == "STABLE"
        assert rr.stability([2.0, 3.0], 2.5) == "STABLE"

    def test_unstable_above_threshold(self) -> None:
        # median([2,4]) = 3.0; rel_diff = 0.2 > 0.10
        assert ref.stability([2.0, 4.0], 2.5) == "UNSTABLE"
        assert rr.stability([2.0, 4.0], 2.5) == "UNSTABLE"

    def test_boundary_is_stable(self) -> None:
        # rel_diff exactly at the threshold is STABLE (<=).
        # median([9.0]) = 9.0; rel = |9.0 - 10.0| / 10.0 = 1.0/10.0, which is
        # the same IEEE-754 double as the literal 0.1, so this is the exact
        # boundary and must compare as STABLE.
        assert ref.stability([9.0], 10.0) == "STABLE"
        assert ref.stability([9.0], 10.0) == rr.stability([9.0], 10.0)
        # Just above the threshold is UNSTABLE.
        assert ref.stability([8.0], 10.0) == "UNSTABLE"
        assert ref.stability([8.0], 10.0) == rr.stability([8.0], 10.0)

    def test_missing_inputs_are_unstable(self) -> None:
        assert ref.stability([], 2.5) == "UNSTABLE"
        assert rr.stability([], 2.5) == "UNSTABLE"
        assert ref.stability([2.0, 3.0], None) == "UNSTABLE"
        assert rr.stability([2.0, 3.0], None) == "UNSTABLE"
        assert ref.stability([2.0, 3.0], 0) == "UNSTABLE"
        assert rr.stability([2.0, 3.0], 0) == "UNSTABLE"

    @pytest.mark.parametrize("seed", SEEDS)
    def test_consistent_with_rel_diff_formula(self, seed: int) -> None:
        rng = random.Random(seed)
        per_round = _rand_list(rng, 9, 0.5, 4.0)
        speedup_med = rng.uniform(0.5, 4.0)
        mrr = ref.median(per_round)
        rel = abs(mrr - speedup_med) / speedup_med
        expected = "STABLE" if rel <= ref.STABILITY_THRESHOLD else "UNSTABLE"
        assert ref.stability(per_round, speedup_med) == expected
        assert ref.stability(per_round, speedup_med) == rr.stability(per_round, speedup_med)

    def test_threshold_constant_matches_harness(self) -> None:
        assert ref.STABILITY_THRESHOLD == rr.STABILITY_THRESHOLD == 0.10


# ---------------------------------------------------------------------------
# Cross-cutting: the reference must be a faithful oracle
# ---------------------------------------------------------------------------
class TestReferenceIsSelfConsistent:
    @pytest.mark.parametrize("seed", SEEDS)
    def test_all_functions_agree_with_harness_on_one_dataset(self, seed: int) -> None:
        rng = random.Random(seed)
        py = _rand_list(rng, 7, 10.0, 200.0)
        rust = _rand_list(rng, 7, 5.0, 150.0)

        assert ref.median(py) == pytest.approx(rr.median(py))
        assert ref.iqr_bounds(py) == pytest.approx(rr.iqr_bounds(py))
        assert ref.clipped_range(py) == pytest.approx(rr.clipped_range(py))
        assert ref.speedup_median(py, rust) == pytest.approx(rr.speedup_median(py, rust))
        assert ref.speedup_per_round(py, rust) == pytest.approx(
            rr.speedup_per_round(py, rust)
        )
        assert ref.stability(ref.speedup_per_round(py, rust), ref.speedup_median(py, rust)) == (
            rr.stability(rr.speedup_per_round(py, rust), rr.speedup_median(py, rust))
        )

    def test_integer_inputs_accepted(self) -> None:
        xs = _rand_int_list(random.Random(3), 11)
        assert ref.median(xs) == pytest.approx(rr.median(xs))
        assert ref.iqr_bounds(xs) == pytest.approx(rr.iqr_bounds(xs))
        assert ref.clipped_range(xs) == pytest.approx(rr.clipped_range(xs))

    def test_no_numpy_required(self) -> None:
        # The reference module must import and work without NumPy.
        assert not hasattr(ref, "np")
        assert ref.median([1.0, 2.0, 3.0]) == 2.0


if __name__ == "__main__":  # pragma: no cover - manual smoke check
    import sys

    sys.exit(pytest.main([__file__, "-q"]))
