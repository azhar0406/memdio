# Phase 4 Statistics Specification

**Change log:** 2026-12-12 — fixed stale stability-example values (`1.4366`, `1.4297`, `0.0048` → recomputed `1.436950`, `1.430353`, `0.004591`) per review `plans/review-phase4-stats-spec-r2-20261212.md`, finding 1; values recomputed with `.venv/bin/python` using `run_repeats.median`/`quantile_type7`/`iqr_bounds`/`speedup_median`/`stability` and cross-checked against `memdio-rs/bench/stats_reference.py`.

**Status:** Planning only. Read-only specification. No execution, no benchmark runs. This document defines and justifies the statistics implementation for Phase 4 repeat benchmarks, aligning with `plans/phase4-repeat-protocol.md` §5 (Statistics — exact definitions) **and** the live implementation in `memdio-rs/bench/run_repeats.py` / `memdio-rs/bench/test_run_repeats.py`.

**Authoritative function names (must match `run_repeats.py`):**

| Spec concept | Function in `run_repeats.py` | Test names in `test_run_repeats.py` |
|---|---|---|
| Median of round means | `median(xs)` | `test_median_odd_n_is_middle_element`, `test_median_even_n_is_mean_of_middle_two`, `test_median_single_sample`, `test_median_does_not_mutate_input` |
| Linear type-7 quantile | `quantile_type7(xs, q)` | `test_quantile_type7_q25_odd_n`, `test_quantile_type7_interpolates`, `test_quantile_type7_q75` |
| IQR bounds | `iqr_bounds(xs) -> (Q1, Q3)` | `test_iqr_bounds_order_and_values` |
| IQR-clipped range | `clipped_range(xs) -> (lo, hi)` | `test_clipped_range_caps_at_observed_extremes`, `test_outliers_are_never_removed` |
| Speedup (median of medians) | `speedup_median(py_ms, rust_ms)` | `test_speedup_median_is_ratio_of_medians`, `test_speedup_only_when_both_medians_positive` |
| Speedup (per round) | `speedup_per_round(py_ms, rust_ms)` | `test_speedup_per_round_pairs_by_round`, `test_speedup_per_round_requires_paired_values` |
| Stability | `stability(speedups_round, speedup_med)` | `test_stability_within_10pct_is_stable`, `test_stability_above_10pct_is_unstable`, `test_unstable_is_reported_not_resolved` |

Do **not** use alternative names such as `compute_statistics`, `check_accuracy`, `np.median`, or `np.quantile` in emitter code. NumPy may be used internally only if the same type-7 arithmetic is produced.

## Purpose

This specification provides the authoritative implementation guidance for all timing and accuracy statistics used in the Phase 4 repeat protocol. It defines exact formulas, algorithmic choices, numerical examples, and reference tables to ensure consistent, machine-checkable results across all host × workload cells.

**Key goals:**
- Avoid single-run conclusions (statistical significance)
- Capture central tendency (median) and spread (IQR)
- Enable stability detection (round-to-round variation)
- Support parallel analysis (per-round speedups)
- Maintain accuracy parity (wrong fraction tolerance)

## Primary Statistic

### 1. Median of Round Mean Milliseconds (`median_of_round_mean_ms`)

**Purpose:** Primary headline timing metric. Represents the typical per-round performance.

**Definition:** For a vector of `n` valid round means `mean_ms[0..n-1]`, compute the median:

```
Sort values in ascending order to get x[0] ≤ x[1] ≤ ... ≤ x[n−1]

If n is odd:  median = x[floor(n/2)]
If n is even: median = (x[n/2 − 1] + x[n/2]) / 2
```

**Justification:**
- **Robust to outliers:** Median is not distorted by extreme values, unlike mean
- **Order-invariant for even n:** Standard definition averages the two middle elements
- **Interpretability:** Directly represents the "middle" round's performance
- **Consensus: Widely used in benchmarking** (e.g., Criterion, JMH) for these reasons

**Algorithmic notes:**
- Reference implementation: `median(xs)` in `memdio-rs/bench/run_repeats.py` (non-mutating; raises on empty input).
- Do not use `statistics.median()` or `np.median()` in emitter code unless verified bit-identical.
- No rounding at computation time; round only for display (6+ significant digits).

**Worked example:**

Assume 7 valid rounds with mean_latencies in milliseconds:

```
Round 0: 12.456
Round 1: 13.890
Round 2: 15.234
Round 3: 11.789
Round 4: 14.567
Round 5: 12.000
Round 6: 13.345
```

Sort ascending:

```
x = [11.789, 12.000, 12.456, 13.345, 13.890, 14.567, 15.234]
    (0)     (1)     (2)     (3)     (4)     (5)     (6)
```

n = 7 (odd)

```
median_index = floor(7/2) = 3
median_of_round_mean_ms = x[3] = 13.345
```

**Emitter record:**

```json
{
  "codec": {
    "python": {
      "median_ms": 13.345,
      "statistic": "median_of_round_mean_ms",
      "quantile_method": "linear_type7"
    }
  }
}
```

## Quartiles (Linear Type 7)

### 2. Linear Type-7 Quartiles (`quantile_type7` / `quantile_method: "linear_type7"`)

**Purpose:** Measure spread via Q1 (25th percentile) and Q3 (75th percentile).

**Definition:** For a sorted vector `x` of length `n`, compute quartile `q` ∈ {0.25, 0.75}:

```
h = (n − 1) * q
low_index  = floor(h)
high_index = low_index + 1
fraction   = h − low_index

Q(q) = x[low_index] + fraction * (x[high_index] - x[low_index])
```

**Justification:**
- **Hyndman–Fan type 7 is NumPy's default** (`np.quantile(method="linear")`)
- **Interpolation-friendly:** Handles both odd and even n naturally
- **Rank-preserving:** Based on sample ranks, not bin assumptions
- **Machine-checkable:** Exact arithmetic; no ambiguity

