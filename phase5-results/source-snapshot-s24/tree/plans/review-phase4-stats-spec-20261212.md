CHANGES_REQUESTED

# Review — plans/phase4-stats-spec.md (task R-4 stats spec, 2026-12-12)

**Reviewed file (read-only, not modified):** `plans/phase4-stats-spec.md` (43,777 B, SHA-256 `fdf860d8…c380673`). Verified against `memdio-rs/bench/run_repeats.py` (54,743 B, SHA-256 `ce498b5e…215f35`), `memdio-rs/bench/test_run_repeats.py`, `memdio-rs/bench/run_bench.py`, and NumPy type-7 (`np.quantile(..., method="linear")`, the default). No builds, no benchmarks, no remote access, no Agent37 activity. One file written: this review.

The spec's **formulas are correct and match the implementation** (verified function-by-function below), but two worked examples carry **arithmetic errors**, and the **accuracy rule is logically redundant** as specified. These are documentation defects, not code defects — `run_repeats.py` itself implements the protocol correctly.

---

## Blocking

### B1 — Speedup worked examples have wrong arithmetic (§5 L343–377, §6 L404–443)

The formulas `speedup_median = median(py)/median(rust)` and `speedup_per_round[r] = py[r]/rust[r]` are correct, but the derived values in the worked examples do not follow from the stated inputs. Verified by direct computation:

| Quantity | Spec value | True value | Source |
|---|---|---|---|
| `speedup_median` (50.789 / 35.345) | **1.436638** (L371, L437; "1.4366…" L363) | **1.436950** | L360–363 |
| `speedup_per_round[0]` (50.234 / 35.120) | 1.4297 (L372, L408, L438) | 1.430353 | L408 |
| `speedup_per_round[1]` (52.567 / 36.890) | 1.4247 | 1.424966 | L409 |
| `speedup_per_round[4]` (49.876 / 34.567) | 1.4431 | 1.442879 | L412 |
| `speedup_per_round[5]` (53.098 / 37.234) | 1.4257 | 1.426062 | L413 |
| `median(speedup_per_round)` | **1.4297** (L373, L421, L439) | **1.430353** | L418–421 |
| `rel_diff` (vs `speedup_median`) | 0.0048 (L427, L440) | ≈ 0.00459 | L426–427 |

The full true per-round vector is `[1.430353, 1.424966, 1.429719, 1.432900, 1.442879, 1.426062, 1.436950]`; the spec lists `[1.4297, 1.4247, 1.4295, 1.4325, 1.4431, 1.4257, 1.4370]` (L372, L416, L438). None of the seven entries matches its true ratio to 4 decimal places except round 6 (`1.4370` ≈ 1.43695). The headline `speedup_median` 1.436638 is off by 3.1e-4 from the true 1.436950, and the median-of-rounds 1.4297 is off by 6.5e-4 from the true 1.430353.

The qualitative conclusion (STABLE, rel_diff < 10%) survives, but the worked example is the spec's machine-checkable reference — a reader reproducing it with the given inputs will not obtain the printed numbers. **Fix:** recompute all derived speedup values in §5 and §6 from the stated py/rust means (or replace the example inputs so the printed values are exact).

### B2 — Accuracy rule is logically redundant; the tolerance is vacuous (§8 L544–566, L876, L891–892)

§8 defines the round-parity rule as (L552–554):

```
wrong_fraction <= tolerance + 1e-9   AND   decode_errors == 0
```

and its own inputs as (L547–549):

```
decode_errors  = number of samples where decode returns None or wrong value
wrong_fraction = decode_errors / N
```

`run_bench.py` confirms the derivation is exact — `wrong_fraction = 1.0 - accuracy = errors / samples = decode_errors / N` (run_bench.py L327–333 python, L420–429 rust; `correct + errors == len(texts)`). Therefore `decode_errors == 0 ⟺ wrong_fraction == 0`, and the condition `wrong_fraction <= 0.25 + 1e-9` is **always true whenever `decode_errors == 0`**. The 0.25 tolerance has no effect: any single decode error (`decode_errors = 1`, `wrong_fraction = 1/N ≪ 0.25`) voids the round. The test `test_decode_errors_void_accuracy_parity` (test_run_repeats.py L276–278) and `test_round_at_tolerance_boundary_is_valid` (L272–274) confirm the two conditions are applied independently in the test helper, but the real gate snapshot can never produce `wrong_fraction > 0` with `decode_errors == 0`.

The worked FAIL example misattributes the failure: L599–605 concludes "`0.3 > 0.25`, FAIL", but the round already fails on `decode_errors = 6 != 0` regardless of `wrong_fraction`. A reader is led to believe the tolerance does the filtering when it is the `decode_errors == 0` clause that does all of it.

