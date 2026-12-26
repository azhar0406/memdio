# TASK AZ (s81) — vec_side correctness fix + probe memoization — final report
Date: 2026-12-26. Local commits only on phase6-archive; never pushed/tagged/uploaded.

## What changed (commits, in order)
- 89407bb vec_side layout v2 (marker '2'): side row = (rowid, mem_id, embedding);
  staleness + length verification, one-time rebuild from marker-1/AT/absent
  layouts (batched, resumable, concurrent-open safe), repair sweep at open,
  rollback = drop vec_side + marker row. Fixes AV s80 findings F1 (stale rows
  from external rowid reuse) and F2 (wrong-length blobs silently dropped).
- a65fecf CHANGELOG + docs/history/migration-vec-side-s77.md.
- af6b579 perf: memoize _vector_scan_source() per handle (single merged
  LEFT JOIN probe; verdict cached, keyed on conn.total_changes).
- 1778ccd fix (review): cache additionally keyed on PRAGMA data_version, so a
  commit from ANY other connection between scans invalidates the verdict
  (regression: test_external_connection_write_invalidates_cached_verdict —
  an external-connection DELETE between scans demotes the cached 'vec_side'
  verdict to 'memories' immediately). In-scan join guard
  `m.id = (SELECT mem_id FROM vec_side WHERE rowid = v.rowid)` and the
  open-time _backfill_vec_side repair unchanged.

## Tests (focused)
- tests/test_vec_side_hardening_av_s80.py + tests/test_vec_side_table_at_s77.py:
  24 passed (23 pre-existing + 1 new cross-connection regression) in 23.65s.

## Fresh clone full suite @ 1778ccd
- 1 failed, 3508 passed, 133 skipped, 2 xfailed in 102.58s
  ($AZ/fresh-suite-1778ccd.log). Sole failure =
  test_rust_extension.py::TestRustSourceCompiles::test_cargo_build:
  `cargo build --release` fails with "output file
  /home/node/cargo-target/... is not writeable" under the sandbox — environmental,
  matches the pre-change baseline (1 env-only failure).

## Build + wheel (from working tree @ 1778ccd, s81-build-venv)
- python -m build -> memdio-0.3.3-py3-none-any.whl (83137 B) + memdio-0.3.3.tar.gz.
- twine check: PASSED for both artifacts.

## Wheel smoke + upgrade tests (final wheel installed in s81-wheel-venv)
(upgrades-1778ccd.log; throwaway HOME; console script is `memdio`)
- version 0.3.3 from wheel site-packages; `memdio --help` rc=0; encode stored
  sid 2ee83412-... and `memdio search` finds it; CLI store
  home/memdio/index.db: emb=2 side=2 marker='2'.
- (a) 0.3.2 store -> new wheel: open_s=0.0060; side=200 emb=200 marker '2';
  identical top10 30/30 queries, max_score_diff=0.
- (b) new store written by 0.3.2 then reopened by new wheel: side=201 emb=201
  marker '2'; new_in_top5=True.
- (c) prod backup (3286 rows via mode=ro; source NEVER written): plain copy
  opened cold by new build -> first open (incl. one-time rebuild) 0.8767s;
  side=3283 emb=3283 marker '2' cols [rowid, mem_id, embedding]; corrupting one
  side blob demotes scan source to 'memories'; after reopen repaired
  (len=1536) and source back to 'vec_side'. Prod stat identical before/after:
  `411656192 1798209941 1798223789` (stat size mtime ctime).

## Timing (prod-shaped: 3283-embedding copy, fresh process per invocation =
one CLI call; cold = drop_caches before the op; n=9 scan invocations, 7 warm +
7 cold scans inside each; run ALONE)
| metric (median of n=9 fresh opens) | old build (as-released, marker-1 store) | new build (0.3.3 RC @ 1778ccd, marker-2 store) |
|---|---|---|
| steady open (cold) | 130.8 ms (127.1-143.1) | 142.7 ms (133.8-164.3) |
| scan warm | 1.09 ms (0.92-3.31 min/max) | **0.81 ms** (0.72-1.37) |
| scan cold | 1.70 ms | 1.47 ms |
| scan source / hits | vec_side / 5 | vec_side / 5 |
- One-time first-open rebuild of the prod-shaped copy (marker 1 -> 2), cold:
  0.4756 s (new build); steady opens pay only the repair-sweep probes (+~12 ms
  on a 411 MB store, +9%).
- Warm target ~2 ms: MET — the memoized verdict makes the new build's warm
  scan faster than the as-released count-per-scan probe (0.81 vs 1.09 ms).
- Marker after timing: new-store marker='2' side=3283 emb=3283 (old-store
  shows marker '1' because the OLD build rewrites marker '1' on open; the
  new build only ever writes '2').
- Note: the "OLD first open" line opened with the new wheel (no PYTHONPATH),
  i.e. it measured a new-build cold rebuild too (0.4582 s); old-scan figures
  are the old build on the resulting v2 store.

## Disk /home/node
- 20 G free at task start -> 8.4 G free at timing peak (two 393 MB prod copies
  + upgrade stores) -> 9.8 G free after deleting all timing copies, upgrade
  stores, cargo cache dir, build venv, and the old-build git worktree
  (worktree remove confirmed; git worktree list clean of az-s81 entries).

## Ledger of commands (main)
- .venv/bin/python -m pytest tests/test_vec_side_hardening_av_s80.py
  tests/test_vec_side_table_at_s77.py -q
- git worktree add --detach $AZ/oldtree 89407bb^  (old build = ca3c248; its
  storage.py is identical to d3bb6f4: git diff d3bb6f4 89407bb^ --
  memdio/core/storage.py empty; worktree removed after timing)
- s81-build-venv: python -m build; twine check
- $AZ/run_upgrades.sh (smoke + a/b/c) -> upgrades-1778ccd.log
- $AZ/fresh: git fetch origin phase6-archive && checkout FETCH_HEAD;
  python3 -m pytest -q -> fresh-suite-1778ccd.log
- $AZ/timing/run_timing.sh (driver.py: fresh process per op, drop_caches
  before cold, per-invocation medians) -> old-scan.jsonl / new-scan.jsonl
- df -h; stat of prod backup before/after every copy phase.

## Contamination note
Foreign dirty files in the worktree (NEEDS_USER.md, memdio-issues.md,
status.md, cli/main.py, scripts/c3_*, plans/c3-*, phase5/6 notes, etc.) were
not touched; commits used explicit paths. Build ran from the dirty tree: the
wheel ships the committed memdio/core/storage.py (verified via
`data_version` in installed _vector_scan_source) plus foreign
cli/main.py+scripts edits that do not affect these results.
