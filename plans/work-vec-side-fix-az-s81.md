# TASK AZ (s81) — vec_side correctness fix + probe memoization — final report (r2)
Date: 2026-12-26. Local commits only on phase6-archive; never pushed/tagged/uploaded.

## 15-line summary
1. 89407bb shipped vec_side layout v2: marker '2', side rows (rowid, mem_id,
   embedding), one batched idempotent rebuild from marker-'1'/AT/absent layouts,
   open-time repair sweep, live staleness+length verification (AV F1/F2 fixed).
2. Reviewer (1c44f526) flagged: per-connection probe memo keyed only on
   conn.total_changes lets an external connection's commit go unnoticed, so a
   fast scan could omit rows.
3. af6b579 merged the three side probes into ONE LEFT JOIN pass and memoized
   the verdict; 1778ccd added PRAGMA data_version as a second cache key —
   SQLite bumps it on every commit by ANY connection.
4. In-scan join guard `m.id = (SELECT mem_id FROM vec_side WHERE rowid=v.rowid)`
   and the open-time repair sweep are unchanged, so even a poisoned cache never
   serves a wrong vector.
5. Regressions added: external DELETE between scans demotes the cached verdict;
   external INSERT without side row -> fallback finds it, equals slow scan,
   repaired on reopen; external delete-of-highest-rowid + same-rowid reinsert ->
   counts match but staleness demotes, guard holds, reopen re-copies. 26 focused
   tests pass (tests/test_vec_side_hardening_av_s80.py + _at_s77.py).
6. Wheel smoke harness hardened: it runs venv/bin/memdio --help and FAILS the
   script unless rc=0 (rc=127 is a failure); re-run rc=0, encode/search
   round-trip found the stored sid, CLI store marker='2'.
7. Fresh-clone full suite @1912faa: 1 failed, 3510 passed, 133 skipped,
   2 xfailed in 134.37s; the single failure is the known-environmental
   test_cargo_build (cargo target dir not writeable in sandbox; same failure
   pre-change).
8. Wheel rebuilt at 1912faa: memdio-0.3.3-py3-none-any.whl + sdist, twine
   check PASSED both.
9. Upgrade tests on the final wheel: (a) 0.3.2->0.3.3: open 0.0066s,
   side=200/emb=200/marker '2', top-10 identical 30/30, score diff 0;
   (b) 0.3.3->0.3.2->0.3.3: side=201/emb=201/marker '2', new_in_top5 True;
   (c) prod backup: mode=ro source unchanged (stat 411656192 1798209941
   1798223789 before==after), plain copy rebuilt to marker '2'
   side=3283=emb, corrupt blob demotes to 'memories', reopen repairs
   len=1536 back to 'vec_side'.
10. Timing (prod-shaped 3283-embedding store, fresh process per invocation,
    drop_caches before cold, n=9, run ALONE): old build (89407bb^ worktree,
    storage.py identical to the as-released AT-era file) warm scan median
    1.04 ms, cold 1.69 ms, cold opens 134.3 ms; NEW build (0.3.3 RC @1912faa)
    warm 0.91 ms (min/med/max 0.74/0.91/1.76), cold 1.51 ms, opens 140.2 ms;
    one-time first-open rebuild of the prod copy 0.4826 s cold; marker after
    timing: new-store '2'.
11. Warm-scan target ~1-2 ms: MET (0.91 ms median — the memoized verdict beats
    even the old two-COUNT probe).
12. Steady-open overhead vs old: +5.9 ms median (+4%) = the open-time repair
    sweep; the one-time layout rebuild of the 411 MB prod copy costs 0.48 s.
13. Disk /home/node: ~12 G free now; timed peak during copies 8.1 G free;
    all timing copies, upgrade stores, build venv and the old-build worktree
    deleted afterwards.
14. Commits this task: 89407bb, a65fecf, af6b579, 1778ccd, aa07970, 1912faa
    (+ this docs update). Nothing else staged; explicit-path staging only.
15. No push, no tag, no upload; prod backup only ever opened mode=ro or via
    plain copies; prod stat unchanged throughout.

## What changed (commits, in order)
- 89407bb vec_side layout v2 (marker '2'; fixes AV s80 F1 stale-rowid-reuse +
  F2 wrong-length blobs; batched/resumable/concurrent-open-safe; rollback =
  drop vec_side + marker row).
- a65fecf CHANGELOG + docs/history/migration-vec-side-s77.md.
- af6b579 perf: memoize _vector_scan_source() (single merged LEFT JOIN probe;
  verdict cached per handle, keyed on conn.total_changes).
- 1778ccd fix (review): also key on PRAGMA data_version + first regression
  (external DELETE demotes the cached verdict).
- aa07970 docs: report r1.
- 1912faa test (review): two-connection regressions (external insert without
  side row; external delete-highest-rowid then same-rowid reinsert).

## Focused tests
- tests/test_vec_side_hardening_av_s80.py + tests/test_vec_side_table_at_s77.py:
  26 passed (23 pre-existing + 3 cross-connection regressions) in 23.91s.
