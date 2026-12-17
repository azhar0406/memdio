# Re-review R2: P4-RV-COMPOSE (compose parity)

Verdict: APPROVED

Re-verified against current `memdio-rs/bench/compose_parity.py` and `memdio-rs/bench/test_compose_parity.py` on 2026-12-12.

## Finding 1 — CLI accepts the four explicit per-cell files — RESOLVED
- `--cell HOST:WORKLOAD:PATH` is a repeatable `action="append"` argument (compose_parity.py:588-595); `_parse_cell_spec` validates HOST/WORKLOAD against HOSTS and rejects duplicates.
- `_run_cell_mode` composes each workload into `<out-dir>/results/<workload>/` via `compose_cells`.
- Legacy `--mac`/`--a37` mode is retained but mutually exclusive with `--cell` (exit 1 if combined).
- Tests: `test_cell_mode_composes_both_workloads`, `test_cell_mode_missing_one_of_four_exits_2`, `test_cell_mode_allow_missing_marks_only_absent_cell`, `test_cell_mode_deterministic_with_fixed_utc`.

## Finding 2 — run_repeats statistics helpers are reused — RESOLVED
- `from run_repeats import cross_host_ratio, iqr_bounds, median, speedup_median, stability` (line 66) and all are called: `median`/`stability`/`iqr_bounds` on per-round inputs (lines 119-137), `speedup_median` for ratio-of-medians (lines 125-130), `cross_host_ratio` for the §6.4 refusal path (lines 214-225).
- Copied source values (`median_speedup` from input) are unchanged; no unused imports remain.
- Test: `test_helper_reuse_matches_run_repeats`.

## Finding 3 — Determinism and byte-identical output — RESOLVED
- `--generated-utc` (default None → `_utc_now_or_default()`), two-run check in `test_determinism_two_invocations` and `test_cell_mode_deterministic_with_fixed_utc`; `test_byte_identical_values_in_json` / `test_byte_identical_per_round_list` assert byte-identical artifacts.

## Finding 4 — Missing-cell handling and exit codes — RESOLVED
- Exit 2 when a required host file is absent without `--allow-missing` (compose_parity.py:445-460, 518-530); MISSING markers written under `--allow-missing`.
- Exit 3 on helper import failure (`sys.exit(3)` at line 81), tested by `test_exit_3_when_run_repeats_missing`.
- Refuses cross-host ratios with the required caution wording (lines 394, 214-225).

## Verification
- `.venv/bin/python -m pytest memdio-rs/bench/test_compose_parity.py -q` → 19 passed.
- `.venv/bin/python -m ruff check memdio-rs/bench/compose_parity.py memdio-rs/bench/test_compose_parity.py` → All checks passed.

All blocking findings from the previous review are addressed; no new issues found.