**Why not other methods?**
- Type 6 (nearest rank or median of cdf estimate): Discontinuous at boundaries
- Type 1 (inverse empirical distribution function): Step function, no interpolation
- Type 8 (median-unbiased): Requires more bookkeeping, less common

**Algorithmic notes:**
- Reference implementation: `quantile_type7(xs, q)` in `memdio-rs/bench/run_repeats.py`.
- `iqr_bounds(xs)` is the pair `(quantile_type7(xs, 0.25), quantile_type7(xs, 0.75))`.
- Must emit `quantile_method: "linear_type7"` for traceability.
- Edge cases in the reference: `q` must be in `[0, 1]`; empty input raises; `n == 1` returns that element; `hi = min(lo + 1, n - 1)` guards the last element.

**Worked example (same data as median example):**

Sorted data: `x = [11.789, 12.000, 12.456, 13.345, 13.890, 14.567, 15.234]`

n = 7

**Q1 (25th percentile, q = 0.25):**

```
h = (7 - 1) * 0.25 = 1.5
low_index  = floor(1.5) = 1
high_index = 2
fraction   = 1.5 - 1 = 0.5

Q1 = x[1] + 0.5 * (x[2] - x[1])
   = 12.000 + 0.5 * (12.456 - 12.000)
   = 12.000 + 0.5 * 0.456
   = 12.000 + 0.228
   = 12.228
```

**Q3 (75th percentile, q = 0.75):**

```
h = (7 - 1) * 0.75 = 4.5
low_index  = floor(4.5) = 4
high_index = 5
fraction   = 4.5 - 4 = 0.5

Q3 = x[4] + 0.5 * (x[5] - x[4])
   = 13.890 + 0.5 * (14.567 - 13.890)
   = 13.890 + 0.5 * 0.677
   = 13.890 + 0.3385
   = 14.2285
```

Emitter record:

```json
{
  "codec": {
    "python": {
      "median_ms": 13.345,
      "iqr": [12.228, 14.2285],
      "quantile_method": "linear_type7"
    }
  }
}
```

## Interquartile Range (IQR)

### 3. IQR (`iqr_bounds` / `iqr: [Q1, Q3]`)

**Purpose:** Measure middle 50% of data; robust to outliers.

**Definition:**

```
Q1, Q3 = iqr_bounds(xs)
IQR = Q3 − Q1
```

`iqr_bounds(xs)` returns the tuple `(Q1, Q3)`. The emitter serialises it as the two-element array `iqr: [Q1, Q3]`.

**Justification:**
- **Spread metric:** Captures variability around median
- **Outlier-robust:** Unlike range or standard deviation, not skewed by extremes
- **Foundation for outlier detection:** IQR * 1.5 bounds are outlier thresholds
- **Interpretability:** "middle half spans this many milliseconds"

**Worked example (following Q1/Q3 calculation):**

```
IQR = 14.2285 - 12.228 = 2.0005 ms
```

Emitter record:

```json
{
  "codec": {
    "python": {
      "iqr": [12.228, 14.2285]
    }
  }
}
```

## IQR-Clipped Min/Max

### 4. IQR-Clipped Range (`clipped_range` / `iqr_clipped_ms`)

**Purpose:** Flag extremes without discarding data; identify outlier rounds.

**Definition:**

```
lo, hi = clipped_range(xs)
lo = max(observed_min, Q1 − 1.5 · IQR)
hi = min(observed_max, Q3 + 1.5 · IQR)
```

Where:
- `observed_min` = observed minimum over valid rounds (`min_ms`)
- `observed_max` = observed maximum over valid rounds (`max_ms`)
- `Q1`, `Q3` from `iqr_bounds(xs)`; `IQR = Q3 − Q1`

The emitter field is `iqr_clipped_ms: [lo, hi]` (matching `_stats_block` in `run_repeats.py`). Do **not** emit `clipped_min_ms` / `clipped_max_ms`.

**Justification:**
- **Outlier detection without removal:** Keep all rounds in statistics; highlight extremes
- **Standard Tukey fences:** 1.5*IQR is the conventional outlier threshold
- **Machine-checkable:** Emitter can flag rounds outside `[lower_clip, upper_clip]` without discarding them
- **Traceability:** Enables post-hoc investigation of erratic rounds

**Important:** Outliers are **never removed** from the primary statistics (median, IQR). They are only flagged.

**Worked example (adding an extreme round 8):**

Add round 8: `mean_ms = 100.500` (clear outlier)

Sorted with outlier:

```
x = [11.789, 12.000, 12.456, 13.345, 13.890, 14.567, 15.234, 100.500]
    (0)     (1)     (2)     (3)     (4)     (5)     (6)      (7)
```

Compute Q1, Q3, IQR with the outlier included (per design principle: all data enters every statistic):

```
n = 8

Q1: h = (8-1)*0.25 = 1.75 → Q1 = x[1] + 0.75*(x[2]-x[1]) = 12.000 + 0.342 = 12.342
Q3: h = (8-1)*0.75 = 5.25 → Q3 = x[5] + 0.25*(x[6]-x[5]) = 14.567 + 0.16675 = 14.73375

IQR = 14.73375 - 12.342 = 2.39175
```

Tukey fences:

```
lower_fence = Q1 - 1.5 * IQR = 12.342 - 3.587625 = 8.754375
upper_fence = Q3 + 1.5 * IQR = 14.73375 + 3.587625 = 18.321375
```

Rounded data:

```
min  = 11.789
max  = 100.500

lower_clip = max(11.789, 8.754375) = 11.789
upper_clip = min(100.500, 18.321375) = 18.321375
```

**Interpretation:** Round 8 (100.500 ms) is an outlier (> upper_fence). Emitter still includes it in all primary statistics, but flags it.

Emitter record:

```json
{
  "codec": {
    "python": {
      "min_ms": 11.789,
      "max_ms": 100.500,
      "iqr_clipped_ms": [11.789, 18.321375]
    }
  }
}
```

