# Re-review R3: P4-RV-COMPOSE (compose parity)

**Verdict: CHANGES_REQUESTED**
Re-review of the rebuilt `memdio-rs/bench/compose_parity.py` (374 lines; the version approved in R2, 644 lines, was replaced). Items 2, 4, 5, 6, 7 pass; items 1 and 3 FAIL. The task brief said to expect 24 tests passed — that matches the current suite, but two required contract items regressed relative to R2.

## Per-item verdicts

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 1 | `--cell host:workload:path` takes four explicit inputs | **FAIL** | The current file has **no `--cell` argument at all** (grep for `--cell`, `_parse_cell_spec`, `_run_cell_mode`, `compose_cells` returns nothing). The CLI surface is only `--mac`/`--a37`/`--out-dir`/`--allow-missing` (compose_parity.py:207-218). The per-cell mode required by the first review (finding 1) and confirmed present in R2 (lines 588-595 there) was removed in the rebuild. It cannot take the four short/long × mac/a37 explicit inputs, nor write per-workload `results/<workload>/` trees. |
| 2 | Legacy `--mac`/`--a37` kept and mutually exclusive | **PASS (with deviation)** | `--mac`/`--a37` are present (compose_parity.py:207-209) and exclusive **by absence of the cell mode**: with `--cell` gone there is nothing to be mutually exclusive with. Combined with item 1, this item is only partially satisfied — the legacy mode exists, the exclusivity contract is vacuous. Re-judge after item 1 is restored. |
| 3 | `median`/`iqr_bounds`/`stability`/`speedup_median` imported and actually called | **FAIL** | The only `run_repeats` symbols used are `SCHEMA_PARITY`, `MIN_ROUNDS`, `ProtocolError`, `cross_host_ratio`, `_fmt`, `_fmt_pair` (compose_parity.py:97, 112, 126, 133-134, 163-164, 276, 325-326, 335). `median`, `iqr_bounds`, `stability`, `speedup_median` are **not imported and not called** anywhere (grep over the whole file finds no call sites). The module deliberately copies the input cells' precomputed values ("no recomputed statistics", :23-25), which is defensible for a composer, but the contract under review explicitly requires the statistic helpers to be imported and actually used. |
| 4 | Deterministic byte-identical output over two runs | **PASS** | Two real compositions of the Mac short cell with an absent A37 file under `--allow-missing` produced byte-identical artifacts: `postfix-parity-summary.md` sha256 `ac31104d…` and `postfix-parity-crosshost.json` sha256 `5c7746f7…` in both runs; `diff` clean. Timestamp is derived from inputs, never the wall clock (:261-263). Test `test_both_hosts_deterministic_two_runs_identical` (`test_compose_parity.py:263`). |
| 5 | `cross_host_ratio` refused with protocol reason, never a claim | **PASS** | `cross_host_median_ratio` invokes `rr.cross_host_ratio(None, None)` and uses its `ProtocolError` message as the canonical refusal (compose_parity.py:131-136); outputs carry "not a claim (protocol §6.4)" (:144-149, 313, 328-329) and the JSON marks `"imported_from": "run_repeats.cross_host_ratio"` (:347). Live run shows the refusal text in both artifacts; `test_rejection_wording_in_outputs` (:437). |
| 6 | MISSING cells marked, no blank table cells | **PASS** | `md_cell_row` renders a full `MISSING` row (:154-158); JSON cells carry `"missing": true` with a reason (:167-183). Live output has 5 MISSING markers and no blank cells (checked `|   |` patterns). Tests `test_allow_missing_marker_in_both_outputs` (:377), `test_md_table_has_required_columns` (:299). |
| 7 | Documented exit codes (2 missing input, 3 helpers absent) | **PASS** | `EXIT_MISSING = 2` (:48) — verified live: no flags → rc 2, absent `--mac` → rc 2; `EXIT_HELPERS = 3` (:49) — verified live by copying compose_parity.py to an isolated dir without `run_repeats.py`: rc 3. Documented in the docstring (:28-30) and tested (`test_exit_3_when_helpers_absent` :403, exit-2 tests :273-286). |

## Tooling runs
- `.venv/bin/python -m pytest memdio-rs/bench/test_compose_parity.py -q` → **24 passed** (as the brief expected).
- `.venv/bin/python -m ruff check memdio-rs/bench/compose_parity.py memdio-rs/bench/test_compose_parity.py` → **All checks passed**.
- Real composition (mac short + allow-missing a37) into `$TMPDIR` twice → both runs exit 0, artifacts byte-identical (hashes above), MISSING markers rendered, §6.4 refusal text present.

## Required changes
1. **Restore the `--cell HOST:WORKLOAD:PATH` per-cell mode** (repeatable, four explicit inputs, composes into `<out-dir>/results/<workload>/`, mutually exclusive with `--mac/--a37`), matching the R2-approved implementation, with its tests (`test_cell_mode_composes_both_workloads`, `test_cell_mode_missing_one_of_four_exits_2`, `test_cell_mode_allow_missing_marks_only_absent_cell`, `test_cell_mode_deterministic_with_fixed_utc`).
2. **Restore import and actual use of `median`, `iqr_bounds`, `stability`, `speedup_median` from `run_repeats`** (e.g. assert/derive copied values or reuse them where the composer does any arithmetic), or obtain an explicit contract change; as-is, item 3's requirement is unmet.

Everything else in the rebuilt file is sound; no new blocking issues beyond these two regressions.
