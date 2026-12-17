# Re-review R4: P4-RV-COMPOSE (commit cdf908d)

**Verdict: APPROVED**
Reviewed the committed state of `memdio-rs/bench/compose_parity.py` (530 lines) and `test_compose_parity.py` (566 lines); working tree is identical to commit cdf908d (`git diff cdf908d` on both files is empty). This closes the two R3 FAILs.

## R3 FAILs re-checked

### Item 1 (was FAIL) — repeatable `--cell` per-cell mode — PASS
- `--cell HOST:WORKLOAD:FILE` is a repeatable `action="append"` argument (compose_parity.py:331); `_parse_cell_specs` (:284-299) validates 3-part HOST:WORKLOAD:FILE and rejects unknown hosts.
- Four explicit inputs work: a real `$TMPDIR` composition with mac-short, mac-long and a37 cells wrote `<out-dir>/results/<workload>/postfix-parity-summary.md` + `-crosshost.json` for both workloads; both runs exit 0.
- Mutually exclusive with `--mac/--a37` (compose_parity.py:349-352); live check: `--mac ... --cell ...` → exit 2.
- Missing cell: without `--allow-missing` exits 2 **before any write** (`test_cell_mode_missing_cell_without_allow_missing_exits_2`, :500-506, also asserts `out/results` was never created); with `--allow-missing` the absent host is a full MISSING row (:176-177) — no blank cells (verified in the real output).

### Item 3 (was FAIL) — run_repeats statistic helpers actually called — PASS
- `rr.median(per)`, `rr.iqr_bounds(per)`, `rr.stability(per, med)` in `derived_stats` (compose_parity.py:163-167); `rr.speedup_median([py], [rust])` (:196). No local reimplementation (grep: no `def median`/`def iqr`/`statistics.` in the file; docstring :33-35 states "never reimplemented locally").
- Mutation-sensitive test: `test_cell_mode_calls_every_run_repeats_helper` (test_compose_parity.py:550-566) monkeypatches all four helpers as spies and asserts each was invoked, so deleting any call fails the suite.

## Other items (no regression from R3's PASSes)

| Item | Verdict | Evidence |
|---|---|---|
| 2. Determinism over two real runs | PASS | Two `$TMPDIR` compositions: `diff -r` clean; identical sha256 per artifact pair (e.g. long MD `384b73eb…`, short MD `ccb58106…`; both runs). Timestamp derives from inputs, never the wall clock (:422-424). |
| 4. §6.4 cross-host refusal wording | PASS | `refusal_message()` (:133-139) and outputs carry "not a claim (protocol §6.4)"; the ratio table rows label the judgement and the JSON records `"imported_from": "run_repeats.cross_host_ratio"` (:347). |
| 5. Documented exit codes | PASS | Docstring :39-41 states 0/2/3; `EXIT_MISSING=2` (:51) and `EXIT_HELPERS=3` (:52) are implemented (absent/unusable input → 2 at :225/:347/:351/:358/:364/:394/:399/:407/:412; helpers-unimportable → 3 at :313) and exercised by tests (`test_exit_3_when_helpers_absent`, :273-286 exit-2 tests). |
| 6. Cell-mode tests fail if cell mode removed | PASS | `test_cell_mode_*` (:487-548) drive `cp.main(argv)` with real `--cell` flags; removing the mode makes argparse reject `--cell` (SystemExit ≠ 0), failing all six cell-mode tests. The helper-use test additionally pins all four `rr.*` calls. |

## Tooling
- `.venv/bin/python -m pytest memdio-rs/bench/test_compose_parity.py -q` → **30 passed**.
- `.venv/bin/python -m ruff check` on both files → **All checks passed**.

## Scope note
No files other than this report were written; no benchmarks or git commands beyond the read-only `git diff cdf908d` check were run.