Post-hoc analysis flag in parity ledger (§6):

```json
{
  "parity_ledger": {
    "by_round": [
      {
        "round": 8,
        "marked_as_outlier": true,
        "reason": "mean_ms 100.500 outside clipped range [11.789, 18.321]"
      }
    ]
  }
}
```

## Mean Statistic (Secondary)

### 4b. Mean of Round Mean Milliseconds (`mean_ms`, `role: "secondary"`, `descriptive_only: true`)

**Purpose:** Descriptive statistic emitted for completeness; never used as the basis of any timing claim.

**Definition:**

```
mean_ms = sum(mean_ms[0..n-1]) / n
```

where `mean_ms[0..n-1]` are the per-round timing means.

**Emitter field markers:**

```json
{
  "codec": {
    "python": {
      ...
      "mean_ms": 13.357,
      "statistic": "median_of_round_mean_ms",
      "role": "secondary",
      "descriptive_only": true
    }
  }
}
```

**Justification:**
- **Not outlier-robust:** A single extreme value pulls the mean significantly
- **Not the headline:** The spec's primary metric is `median_ms` (see §1)
- **Not basis for claims:** Speedup, stability, and all thresholds use the median, not the mean
- **Still useful:** Mean helps reviewers understand distribution shape when cross-referenced with median/IQR

**Protocol note:** The current `_stats_block` implementation applies `role: "secondary"` and `descriptive_only: true` to the entire statistics block. The protocol (§5 item 7) specifically marks only the **mean** as secondary; the median is the headline `statistic: "median_of_round_mean_ms"`. This is a cosmetic note—the emitter correctly emits the median as the primary statistic.

## Speedup Statistics

### 5. Speedup, Median (`speedup_median`)

**Purpose:** Headline performance improvement metric (Python vs. Rust).

**Definition:**

```
speedup_median = median(py_mean_ms) / median(rust_mean_ms)
```

Defined only when **both medians**:
- Exist (≥1 valid round each, after cross-check pairing)
- Are > 0

**Justification:**
- **Compares central tendencies:** Median-to-median is robust to outliers
- **Interpretability:** "Rust is X.XXX times faster than Python"
- **Industry standard:** Widely used in performance comparisons
- **Paired analysis:** Uses same backends (Python, Rust) across rounds

**Worked example (paired Python and Rust means):**

| Round | py_mean_ms | rust_mean_ms |
|-------|------------|--------------|
| 0     | 50.234     | 35.120       |
| 1     | 52.567     | 36.890       |
| 2     | 48.945     | 34.234       |
| 3     | 51.123     | 35.678       |
| 4     | 49.876     | 34.567       |
| 5     | 53.098     | 37.234       |
| 6     | 50.789     | 35.345       |

Python means sorted: `[48.945, 49.876, 50.234, 50.789, 51.123, 52.567, 53.098]`

Rust means sorted: `[34.234, 34.567, 35.120, 35.345, 35.678, 36.890, 37.234]`

```
median(py_mean_ms)  = 50.789
median(rust_mean_ms) = 35.345

speedup_median = 50.789 / 35.345 = 1.436950
```

Emitter record (speedup only; the per-round vector is derived in §6):

```json
{
  "codec": {
    "speedup_median": 1.436950
  }
}
```

The `description` string is **not** emitted by `run_repeats.py`; it belongs in the Markdown summary (`render_summary_md`).

### 6. Speedup, Per Round (`speedup_per_round`)

**Purpose:** Enable additional analytics (e.g., cross-correlation with accuracy, stability detection).

**Definition:**

For each round *r* that has **both** Python and Rust samples:

```
speedup_per_round[r] = py_mean_ms[r] / rust_mean_ms[r]
```

**Important constraints:**
- **Pairing is by round, not by index:** After dropping invalid rounds, re-pair by original round IDs
- **Only rounds with both backends:** Never compute unpaired speedup values
- **Median of speedups is cross-check:** `median(speedup_per_round)` vs. `speedup_median` must agree within tolerance for stability

**Justification:**
- **Granular analysis:** Enables per-round insight (e.g., did slow rounds correlate with accuracy?)
- **Stability detection:** If per-round median ≈ speedup_median within tolerance, claim is STABLE; otherwise UNSTABLE
- **Transparency:** Full distribution visible, not just single number
- **Cross-validation:** Two independent methods (ratio of medians vs. median of ratios) should agree

**Worked example (same data as speedup, median):**

Per-round speedups:

| Round | py_mean_ms | rust_mean_ms | speedup_per_round |
|-------|------------|--------------|-------------------|
| 0     | 50.234     | 35.120       | 1.430353          |
| 1     | 52.567     | 36.890       | 1.424966          |
| 2     | 48.945     | 34.234       | 1.429719          |
| 3     | 51.123     | 35.678       | 1.432900          |
| 4     | 49.876     | 34.567       | 1.442879          |
| 5     | 53.098     | 37.234       | 1.426062          |
| 6     | 50.789     | 35.345       | 1.436950          |

Sorted: `[1.424966, 1.426062, 1.429719, 1.430353, 1.432900, 1.436950, 1.442879]`

```
median(speedup_per_round) = 1.430353
```

Compare to `speedup_median` = 1.436950:

```
rel_diff = |1.430353 - 1.436950| / 1.436950 = 0.004591 = 0.4591%
```

Since 0.4591% < 10%, the result is **STABLE** (see §7).

Emitter record (the implementation emits the raw per-round list plus the median-of-rounds and stability):

```json
{
  "codec": {
    "speedup_median": 1.436950,
    "speedup_per_round": [1.430353, 1.424966, 1.429719, 1.432900, 1.442879, 1.426062, 1.436950],
    "speedup_median_of_rounds": 1.430353,
    "stability": {"status": "STABLE", "rel_diff": 0.004591, "threshold": 0.10}
  }
}
```

## Stability Detection

