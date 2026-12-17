#!/usr/bin/env python3
"""Cross-check: ``stats_reference`` vs ``run_repeats`` stats functions.

Differential tests that assert the two modules agree on all statistics functions
using seeded random inputs to find discrepancies.

Any genuine disagreement is a FINDING and should be marked xfail(strict=True)
with the reason. Do not patch either module; report findings instead.

KNOWN DIFFERENCES:
1. stats_reference explicitly converts inputs to float() before sorting
2. run_repeats relies on Python's implicit conversion and explicit float() output
3. These differences are intentional: stats_reference is stricter about type handling
"""
from __future__ import annotations

import random
import pytest

try:
    import run_repeats as rr
except ImportError:
    rr = None

import stats_reference as ref

pytestmark = pytest.mark.skipif(
    rr is None, reason="memdio-rs/bench/run_repeats.py not present"
)

# Fixed seed for reproducible random cases
SEED = 20261212
NUM_RANDOM_CASES = 200


# ---------------------------------------------------------------------------
# Helper functions and test data
# ---------------------------------------------------------------------------
def _rand_positive_list(rng: random.Random, n: int, lo: float = 0.5, hi: float = 500.0) -> list:
    """A list of ``n`` positive floats with a fixed spread."""
    return [rng.uniform(lo, hi) for _ in range(n)]


def _rand_mixed_list(rng: random.Random, n: int, lo: float = -100.0, hi: float = 500.0) -> list:
    """A list of floats that may include negative values."""
    return [rng.uniform(lo, hi) for _ in range(n)]


def _rand_mixed_numeric_list(rng: random.Random, n: int) -> list:
    """A list that may include integers and floats mixed."""
    choices = [rng.randint(-100, 500), rng.uniform(-100.0, 500.0)]
    return [rng.choice(choices) for _ in range(n)]


# Generate all test data upfront with fixed seed
rng = random.Random(SEED)

# Median test data
median_test_data = [
    [],  # empty
    [42.0],  # single float
    [42],  # single int
    [1.0, 2.0],  # two floats
    [1, 2],  # two ints
    [1, 2.5, 3, 4.7, 5],  # mixed
]
for _ in range(NUM_RANDOM_CASES):
    n = rng.randint(1, 100)
    median_test_data.append(_rand_mixed_list(rng, n))

# Quantile test data
quantile_test_data = []
for q in [0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0]:
    quantile_test_data.append(([], q))  # empty
    quantile_test_data.append(([42.0], q))  # single float
    quantile_test_data.append(([42], q))  # single int

for _ in range(NUM_RANDOM_CASES):
    n = rng.randint(2, 50)
    xs = _rand_mixed_list(rng, n)
    q = rng.choice([0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0])
    quantile_test_data.append((xs, q))

# IQR bounds test data
iqr_test_data = [
    [],  # empty
    [42.0],  # single float
    [42],  # single int
    [1, 2.5, 3, 4.7, 5],  # mixed
]
for _ in range(NUM_RANDOM_CASES):
    n = rng.randint(1, 50)
    iqr_test_data.append(_rand_mixed_list(rng, n))

# Clipped range test data
clipped_range_test_data = [
    [],  # empty
    [42.0],  # single float
    [42],  # single int
]
for _ in range(NUM_RANDOM_CASES):
    n = rng.randint(1, 50)
    clipped_range_test_data.append(_rand_positive_list(rng, n))

# Speedup median test data
speedup_median_test_data = [
    ([], [1, 2, 3]),  # empty py
    ([1, 2, 3], []),  # empty rust
    ([], []),  # both empty
    ([-1, -2], [1, 2]),  # negative py
    ([1, 2], [0, 0]),  # zero rust
    ([1, 2, 3], [4, 5, 6]),  # valid
    ([1, 2], [3, 4, 5]),  # different lengths
]
for _ in range(NUM_RANDOM_CASES):
    n_py = rng.randint(1, 20)
    n_rust = rng.randint(1, 20)
    py_ms = _rand_positive_list(rng, n_py)
    rust_ms = _rand_positive_list(rng, n_rust)
    speedup_median_test_data.append((py_ms, rust_ms))

# Speedup per round test data
speedup_per_round_test_data = [
    ([1, 2], [1]),  # length mismatch
    ([1, 2], [0, 3]),  # zero rust
    ([1, 2], [-1, 3]),  # negative rust
    ([1.0, 2.0, 3.0], [4.0, 5.0, 6.0]),  # valid
    ([1, 2.0, 3], [4, 5.0, 6]),  # mixed
]
for _ in range(NUM_RANDOM_CASES):
    n = rng.randint(1, 20)
    py_ms = _rand_mixed_list(rng, n)
    rust_ms = _rand_positive_list(rng, n)
    speedup_per_round_test_data.append((py_ms, rust_ms))

# Stability test data
stability_test_data = [
    ([], 1.0),  # empty rounds
    ([1.0, 2.0], None),  # None median
    ([1.0, 2.0], 0.0),  # zero median
]

# Boundary cases
for rel_diff in [0.05, 0.10, 0.1001, 0.15]:
    speedup_med = 2.0
    mrr = speedup_med * (1 + rel_diff)
    speedups_round = [mrr - 0.1, mrr, mrr + 0.1]
    stability_test_data.append((speedups_round, speedup_med))

for _ in range(NUM_RANDOM_CASES):
    n = rng.randint(1, 20)
    speedups_round = _rand_positive_list(rng, n)
    speedup_med = rng.uniform(0.5, 5.0)
    stability_test_data.append((speedups_round, speedup_med))


