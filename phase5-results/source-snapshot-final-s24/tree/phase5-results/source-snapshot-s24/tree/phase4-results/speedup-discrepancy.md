# P4-SPEEDUP-DISCREPANCY — Investigation Result

**Status: NOT A BUG. Both numbers are protocol-correct and both are already recorded in the artifact.**

Mac long cell, codec speedup. Two verifiers reported different numbers:

| Source | Value |
|---|---|
| `postfix-parity-mac.json` → `codec.speedup_median` | `0.978290199633563` |
| Re-computed median of per-round speedups (`verification.md`) | `0.9723262190615031` |

They are **two different statistics**, not two estimates of the same one:

- `0.978290199633563` = `speedup_median` = **median(py_mean_ms) / median(rust_mean_ms)** — the §5 "ratio of medians" headline.
- `0.9723262190615031` = **median(per-round speedups)** — the §6 "median of ratios" cross-check, recorded verbatim in the same artifact as `codec.speedup_median_of_rounds`.

The recomputed value equals the already-recorded `speedup_median_of_rounds` to the last bit. The "gap" is a comparison of one statistic against a different one.

---

## 1. Reproducer (inline, run with `.venv/bin/python`)

Read the five long timing JSONs, compute per-round `python.mean_ms / rust.mean_ms`, then median/IQR; separately read the aggregator's fields.

```python
import json, glob
from pathlib import Path

BASE = Path("phase4-results/mac/results/long")

def median(xs):
    s = sorted(xs); n = len(s); m = n // 2
    return s[m] if n % 2 else (s[m-1] + s[m]) / 2.0

def type7(xs, q):
    s = sorted(xs); n = len(s)
    if n == 1: return s[0]
    h = (n - 1) * q; lo = int(h); hi = min(lo + 1, n - 1)
    return s[lo] + (h - lo) * (s[hi] - s[lo])

files = sorted(BASE.glob("postfix-timing-mac-long-r*.json"))
py, rust, per_round = [], [], []
for f in files:
    gs = json.loads(f.read_text())["gate_snapshot"]["codec"]
    pm, rm = gs["python"]["mean_ms"], gs["rust"]["mean_ms"]
    py.append(pm); rust.append(rm); per_round.append(pm / rm)

print("files:", len(files))
print("per_round:", per_round)
print("median(py) =", median(py))
print("median(rust) =", median(rust))
print("ratio of medians  =", median(py) / median(rust))     # §5  speedup_median
print("median of ratios  =", median(per_round))             # §6  speedup_median_of_rounds
print("IQR(min of ratios)= [", type7(per_round, 0.25), ",", type7(per_round, 0.75), "]")

agg = json.loads((BASE / "postfix-parity-mac.json").read_text())["workloads"]["long"]["codec"]
print("\nAGG speedup_median           =", agg["speedup_median"])
print("AGG speedup_per_round        =", agg["speedup_per_round"])
print("AGG speedup_median_of_rounds =", agg["speedup_median_of_rounds"])
print("AGG stability                =", agg["stability"])
```

### Observed output (verbatim)

```
files: 5
per_round: [0.957960039532846, 0.9723262190615031, 0.978290199633563, 0.9810183858297228, 0.9718235072222295]
median(py) = 3.1332554175241967
median(rust) = 3.2027872902108356
ratio of medians  = 0.978290199633563
median of ratios  = 0.9723262190615031
IQR(min of ratios)= [ 0.9718235072222295 , 0.978290199633563 ]

AGG speedup_median           = 0.978290199633563
AGG speedup_per_round        = [0.957960039532846, 0.9723262190615031, 0.978290199633563, 0.9810183858297228, 0.9718235072222295]
AGG speedup_median_of_rounds = 0.9723262190615031
AGG stability                = {'status': 'STABLE', 'rel_diff': 0.006096330694403211, 'threshold': 0.1}
```

Every aggregator field is reproduced exactly from the raw timing JSONs. There is no dropped round, no clipping, no alternate sample set — `rounds_valid = 5`, all five r01..r05 used for both statistics.

---

## 2. Cause: different statistic, same inputs

No divergence in inputs or sample selection. The two numbers are produced on purpose by two separate functions in `memdio-rs/bench/run_repeats.py`:

- `run_repeats.py:288` `def speedup_median(py_ms, rust_ms)` → `median(py_ms) / median(rust_ms)` (§5).
- `run_repeats.py:299` `def speedup_per_round(py_ms, rust_ms)` → element-wise `py[r]/rust[r]` (§6).
- `run_repeats.py:565` `sp_med = speedup_median(py_means, rust_means) …`
- `run_repeats.py:569` `per_round = speedup_per_round([p for p,_ in paired], [r for _,r in paired])`
- `run_repeats.py:572` `sp_med_rounds = median(per_round) …`
- `run_repeats.py:581-583` emit all three: `"speedup_median": sp_med`, `"speedup_per_round": per_round`, `"speedup_median_of_rounds": sp_med_rounds`.
- `run_repeats.py:619-623` mirror them under `speedup: {median, per_round, median_of_rounds}`.
- Sample selection is shared and identical for both: `_select_round_samples` (`run_repeats.py:524`) → one sample per valid round; `_workload_block` (`run_repeats.py:541`) builds `py_means`, `rust_means`, `paired` once and feeds both statistics.

The stability block is exactly the spec's cross-check between the two: `rel_diff = |median(per_round) − sp_med| / sp_med` (`run_repeats.py:576`), giving `0.006096330694403211` = 0.61% ≤ 0.10 → `STABLE`.