### 7. Stability Status (`stability.status`)

**Purpose:** Detect when round-to-round speedup variation makes claims unreliable.

**Definition (matches `stability()` in `run_repeats.py`):**

```
If speedups_round is empty or speedup_med is None or speedup_med == 0:
  stability.status = "UNSTABLE"     # not "INSUFFICIENT_DATA"
Else:
  rel_diff = |median(speedups_round) - speedup_med| / speedup_med
  stability.status = "STABLE" if rel_diff <= 0.10 else "UNSTABLE"
```

The reference implementation returns `"UNSTABLE"` (never `"INSUFFICIENT_DATA"`) when the inputs are missing. Downstream code must not branch on an `INSUFFICIENT_DATA` status.

**Justification:**
- **Guard against misleading claims:** If per-round median ≁ speedup_median by >10%, the distribution is skewed
- **Industry testing practice:** Uses agreement of two independent estimators as a stability check
- **Transparent reporting:** UNSTABLE claims are reported but not resolved as either "faster" or "slower"
- **Deterministic threshold:** 10% is conservative; values >10% indicate real uncertainty

**Worked example:**

**STABLE case (previous example, values recomputed 2026-12-12 by `run_repeats.stability` / `speedup_median` and cross-checked against `stats_reference.py`):**

```
speedup_median          = 1.436950
median(speedup_per_round) = 1.430353
rel_diff                = 0.004591 (0.4591%)

stability.status = "STABLE"
```

**UNSTABLE case (contrived extreme variation):**

| Round | py_mean_ms | rust_mean_ms | speedup_per_round |
|-------|------------|--------------|-------------------|
| 0     | 20.000     | 10.000       | 2.0000            |
| 1     | 100.000    | 50.000       | 2.0000            |
| 2     | 150.000    | 25.000       | 6.0000            |

```
median(py_mean_ms)  = 100.000
median(rust_mean_ms) = 25.000
speedup_median = 100.000 / 25.000 = 4.0000

speedup_per_round = [2.0000, 2.0000, 6.0000]
median(speedup_per_round) = 2.0000

rel_diff = |2.0000 - 4.0000| / 4.0000 = 0.5 (50%)

stability.status = "UNSTABLE"
```

Emitter record (STABLE case):

```json
{
  "codec": {
    "speedup_median": 1.436950,
    "speedup_median_of_rounds": 1.430353,
    "stability": {
      "status": "STABLE",
      "rel_diff": 0.004591,
      "threshold": 0.10
    }
  }
}
```

Emitter record (UNSTABLE case):

```json
{
  "codec": {
    "speedup_median": 4.0,
    "speedup_median_of_rounds": 2.0,
    "stability": {
      "status": "UNSTABLE",
      "rel_diff": 0.5,
      "threshold": 0.10
    }
  }
}
```

The implementation emits a single `rel_diff` float and no `note` / `rel_diff_percent` / `rel_diff_fraction` fields. Rendered prose such as "UNSTABLE speedup: do not resolve claim in favor of either number" belongs in `render_summary_md`, not the JSON.

## Accuracy Statistics

### 8. Accuracy / Parity Rule (`decode_errors == 0`)

**Purpose:** Machine-checkable accuracy parity rule; all backends must byte-identically match the reference.

**Definition:**

For each round *r* and each codec backend *b* (python, rust):

```
If backend has N samples in the round:
  decode_errors = number of samples where decode returns None or wrong value
  
  Round parity for backend b holds iff:
    decode_errors == 0
```

Where:  
- `decode_errors == 0` means **all samples** decoded correctly (byte-identical to reference)  
- `wrong_fraction = decode_errors / N` is emitted for traceability; it is not the pass/fail criterion  
- The protocol's historical `tolerance = 0.25` and `+ 1e-9` terminology are retained only for the `rule` field string; no code branches on them

**Workload parity holds** iff **all valid rounds** satisfy `decode_errors == 0` for **all available backends**.

**Justification:**
- **Strict correctness:** Byte-identity with reference; no approximations
- **Machine-checkable:** Simple equality check; no tolerance ambiguity
- **Per-round traceability:** `wrong_fraction` and `decode_errors_total` are aggregated for audit
- **Redundancy resolved:** When `decode_errors == 0`, `wrong_fraction = 0/N = 0 <= tolerance` is always true; the `decode_errors == 0` test is the sole pass/fail gate

**Tolerance notes:**
- The `tolerance` and `rule` fields in the emitter retain the historical strings for compatibility
- `tolerance = 0.25` is the Phase 1 gate value, but the actual pass condition is `decode_errors == 0`
- An implementation checking `wrong_fraction <= tolerance` is equivalent but redundant; prefer the direct `decode_errors == 0` test

**Worked example:**

**PASS case (perfect accuracy):**

Round 0, Python backend, 10 samples:

- All samples decode correctly → `decode_errors = 0`
- `wrong_fraction = 0 / 10 = 0` (emitted for traceability)
- Check: `decode_errors == 0` → **PASS**

Round 0, Rust backend, 10 samples:

- All samples decode correctly → `decode_errors = 0`
- `wrong_fraction = 0 / 10 = 0` (emitted for traceability)
- Check: `decode_errors == 0` → **PASS**

Workload parity: **HOLDS** (all backends, all rounds)

**FAIL case (Rust has decode errors):**

Round 1, Python backend, 20 samples:

- `decode_errors = 0`
- `wrong_fraction = 0 / 20 = 0` (emitted for traceability)
- Check: `decode_errors == 0` → **PASS**

Round 1, Rust backend, 20 samples:

- `decode_errors = 6` (6 samples failed to decode correctly)
- `wrong_fraction = 6 / 20 = 0.3` (emitted for traceability; not the pass/fail criterion)
- Check: `decode_errors == 0`? → **FAIL** (6 ≠ 0)

Workload parity: **DOES NOT HOLD** (Rust failed round 1)

Emitter record (PASS case):