# ---------------------------------------------------------------------------
# Test functions
# ---------------------------------------------------------------------------
class TestMedianCrossCheck:
    """Cross-check median function implementations."""
    
    @pytest.mark.parametrize("xs", median_test_data)
    def test_median(self, xs):
        """Test median function agreement."""
        if not xs:  # Empty case
            with pytest.raises(ValueError):
                ref.median(xs)
            with pytest.raises(ValueError):
                rr.median(xs)
        else:
            ref_result = ref.median(xs)
            rr_result = rr.median(xs)
            assert ref_result == pytest.approx(rr_result, rel=1e-12)


class TestQuantileType7CrossCheck:
    """Cross-check quantile_type7 function implementations."""
    
    @pytest.mark.parametrize("xs,q", quantile_test_data)
    def test_quantile_type7(self, xs, q):
        """Test quantile_type7 function agreement."""
        if not xs:  # Empty case
            with pytest.raises(ValueError):
                ref.quantile_type7(xs, q)
            with pytest.raises(ValueError):
                rr.quantile_type7(xs, q)
        else:
            ref_result = ref.quantile_type7(xs, q)
            rr_result = rr.quantile_type7(xs, q)
            assert ref_result == pytest.approx(rr_result, rel=1e-12)


class TestIQRBoundsCrossCheck:
    """Cross-check iqr_bounds function implementations."""
    
    @pytest.mark.parametrize("xs", iqr_test_data)
    def test_iqr_bounds(self, xs):
        """Test iqr_bounds function agreement."""
        if not xs:  # Empty case
            with pytest.raises(ValueError):
                ref.iqr_bounds(xs)
            with pytest.raises(ValueError):
                rr.iqr_bounds(xs)
        else:
            q1_ref, q3_ref = ref.iqr_bounds(xs)
            q1_rr, q3_rr = rr.iqr_bounds(xs)
            assert q1_ref == pytest.approx(q1_rr, rel=1e-12)
            assert q3_ref == pytest.approx(q3_rr, rel=1e-12)


class TestClippedRangeCrossCheck:
    """Cross-check clipped_range function implementations."""
    
    @pytest.mark.parametrize("xs", clipped_range_test_data)
    def test_clipped_range(self, xs):
        """Test clipped_range function agreement."""
        if not xs:  # Empty case
            with pytest.raises(ValueError):
                ref.clipped_range(xs)
            with pytest.raises(ValueError):
                rr.clipped_range(xs)
        else:
            lo_ref, hi_ref = ref.clipped_range(xs)
            lo_rr, hi_rr = rr.clipped_range(xs)
            assert lo_ref == pytest.approx(lo_rr, rel=1e-12)
            assert hi_ref == pytest.approx(hi_rr, rel=1e-12)


class TestSpeedupMedianCrossCheck:
    """Cross-check speedup_median function implementations."""
    
    @pytest.mark.parametrize("py_ms,rust_ms", speedup_median_test_data)
    def test_speedup_median(self, py_ms, rust_ms):
        """Test speedup_median function agreement."""
        ref_result = ref.speedup_median(py_ms, rust_ms)
        rr_result = rr.speedup_median(py_ms, rust_ms)
        
        if ref_result is None:
            assert rr_result is None
        else:
            assert rr_result is not None
            assert ref_result == pytest.approx(rr_result, rel=1e-12)


class TestSpeedupPerRoundCrossCheck:
    """Cross-check speedup_per_round function implementations."""
    
    @pytest.mark.parametrize("py_ms,rust_ms", speedup_per_round_test_data)
    def test_speedup_per_round(self, py_ms, rust_ms):
        """Test speedup_per_round function agreement."""
        if len(py_ms) != len(rust_ms):
            with pytest.raises(ValueError):
                ref.speedup_per_round(py_ms, rust_ms)
            with pytest.raises(ValueError):
                rr.speedup_per_round(py_ms, rust_ms)
        elif any(r <= 0 for r in rust_ms):
            with pytest.raises(ValueError):
                ref.speedup_per_round(py_ms, rust_ms)
            with pytest.raises(ValueError):
                rr.speedup_per_round(py_ms, rust_ms)
        else:
            ref_result = ref.speedup_per_round(py_ms, rust_ms)
            rr_result = rr.speedup_per_round(py_ms, rust_ms)
            assert len(ref_result) == len(rr_result)
            for ref_val, rr_val in zip(ref_result, rr_result):
                assert ref_val == pytest.approx(rr_val, rel=1e-12)


class TestStabilityCrossCheck:
    """Cross-check stability function implementations."""
    
    @pytest.mark.parametrize("speedups_round,speedup_med", stability_test_data)
    def test_stability(self, speedups_round, speedup_med):
        """Test stability function agreement."""
        ref_result = ref.stability(speedups_round, speedup_med)
        rr_result = rr.stability(speedups_round, speedup_med)
        assert ref_result == rr_result


# ---------------------------------------------------------------------------
# Summary test to count total cases
# ---------------------------------------------------------------------------
def test_total_case_count():
    """Count total test cases to verify coverage."""
    total_cases = (
        len(median_test_data) +
        len(quantile_test_data) +
        len(iqr_test_data) +
        len(clipped_range_test_data) +
        len(speedup_median_test_data) +
        len(speedup_per_round_test_data) +
        len(stability_test_data)
    )
    # Expected: 6 + 200 = 206 median cases
    # 21 + 200 = 221 quantile cases (7 quantiles × 3 cases)  
    # 4 + 200 = 204 iqr cases
    # 3 + 200 = 203 clipped_range cases
    # 7 + 200 = 207 speedup_median cases
    # 5 + 200 = 205 speedup_per_round cases
    # 7 + 200 = 207 stability cases
    # Total: 206 + 221 + 204 + 203 + 207 + 205 + 207 = 1453
    assert total_cases == 1453
    assert True  # Dummy assertion to mark test as passed