**Fix (one of):** (a) if the design is strict byte-identity (the spec's own L563 "byte-identity … no approximations" and `test_decode_errors_void_accuracy_parity` suggest this), state that the rule is `decode_errors == 0` and that the 0.25 tolerance is a retained Phase-1 constant that is currently non-binding, or drop the tolerance from §8; or (b) if the 0.25 tolerance is meant to allow a bounded wrong fraction, remove the `AND decode_errors == 0` clause and derive parity from `wrong_fraction <= tolerance + 1e-9` alone. Either way, the two conditions cannot both be load-bearing as written, and the FAIL example's reasoning must be corrected.

---

## Non-blocking

### NB1 — Spec's reproduced `_stats_block` omits the `mean_ms_role` field (§10.5 L1091–1106)

The reference `_stats_block` block in the spec lists `role: "secondary"` and `descriptive_only: True` but omits `mean_ms_role: "secondary"`, which the implementation actually emits in both the empty and non-empty branches (`run_repeats.py` L248, L265). The spec's own note (L1108) says the "role secondary applies to the whole block" and flags it as a cosmetic discrepancy, but it does not mention that the implementation *also* marks only the mean as secondary via `mean_ms_role`. The reproduced block is therefore incomplete relative to the emitter it claims to document. **Fix:** add `"mean_ms_role": "secondary"` to L1091–1106 and update L1108's note.

### NB2 — `quantile_type7` definition omits the last-index guard present in the implementation (§2 L108–109 vs L130)

The main formula (§2 L108–109) states `high_index = low_index + 1`, but the implementation clamps with `hi = min(lo + 1, n - 1)` (`run_repeats.py` L215), which the spec does document in its "algorithmic notes" (L130). For the quartiles actually used (`q ∈ {0.25, 0.75}`) the guard never fires, so this is cosmetic — but the definitional block should match the reference exactly to avoid a reader reimplementing an out-of-bounds read at `q = 1.0`.

---

## Verified correct (checked against run_repeats.py and NumPy)

1. **V1 — `median(xs)` matches** (spec L39–43, L996–1005 ↔ run_repeats.py L185–195): odd → middle, even → mean of middle two, non-mutating, raises on empty. Median worked example (L56–82) is arithmetically correct (13.345).
2. **V2 — `quantile_type7` matches NumPy type-7** (spec L104–113, L1008–1024 ↔ run_repeats.py L197–215). NumPy confirms: `[11.789…15.234]` n=7 → Q1 12.228, Q3 14.2285; n=8 (with 100.500 outlier) → Q1 12.342, Q3 14.73375, IQR 2.39175. The spec's §2 and §4 examples are exact.
3. **V3 — `clipped_range` formula matches** (spec L230–233 ↔ run_repeats.py L222–232): `lo = max(min, Q1−1.5·IQR)`, `hi = min(max, Q3+1.5·IQR)`. §4 example correct (clipped `[11.789, 18.321375]`).
4. **V4 — `speedup_median` / `speedup_per_round` / `stability` formulas match** (spec L330/L390/L457 ↔ run_repeats.py L274–303): `None`/raise conditions, `rel_diff = |median(rounds)−med|/med`, `STABLE iff rel_diff <= 0.10`. The **UNSTABLE worked example (§7 L481–499) is arithmetically correct** (speedup 4.0, median-of-rounds 2.0, rel_diff 0.5).
5. **V5 — STABILITY_THRESHOLD = 0.10** matches (spec L458/L875 ↔ run_repeats.py L65, L303). The "UNSTABLE on missing inputs, never INSUFFICIENT_DATA" behavior (L453–461) matches L300–302.
6. **V6 — MIN_ROUNDS = 5, target 7** match: `MIN_ROUNDS = 5` (run_repeats.py L62), `DEFAULT_ROUNDS = 7` (L63), `rounds_total` default 7 in `make_round` (test_run_repeats.py L84). Spec's "no `TARGET_ROUNDS` constant" (L897) is correct.
7. **V7 — The "Formula Mismatches Flagged" section (L917–966) is correct**: type-7 on `[1..7]` yields Q1 2.5 / Q3 5.5 (NumPy confirms), not the tests' 2.0/6.0 (Tukey hinges); `clipped_range([1,2,3,4,100])` → `(1.0, 7.0)`, not `(−1.0, 100.0)`. The spec correctly identifies these as test-side mismatches and refuses to change the formulas.
8. **V8 — Emitter field names** (`median_ms`, `iqr`, `iqr_clipped_ms`, `speedup_median`, `speedup_median_of_rounds`, `stability.{status,rel_diff,threshold}`, `accuracy.{tolerance,rule,…}`) all match `_stats_block` / `_workload_block` / `_accuracy_block` (run_repeats.py L238–266, L419–452, L617–660), except NB1's `mean_ms_role`.

## Verdict

**CHANGES_REQUESTED.** The statistics formulas, the stability threshold (10%), the sample-size floor (5), and the type-7 quantile arithmetic are all correct and match `run_repeats.py` and NumPy. Two defects must be fixed before the spec can serve as a machine-checkable reference: (B1) the §5/§6 speedup worked examples contain wrong derived numbers (headline `speedup_median` 1.436638 instead of 1.436950; median-of-rounds 1.4297 instead of 1.430353), and (B2) the accuracy rule's two conditions are mutually redundant given `wrong_fraction = decode_errors/N`, so the 0.25 tolerance is vacuous and the FAIL example misattributes the failure. NB1/NB2 are minor reference-accuracy gaps.

## Non-actions

The reviewed file was not modified (SHA-256 recorded above). No build, install, benchmark, remote-host access, or credential use; git read-only. Exactly one file written: `plans/review-phase4-stats-spec-20261212.md`.