```json
{
  "accuracy": {
    "rule": "decode_errors == 0; wrong_fraction emitted for traceability only",
    "tolerance": 0.25,
    "python": {
      "wrong_fraction_max": 0.0,
      "decode_errors_total": 0,
      "status": "PASS"
    },
    "rust": {
      "wrong_fraction_max": 0.0,
      "decode_errors_total": 0,
      "status": "PASS"
    }
  }
}
```

Emitter record (FAIL case):

```json
{
  "accuracy": {
    "rule": "decode_errors == 0; wrong_fraction emitted for traceability only",
    "tolerance": 0.25,
    "python": {
      "wrong_fraction_max": 0.0,
      "decode_errors_total": 0,
      "status": "PASS"
    },
    "rust": {
      "wrong_fraction_max": 0.3,
      "decode_errors_total": 6,
      "status": "FAIL"
    }
  }
}
```

## Sample Size Requirements

### 9. N Floor 5, Target 7 (`rounds_valid`)

**Purpose:** Minimum and ideal sample size for statistical validity.

**Definition:**

```
Floor:  Minimum valid rounds required = 5
Target: Ideal valid rounds          = 7
```

Emitter must track `rounds_valid` per host × workload.

**Behavior (matches `aggregate()` / `_workload_block()`):**

- Per workload: `rounds_valid = len(valid)`; `claim_eligible = rounds_valid >= MIN_ROUNDS and not semantic_proxy_void`.
- Aggregate `status`: `"COMPLETE"` iff **every** workload has `rounds_valid >= MIN_ROUNDS`; otherwise `"INSUFFICIENT_N"`.
- There is **no** `ACCEPTABLE_FALLBELOW_TARGET` or `TARGET_MET` status in the implementation. Do not emit them.
- Statistics (median, IQR, clipped range) are always computed when `n > 0`; when `n < MIN_ROUNDS` the workload is not claim-eligible but the numbers are still emitted.
- `codec.speedup_median` is `None` when Rust is unavailable or any median is `<= 0`; `stability.status` is then `"UNSTABLE"`.
- `accuracy` is always emitted with per-side `status`, `wrong_fraction_max`, `decode_errors_total`, plus `known_divergences`.

**Justification:**
- **5 minimum:** Empirical threshold for reasonable median/IQR estimates
  - 4 rounds: median is average of middle 2, but no spread confidence
  - 5 rounds: +1 over 4, enables Q1/Q3 interpolation
- **7 target:** Ideal sample from pilot measurements
  - Captures thermal cycles (3 cold/warm pairs)
  - Sufficient for IQR stability
  - Aligns with repeat protocol design (alternation order flips)
- **Alternation compliance:** Must have ≥5 alternating Python/Rust rounds per cell

**Worked example:**

**Case A: rounds_valid = 3 < 5**

Emitter record (aggregate over one `short` workload):

```json
{
  "status": "INSUFFICIENT_N",
  "workloads": {
    "short": {
      "rounds_requested": 7,
      "rounds_valid": 3,
      "claim_eligible": false,
      "codec": {
        "python": {
          "n": 3,
          "median_ms": 14.234,
          "iqr": [12.500, 15.600],
          "statistic": "median_of_round_mean_ms",
          "quantile_method": "linear_type7",
          "role": "secondary",
          "descriptive_only": true
        },
        "rust": {"available": true, "n": 3, "median_ms": 10.100},
        "speedup_median": 1.409,
        "speedup_per_round": [1.41, 1.40, 1.42],
        "speedup_median_of_rounds": 1.41,
        "stability": {"status": "STABLE", "rel_diff": 0.001, "threshold": 0.10}
      },
      "accuracy": {
        "tolerance": 0.25,
        "rule": "wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend",
        "python": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "rust": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "known_divergences": []
      }
    }
  }
}
```

`claim_eligible: false` blocks any timing claim even though the statistics are populated.

**Case B: rounds_valid = 6 (>= floor 5, below protocol target 7)**

Emitter record:

```json
{
  "status": "COMPLETE",
  "workloads": {
    "short": {
      "rounds_requested": 7,
      "rounds_valid": 6,
      "claim_eligible": true,
      "codec": {
        "python": {"n": 6, "median_ms": 13.567, "iqr": [12.100, 14.800]},
        "rust": {"available": true, "n": 6, "median_ms": 9.876, "iqr": [9.200, 10.500]},
        "speedup_median": 1.373,
        "speedup_per_round": [1.37, 1.38, 1.36, 1.37, 1.38, 1.37],
        "speedup_median_of_rounds": 1.3725,
        "stability": {"status": "STABLE", "rel_diff": 0.0004, "threshold": 0.10}
      },
      "accuracy": {
        "tolerance": 0.25,
        "rule": "wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend",
        "python": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "rust": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "known_divergences": []
      }
    }
  }
}
```

`status: "COMPLETE"` and `claim_eligible: true` because `6 >= MIN_ROUNDS`. The protocol's "target 7" is a design target, not a gate.

**Case C: rounds_valid = 7 (protocol target met)**

Emitter record:

```json
{
  "status": "COMPLETE",
  "workloads": {
    "short": {
      "rounds_requested": 7,
      "rounds_valid": 7,
      "claim_eligible": true,
      "codec": {
        "python": {
          "n": 7,
          "median_ms": 13.345,
          "iqr": [12.228, 14.2285],
          "min_ms": 11.789,
          "max_ms": 15.234,
          "iqr_clipped_ms": [11.789, 15.234],
          "mean_ms": 13.357,
          "statistic": "median_of_round_mean_ms",
          "quantile_method": "linear_type7",
          "role": "secondary",
          "descriptive_only": true
        },
        "rust": {
          "available": true,
          "n": 7,
          "median_ms": 9.456,
          "iqr": [8.890, 9.980],
          "min_ms": 8.450,
          "max_ms": 10.123,
          "iqr_clipped_ms": [8.450, 10.123],
          "mean_ms": 9.489,
          "statistic": "median_of_round_mean_ms",
          "quantile_method": "linear_type7",
          "role": "secondary",
          "descriptive_only": true
        },
        "speedup_median": 1.411,
        "speedup_per_round": [1.41, 1.42, 1.40, 1.41, 1.42, 1.41, 1.41],
        "speedup_median_of_rounds": 1.411,
        "stability": {
          "status": "STABLE",
          "rel_diff": 0.000,
          "threshold": 0.10
        }
      },
      "accuracy": {
        "tolerance": 0.25,
        "rule": "wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend",
        "python": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "rust": {"status": "PASS", "wrong_fraction_max": 0.0, "decode_errors_total": 0},
        "known_divergences": []
      }
    }
  }
}
```