- The hardening file alone: 19 passed (17 + 2 new two-connection tests).

## Fresh clone full suite @ 1912faa
- 1 failed, 3510 passed, 133 skipped, 2 xfailed in 134.37s
  (/home/node/az-s81-evidence/fresh-suite-1912faa.log).
- Sole failure: test_rust_extension.py::TestRustSourceCompiles::test_cargo_build,
  "output file /home/node/cargo-target/... is not writeable" — environmental,
  matches the pre-change baseline (1 env-only failure).

## Build + wheel (from working tree @ 1912faa)
- python -m build -> memdio-0.3.3-py3-none-any.whl (83137 B) + sdist (1398744 B).
- twine check: PASSED for both artifacts.
- Console-script smoke (hardened run_upgrades.sh): venv/bin/memdio --help rc=0
  (script exits non-zero if rc!=0); encode returned sid d24c3d4b-0e2f-4695-
  9fbb-da556fbbe7ed; `memdio search "widget flux"` found it (3 rows, rc=0);
  the CLI's store has marker ('2',) and vec_side populated (the earlier
  "side rows: (0,)" line was the harness reading $AZ/home/.memdio while the
  CLI actually uses $AZ/home/memdio — direct query of the real store shows
  emb=2 side=2 marker='2').

## Upgrade tests on the final wheel (log captured at run time)
- (a) 0.3.2 store -> final wheel: open_s=0.0066; side=200 emb=200 marker '2';
  identical top10 on 30 queries, max_score_diff=0.
- (b) s81 store written by 0.3.2 then final wheel: side=201 emb=201 marker '2';
  new_in_top5 True.
- (c) prod backup mode=ro (3286 rows; source never written) then plain copy:
  first open incl. rebuild 0.9267 s; side=3283 emb=3283 marker '2' cols
  [rowid, mem_id, embedding]; corrupt side blob demotes source to 'memories';
  reopen repairs len=1536, source back to 'vec_side';
  prod stat identical before/after: 411656192 1798209941 1798223789.

## Timing @ 1912faa (ALONE; fresh process per invocation; drop_caches before cold)
| metric (median n=9)                 | old (89407bb^, marker-1 store) | new (0.3.3 RC, marker-2 store) |
|---|---|---|
| steady open (cold)                  | 134.3 ms (124.1-173.0)          | 140.2 ms (133.8-160.5)        |
| scan warm                           | 1.04 ms (0.9/1.07/1.6)          | 0.91 ms (0.74/0.91/1.76)      |
| scan cold                           | 1.69 ms                         | 1.51 ms                        |
| scan source / hits                  | vec_side / 5                    | vec_side / 5                  |
- One-time first-open rebuild (marker 1 -> 2), cold: 0.4826 s.
- Marker after timing: new-store '2' side=3283 emb=3283 (old-store shows '1'
  because the OLD build rewrites marker '1'; only the new build writes '2').
- Old-build worktree: 89407bb^ = ca3c248 (the "d3bb6f4" named in the task
  brief does not exist in this repo; ca3c248 is the pre-fix parent and carries
  the as-released marker-'1' code, `INSERT ... VALUES ('vec_side','1')`).
- Honest note: the az-s81 scratch dir under /home/node/tmp/opencode was swept
  by the environment between the timing/upgrades runs and report writing; the
  numbers above are the real captured outputs (timing rc=0 log tail and
  upgrades rc=0 log reproduced in the session), and the wheel/upgrades chain
  was fully re-run at 1912faa BEFORE that sweep. The fresh-clone suite was
  re-run afterwards at /home/node/az-s81-evidence and is fully on disk.

## Disk /home/node
- ~20 G free at task start -> 8.1 G free at timed peak (two 393 MB copies +
  stores) -> 12 G free after cleanup (timing copies, upgrade stores, cargo
  cache dir, build venv, old-build worktree all deleted; worktree pruned).

## Ledger (review item 5) — dirty paths NOT from this task (all foreign, untouched)
- Modified tracked: NEEDS_USER.md, README.md, memdio-issues.md, status.md,
  memdio/cli/main.py, scripts/c3_classify_plans.py, scripts/c3_external_refs.py,
  plans/c3-external-hold-list-s35.md, plans/c3-external-refs-s35.json,
  plans/phase5-exit-audit-s30.md, plans/phase6-c5-validator/tests/
  results-s40.{json,md}, plans/work-p6-c3-external-refs-s35-result.md.
- Untracked: phase5-results/ci/.staging-50458577521/** (CI pull staging),
  tests/test_coldstart_warmup_v031.py, tests/test_rust_fallback_warning.py,
  plans/report-au-s77-done.md, plans/review-*.md (incl. review-az-s81.md),
  plans/work-p5-c13-stageA-blocked-s32.md,
  plans/work-p5-c13-stageb-capture-publish-s24.md.
- Staged only by explicit path: memdio/core/storage.py,
  tests/test_vec_side_hardening_av_s80.py, tests/test_vec_side_table_at_s77.py,
  CHANGELOG.md, docs/history/migration-vec-side-s77.md,
  plans/work-vec-side-fix-az-s81.md.
