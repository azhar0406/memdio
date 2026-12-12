CHANGES_REQUESTED

# Review — plans/phase4-stats-spec.md (Phase 4 statistics spec r2, 2026-12-12)

Reviewed against `memdio-rs/bench/run_repeats.py`, the independent
`memdio-rs/bench/stats_reference.py`, the prior review
`plans/review-phase4-stats-spec-20261212.md`, and the repository contents. No
benchmarks, builds, or local benchmarks were run. Only this review file was
written.

## Blocking findings

### 1. B1 remains open: the stability example still publishes stale speedup numbers

**Locations:** `plans/phase4-stats-spec.md:506-511` and `:537-547`.

The primary speedup example was corrected at `:397-475`, but the later
“STABLE case (previous example)” and its JSON still publish `1.4366`, `1.4297`,
and `0.0048`. For the stated inputs, the implementation and independent
reference produce `speedup_median = 1.436950`, median per-round speedup
`1.430353`, and `rel_diff = 0.004591...` (the displayed `0.004591` is a
rounded presentation). The stale values make the released specification
internally inconsistent and can lead a consumer to record incorrect numbers.
Replace both stale blocks with the corrected values. This is the only remaining
released-number correctness blocker.

Evidence: `run_repeats.py:288-296` (`speedup_median`), `:299-308`
(`speedup_per_round`), and `:311-317` (`stability`); independently
`stats_reference.py:108-120`, `:126-141`, and `:147-158`.

## B1/B2 status

- **B1: not closed.** The original headline and per-round examples now match
  the implementation at `phase4-stats-spec.md:397-475`, but the stale values
  listed in finding 1 remain in the stability example and emitted JSON.
- **B2: closed as a specification/documentation issue.** The spec now states
  the strict parity gate `decode_errors == 0` at `:573-600`, explicitly makes
  `wrong_fraction` traceability, and identifies the historical `tolerance =
  0.25` and `+ 1e-9` as compatibility-only at `:602-605`. The failure example
  at `:625-639` correctly attributes failure to six decode errors. This is
  consistent with `run_repeats.py:324-361` (`round_is_valid`) and
  `:434-473` (`_accuracy_block`), while the default remains
  `TOLERANCE_DEFAULT = 0.25` at `run_repeats.py:74-77`.

## Formula and threshold verification

Every normative formula checked against both implementations is aligned:

- **Median:** spec `:36-43`, `:994-1003`; `run_repeats.py:199-208`;
  `stats_reference.py:37-50`. Odd samples select the middle; even samples
  average the two middle sorted values; empty input raises.
- **Type-7 quantile:** spec `:104-113`, `:126-130`, `:1006-1022`;
  `run_repeats.py:211-228`; `stats_reference.py:56-75`. The formula is
  `h=(n-1)q`, linear interpolation, with `q` in `[0,1]`, empty/singleton
  handling, and `hi=min(lo+1,n-1)`.
- **IQR bounds:** spec `:188-195`, `:1025-1027`; `run_repeats.py:231-233`;
  `stats_reference.py:81-83`. They are type-7 quantiles at `0.25` and `0.75`.
- **IQR-clipped range:** spec `:227-240`, `:1030-1039`;
  `run_repeats.py:236-249`; `stats_reference.py:89-102`. The multiplier is
  exactly `1.5`; `lo=max(observed_min,Q1-1.5*IQR)` and
  `hi=min(observed_max,Q3+1.5*IQR)`; observations are not removed.
- **Median speedup:** spec `:365-373`, `:1044-1053`;
  `run_repeats.py:288-296`; `stats_reference.py:108-120`. It is
  `median(py_ms)/median(rust_ms)`, undefined (`None`) for missing inputs or
  either non-positive median.
- **Per-round speedup:** spec `:420-431`, `:1056-1065`;
  `run_repeats.py:299-308`; `stats_reference.py:126-141`. It is paired
  `py[r]/rust[r]`, with equal-length input required and positive Rust values.
- **Stability:** spec `:486-496`, `:1068-1074`;
  `run_repeats.py:311-317`; `stats_reference.py:147-158`. The relative
  difference is `abs(median(per_round)-speedup_median)/speedup_median`; status
  is `STABLE` exactly when `rel_diff <= 0.10`, otherwise `UNSTABLE`, including
  missing-input cases.
- **Defaults and sample thresholds:** `run_repeats.py:74-77` defines
  `MIN_ROUNDS=5`, `DEFAULT_ROUNDS=7`, `TOLERANCE_DEFAULT=0.25`, and
  `STABILITY_THRESHOLD=0.10`. The corresponding specification discussion is
  at `phase4-stats-spec.md:683-705`, `:895`, and `:1077-1085`. The reference
  independently defines `STABILITY_THRESHOLD=0.10` at
  `stats_reference.py:31`.

## Citation and stale-claim checks

All named implementation files and functions cited by the spec resolve:
`run_repeats.py` contains `median`, `quantile_type7`, `iqr_bounds`,
`clipped_range`, `_stats_block`, `speedup_median`, `speedup_per_round`,
`stability`, `round_is_valid`, `_accuracy_block`, `_workload_block`,
`aggregate`, and `render_summary_md`; `stats_reference.py` contains the
independent statistic functions. The referenced plan files
`plans/phase4-repeat-protocol.md`, `plans/phase4-bench-parity.md`, and
`plans/phase-plan-r4.md` exist, and the cited protocol section is present.
The test file named in the spec also exists.

The spec does not cite `phase4-results/mac/results/` and contains no claim that
those benchmark results are its own measured output. The current repository
now has the Mac result artifacts under that directory, but that does not alter
the spec review. The only `1.3x` wording relevant to the requested check is in
`status.md:542`, where `semantic_1.3x` is explicitly
`WITHDRAWN_SCOPE_B (D-007)`. The statistics spec itself contains no `1.3x`
claim, so the withdrawal is unambiguous and cannot be read as an approved
performance result.

## Verdict

The formulas, digit-level thresholds, tolerance default, citations, and B2
explanation are aligned with both implementation modules. **CHANGES_REQUESTED**
solely because B1 is not fully closed: remove the three stale stability-example
values at the locations above, then the released-number reference can be
approved.