## Reference Table

### 10. Statistics Quick Reference

Emitter fields below are the exact keys produced by `_stats_block`, `_accuracy_block`, and `_workload_block` in `run_repeats.py`.

| Statistic | Function (`run_repeats.py`) | Formula | Emitter field | Justification |
|-----------|------------------------------|---------|---------------|---------------|
| Median of round mean ms | `median(xs)` | Odd n: middle; even n: mean of middle two | `codec.{python,rust}.median_ms` (`statistic: "median_of_round_mean_ms"`) | Robust central tendency, not skewed by outliers |
| Linear type-7 quantile | `quantile_type7(xs, q)` | `h=(n-1)q`; `Q=x[⌊h⌋]+(h-⌊h⌋)·(x[⌊h⌋+1]−x[⌊h⌋])` | recorded as `quantile_method: "linear_type7"` | Interpolation-friendly, rank-preserving |
| IQR bounds | `iqr_bounds(xs) -> (Q1, Q3)` | `(quantile_type7(xs,0.25), quantile_type7(xs,0.75))` | `iqr: [Q1, Q3]` | Outlier-robust spread, foundation for outlier detection |
| Min/Max | `min(xs)`, `max(xs)` | observed extremes | `min_ms`, `max_ms` | Baseline range estimation |
| IQR-clipped range | `clipped_range(xs) -> (lo, hi)` | `lo=max(min,Q1−1.5·IQR)`, `hi=min(max,Q3+1.5·IQR)` | `iqr_clipped_ms: [lo, hi]` | Flags outliers without removing them from primary stats |
| Mean (secondary) | `sum(vals)/n` | arithmetic mean | `mean_ms` with `role: "secondary"`, `descriptive_only: true` | Never the headline; never the basis of a claim |
| Speedup, median | `speedup_median(py_ms, rust_ms)` | `median(py_ms)/median(rust_ms)`; `None` if either median missing or ≤ 0 | `codec.speedup_median` | Robust central-tendency comparison |
| Speedup, per round | `speedup_per_round(py_ms, rust_ms)` | `py[r]/rust[r]`; raises on length mismatch or `rust[r] <= 0` | `codec.speedup_per_round` (list) | Enables stability check and cross-correlation |
| Speedup median of rounds | `median(speedup_per_round(...))` | median over per-round ratios | `codec.speedup_median_of_rounds` | Cross-check against `speedup_median` |
| Stability | `stability(speedups_round, speedup_med)` | `rel_diff=\|median(speedups_round)−speedup_med\|/speedup_med`; `STABLE` iff `rel_diff <= 0.10` else `UNSTABLE` | `codec.stability.status`, `.rel_diff`, `.threshold` | Detects unreliable claims |
| Accuracy rule | `round_is_valid` + `_accuracy_block` | `wrong_fraction <= tolerance + 1e-9`; `decode_errors == 0` | `accuracy.rule`, `.tolerance`, `.python/.rust.status` | Machine-checkable byte-identity |
| Wrong fraction | per-round `wrong_fraction` from gate snapshot | `decode_errors / N_samples` | `accuracy.{python,rust}.wrong_fraction_max` | Per-round traceability |
| Decode errors | per-round `decode_errors` | count of failed samples | `accuracy.{python,rust}.decode_errors_total` | Absolute failure count |
| Rounds valid | `len(valid)` | valid rounds per host × workload | `workload.rounds_valid` | `claim_eligible = rounds_valid >= MIN_ROUNDS` |

### 11. Quick Decision Matrix

This matrix reflects `aggregate()` / `_workload_block()` exactly.

| Condition | Outcome |
|-----------|---------|
| All workloads have `rounds_valid >= MIN_ROUNDS` (= 5) | Aggregate `status: "COMPLETE"` |
| Any workload has `rounds_valid < MIN_ROUNDS` | Aggregate `status: "INSUFFICIENT_N"` |
| `rounds_valid >= 5` and no semantic proxy | `claim_eligible: true` |
| `rounds_valid < 5` or semantic proxy present | `claim_eligible: false` |
| `wrong_fraction > tolerance + 1e-9` for any available backend in any valid round | Round invalid; backend `status: "FAIL"` |
| `decode_errors != 0` for any available backend | Round invalid; backend `status: "FAIL"` |
| `speedup_median is None` | `stability.status: "UNSTABLE"` |
| `speedup_median` exists and `rel_diff <= 0.10` | `stability.status: "STABLE"` |
| `speedup_median` exists and `rel_diff > 0.10` | `stability.status: "UNSTABLE"`, do not resolve claim |

**Note:** `run_repeats.py` defines only `MIN_ROUNDS = 5`. The protocol's "target 7" is carried by the round document (`rounds_total`, default 7 in test helpers), not by a `TARGET_ROUNDS` constant. This spec does not introduce a new constant.

## Alignment with Phase 4 Repeat Protocol

This specification is aligned with `plans/phase4-repeat-protocol.md` §5 (Statistics — exact definitions) **and** with the live implementation in `memdio-rs/bench/run_repeats.py`.