The spec's own worked example (§6, `plans/phase4-stats-spec.md:461-467`) demonstrates this same non-identity as *expected*:

```
speedup_median = 1.436950
median(speedup_per_round) = 1.430353
rel_diff = |1.430353 - 1.436950| / 1.436950 = 0.4591%  → STABLE
```

So a difference between the two is the intended behaviour, not a defect.

### Note on "10 timing JSONs"

The Mac long cell has **five** valid rounds (`rounds_valid = 5`; `round_files` lists r01..r05). The other five timing JSONs belong to the separate **short** cell. The recomputed `0.9723262190615031` is exactly `median` of the **five long** per-round ratios; median over all 10 combined is `0.9730441159901159`, which matches nothing. So "10 timing JSONs" was a misstatement — the long recomputation used 5, as the protocol requires.

---

## 3. Which value is protocol-correct?

**Both are protocol-correct.** They are distinct required outputs:

- `plans/phase4-stats-spec.md:370` defines `speedup_median = median(py_mean_ms) / median(rust_mean_ms)` and `:871`/emitter record `:409-412` maps it to `codec.speedup_median` → **0.978290199633563 is the §5 headline speedup; correct.**
- `plans/phase4-stats-spec.md:427` defines `speedup_per_round[r] = py_mean_ms[r] / rust_mean_ms[r]`; `:433` requires `median(speedup_per_round)` vs `speedup_median` to *agree within tolerance*, explicitly **not** to be equal; `:469-475` emitter record carries `speedup_median_of_rounds` → **0.9723262190615031 is the §6 cross-check; correct and recorded.**

**No published number is wrong.** `phase4-results/verification.md:14/89` labels the long recomputation "FAIL" only because it compares the §6 median-of-rounds against the §5 `codec.speedup_median` field. The same verification file already notes the match to `speedup_median_of_rounds` (`verification.md:14`, `:89`). The correct reading: the §5 field is `0.97829`, the §6 field is `0.97233`, they agree to 0.61% (≤10%) so `STABLE` — a pass, not a fail.

---

## 4. Recommendation

**No change to `run_repeats.py` and no change to any published number is warranted.** This task also forbids editing the runner. The investigation resolves the "gap" as a reporting/labelling error, not a data error.

Actions recommended (docs/tests only, outside this task's scope):

1. **Fix the verification wording.** In `phase4-results/verification.md`, relabel the "Long statistic recomputation" row from FAIL to PASS, stating explicitly: `codec.speedup_median` (ratio of medians, §5) = 0.978290199633563 and `codec.speedup_median_of_rounds` (median of per-round, §6) = 0.9723262190615031, cross-check `rel_diff` 0.61% ≤ 10% → STABLE. When reporting "the speedup", always name which field is meant.

2. **Add a guard test** so a real regression cannot hide behind this legit difference. The data is chosen to *force* the two statistics apart (py means `[2,8,4]`, rust means `[1,4,1]` — the spec's own skewed example at `phase4-stats-spec.md:527-530`: ratio-of-medians = 4.0, median-of-ratios = 2.0):

```python
import pytest, statistics
from memdio_rs.bench import run_repeats as rr  # adjust import path

def test_speedup_two_statistics_are_distinct_and_cross_checked():
    rounds = make_rounds(py=[2, 8, 4], rust=[1, 4, 1])  # build timing docs
    agg = rr._workload_block(rounds, "long", rr.TOLERANCE_DEFAULT)
    codec = agg["codec"]

    # §5: ratio of medians  = median([2,4,8]) / median([1,1,4]) = 4 / 1 = 4.0
    assert codec["speedup_median"] == pytest.approx(4.0)
    # §6: per-round ratios [2,2,4]; median = 2.0
    assert codec["speedup_per_round"] == [pytest.approx(2.0)] * 2 + [pytest.approx(4.0)]
    assert codec["speedup_median_of_rounds"] == pytest.approx(2.0)
    # the two intentionally differ (4.0 vs 2.0); stability rel_diff = |2-4|/4 = 0.5
    assert codec["stability"]["rel_diff"] == pytest.approx(0.5)
    assert codec["stability"]["status"] == "UNSTABLE"  # 0.5 > 0.10
```

This fails if `speedup_median` ever starts being computed from the per-round list (or vice-versa), if `speedup_median_of_rounds`/`rel_diff` stop being the §6 median-of-ratios, or if the skew-based stability decision regresses — i.e. it catches a genuine aggregation bug while explicitly asserting the legitimate §5-vs-§6 difference.

3. **(Optional hardening)** In `render_summary_md`/the summary header, print both labels together, e.g. `speedup_median=0.9783 (ratio of medians), median_of_rounds=0.9723 (cross-check, rel_diff 0.61%)`, so downstream readers never compare the two as if they were the same quantity.

---

## Bottom line

- Cause: **not a bug** — `speedup_median` (ratio of medians, §5) and `speedup_median_of_rounds` (median of per-round ratios, §6) are intentionally different statistics; both are correct and both are in `postfix-parity-mac.json`.
- Recorded `0.978290199633563` = §5 correct value.
- Recomputed `0.9723262190615031` = §6 correct value (already stored as `speedup_median_of_rounds`).
- No published number is wrong; `verification.md`'s "FAIL" is a miscomparison of the two fields.
- Recommended fix: correct the verification wording and add the guard test above. No runner or data change.