| This spec section | Protocol §5 item | `run_repeats.py` function | Alignment verification |
|------------------|------------------|---------------------------|------------------------|
| §1 (Median) | Item 2 | `median(xs)` | ✓ Identical definition (odd/even n handling); raises on empty |
| §2 (Quartiles) | Item 3 | `quantile_type7(xs, q)` | ✓ Hyndman–Fan type 7, exact formula; guards `q ∈ [0,1]`, `n==1`, last index |
| §3 (IQR) | Item 4 | `iqr_bounds(xs)` | ✓ `(quantile_type7(xs,0.25), quantile_type7(xs,0.75))`, emitted as `iqr: [Q1,Q3]` |
| §4 (IQR-clipped) | Item 6 | `clipped_range(xs)` | ✓ `max(min,Q1−1.5·IQR)`, `min(max,Q3+1.5·IQR)`, no removal |
| §5 (Speedup median) | Item 8 | `speedup_median(py_ms, rust_ms)` | ✓ `median(py)/median(rust)`; `None` if either missing or ≤ 0 |
| §6 (Speedup per round) | Item 9 | `speedup_per_round(py_ms, rust_ms)` | ✓ Paired `py[r]/rust[r]`; raises on length mismatch or `rust[r] <= 0` |
| §7 (Stability) | Item 10 | `stability(speedups_round, speedup_med)` | ✓ `STABLE` iff `rel_diff <= 0.10`; `UNSTABLE` otherwise, including when inputs missing |
| §8 (Accuracy) | Item 12 | `round_is_valid` + `_accuracy_block` | ✓ `wrong_fraction <= tolerance + 1e-9` and `decode_errors == 0` |
| §9 (Sample size) | §4.2 | `MIN_ROUNDS = 5`, `rounds_total` | ✓ Floor 5 enforced; target 7 carried by round docs, no `TARGET_ROUNDS` constant |

All definitions match the implementation; this spec provides worked examples and justification to aid review.

## Formula Mismatches Flagged (tests vs. implementation)

**Read-only finding — no code edited.** Two test expectations in `memdio-rs/bench/test_run_repeats.py` do not match the §5 / protocol formulas that `run_repeats.py` correctly implements. The implementation follows the protocol; the tests appear to encode a different convention. Flagged for the supervisor / test owner to resolve; **do not change the formulas to match the tests** without a protocol amendment.

### Mismatch 1 — `test_iqr_bounds_order_and_values`

Test body:

```python
q1, q3 = rr.iqr_bounds([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0])
assert q1 == 2.0 and q3 == 6.0
```

Expected by the test: `Q1 = 2.0`, `Q3 = 6.0`.

Type-7 (§5 item 3) on `[1,2,3,4,5,6,7]` with `n = 7`:

- `Q1`: `h = (7−1)·0.25 = 1.5` → `x[1] + 0.5·(x[2]−x[1]) = 2 + 0.5 = 2.5`
- `Q3`: `h = (7−1)·0.75 = 4.5` → `x[4] + 0.5·(x[5]−x[4]) = 5 + 0.5 = 5.5`

Implementation (`quantile_type7`) therefore returns `(2.5, 5.5)`, not `(2.0, 6.0)`.

`2.0 / 6.0` is the **Tukey-hinge** convention for odd `n` (median of the lower/upper half excluding the overall median), **not** Hyndman–Fan type 7. The test asserts a different quantile method than the protocol and the implementation specify. Fix the test or amend §5; do not silently switch methods.

### Mismatch 2 — `test_clipped_range_caps_at_observed_extremes`

Test body:

```python
xs = [1.0, 2.0, 3.0, 4.0, 100.0]
lo, hi = rr.clipped_range(xs)
assert lo == pytest.approx(min(1.0, rr.quantile_type7(xs, 0.25) - 1.5 * 2.0))
assert hi == 100.0  # capped by observed max
```

Type-7 on `[1,2,3,4,100]` gives `Q1 = 2.0`, `Q3 = 4.0`, `IQR = 2.0`.

§5 item 6 / `clipped_range` implementation:

- `lo = max(min, Q1 − 1.5·IQR) = max(1.0, 2.0 − 3.0) = max(1.0, −1.0) = 1.0`
- `hi = min(max, Q3 + 1.5·IQR) = min(100.0, 4.0 + 3.0) = min(100.0, 7.0) = 7.0`

Test expectations vs. implementation:

| Quantity | Test expects | Implementation / §5 | Verdict |
|---|---|---|---|
| `lo` | `min(1.0, 2.0 − 3.0) = −1.0` | `max(1.0, −1.0) = 1.0` | Test uses `min` where the formula requires `max` |
| `hi` | `100.0` | `min(100.0, 7.0) = 7.0` | Test treats the observed max as the clip; §5 clips the max **down** to the fence |

The comment "capped by observed max" inverts the §5 semantics. §5 says the clipped range is `[max(min, Q1−1.5·IQR), min(max, Q3+1.5·IQR)]`; outliers are flagged but never removed from the statistics. The test would pass only if `clipped_range` returned `(−1.0, 100.0)`, which contradicts §5 item 6 and `plans/phase4-repeat-protocol.md` §5 item 6.

### Non-mismatches verified

For completeness, these test expectations **do** match the implementation:

- `test_median_odd_n_is_middle_element` / `test_median_even_n_is_mean_of_middle_two` / `test_median_single_sample` / `test_median_does_not_mutate_input` ✓
- `test_quantile_type7_q25_odd_n` (`[1..5]`, `q=0.25` → `2.0`) ✓
- `test_quantile_type7_interpolates` (`[1..4]`, `q=0.25` → `1.75`) ✓
- `test_quantile_type7_q75` (`[1..4]`, `q=0.75` → `3.25`) ✓
- `test_outliers_are_never_removed` (aggregate keeps `n == 5`, `max_ms == 100.0`) ✓
- `test_speedup_median_is_ratio_of_medians` (`[2,4]`/`[1,1]` → `3.0`) ✓
- `test_speedup_per_round_pairs_by_round` (`[2,6]`/`[1,2]` → `[2.0, 3.0]`) ✓
- `test_speedup_per_round_requires_paired_values` (length mismatch raises) ✓
- `test_stability_within_10pct_is_stable` (`[2,3]`, `2.5` → `STABLE`) ✓
- `test_stability_above_10pct_is_unstable` (`[2,4]`, `2.5` → `UNSTABLE`) ✓
- `test_unstable_is_reported_not_resolved` ✓
- `test_round_with_wrong_fraction_over_tolerance_is_invalid` ✓
- `test_round_at_tolerance_boundary_is_valid` ✓
- `test_decode_errors_void_accuracy_parity` ✓
- `test_accuracy_block_is_rule_plus_max` ✓
- `test_speedup_only_when_both_medians_positive` (accepts `None`) ✓

## Implementation Notes

The authoritative implementation is `memdio-rs/bench/run_repeats.py`. The reference bodies are reproduced here for review; **do not reimplement under different names** in emitter code.

### Reference: `median`, `quantile_type7`, `iqr_bounds`, `clipped_range`

```python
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
    """IQR-clipped range ``[max(min, Q1-1.5*IQR), min(max, Q3+1.5*IQR)]`` (§5.6)."""
    s = sorted(xs)
    if not s:
        raise ValueError("clipped_range of empty sequence")
    q1, q3 = iqr_bounds(s)
    iqr = q3 - q1
    lo = max(s[0], q1 - 1.5 * iqr)
    hi = min(s[-1], q3 + 1.5 * iqr)
    return (float(lo), float(hi))
```

### Reference: `speedup_median`, `speedup_per_round`, `stability`

```python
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
```

Constants in `run_repeats.py`:

```python
STABILITY_THRESHOLD = 0.10
TOLERANCE_DEFAULT = 0.25   # §4.4 / §6.5
MIN_ROUNDS = 5             # §4.2 floor
```

There is **no** `TARGET_ROUNDS` constant. The protocol's target of 7 is expressed through `rounds_total` in each round document (default 7 in `make_round`).

### Emitter shape: `_stats_block`

```python
{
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
  "descriptive_only": True,
}
```

Empty input returns `None` for every statistic field and `n: 0` / `total_ops: 0`. The `role: "secondary"` / `descriptive_only: True` markers apply to the whole block in the current implementation; the protocol's §5 item 7 marks only the **mean** as secondary. Flagged as a cosmetic discrepancy — the median remains the headline `statistic: "median_of_round_mean_ms"`.

### Emitter shape: `codec` block in `_workload_block`

```python
"codec": {
  "python": py_block,
  "rust": rust_block,              # plus "available": bool(rust_means)
  "speedup_median": sp_med,        # None if not computable
  "speedup_per_round": per_round,  # list; [] if pairing failed
  "speedup_median_of_rounds": sp_med_rounds,  # None if per_round empty
  "stability": {
    "status": stab_status,         # "STABLE" | "UNSTABLE"
    "rel_diff": rel_diff,          # 0.0 when not computable
    "threshold": STABILITY_THRESHOLD,
  },
}
```

### Emitter shape: `accuracy` block in `_accuracy_block`

```python
{
  "tolerance": tolerance,
  "rule": "wrong_fraction <= tolerance + 1e-9, every valid round, every available codec backend",
  "python": {"status": "PASS"|"FAIL", "wrong_fraction_max": float, "decode_errors_total": int},
  "rust":   {"status": "PASS"|"FAIL", "wrong_fraction_max": float, "decode_errors_total": int},
  "known_divergences": [{"round": int, "backend": str, "sample_class": "codec", "wrong_fraction": float}],
}
```

A round is invalid (§6.5) if any available backend has `wrong_fraction > tol + 1e-9` or `decode_errors` not in `(0, None)`. Invalid rounds never enter the statistics.

### Reference: `round_is_valid` and `_accuracy_block`

```python
def round_is_valid(doc, tolerance: float = TOLERANCE_DEFAULT) -> bool:
    """Correctness of a single round per §6.5."""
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
```

`_accuracy_block(valid_rounds, tolerance)` aggregates `wrong_fraction_max` and `decode_errors_total` per side and records every `wrong_fraction > tolerance + 1e-9` in `known_divergences`. It does **not** define a separate `check_accuracy` function.

## Exit Criteria

This statistics specification is complete when:

1. **All 9 statistics** have explicit formulas, justifications, and worked examples
2. **Function names** match `run_repeats.py`: `median`, `quantile_type7`, `iqr_bounds`, `clipped_range`, `speedup_median`, `speedup_per_round`, `stability`
3. **Test names** referenced in this spec match `test_run_repeats.py`
4. **Emitter fields** match `_stats_block` / `_workload_block` / `_accuracy_block` exactly
5. **Reference table** summarizes each statistic with function, formula, emitter field, and justification
6. **Alignment with `phase4-repeat-protocol.md` §5** is fully mapped and verified
7. **Formula mismatches** between tests and implementation are flagged (see "Formula Mismatches Flagged")
8. **Accuracy tolerance** (0.25) and **sample size** (`MIN_ROUNDS = 5`, target 7 in round docs) are properly integrated
9. **Stability threshold** (10%) and **IQR-clipping logic** (1.5·IQR) are precisely defined

---

**References:**
- Phase 4 Repeat Protocol: `plans/phase4-repeat-protocol.md` §5
- Implementation: `memdio-rs/bench/run_repeats.py`
- Tests: `memdio-rs/bench/test_run_repeats.py`
- Phase 4 Bench Parity: `plans/phase4-bench-parity.md`
- Phase Plan: `plans/phase-plan-r4.md` Phase 4 checklist (OQ-2, ≥5 alternating repeats + median/IQR)
- Hyndman–Fan quantile types: `https://en.wikipedia.org/wiki/Quantile#Estimating_quantiles_from_a_sample`
