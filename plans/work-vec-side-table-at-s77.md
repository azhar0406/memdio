# s77 — narrow vector side table for relation scan + semantic search (task AT)

Branch `phase6-archive` (repo HEAD d5e995d at task start), ONE local commit
(see below), never pushed/tagged. Everything below is on disk.

## What was built

A purely additive `(rowid, embedding)` side table so `vector_full_scan`
never touches the fat `memories` rows (s75 measured the scan cost as
per-byte; flac blobs dominate — prod store 61 ms warm / 298 ms cold per
relation-scan window at 3,284 rows). Scans read the narrow table and join
back to `memories` by rowid; results are byte-identical either way.
`encoder_version` stays 3; `memories.embedding` is untouched, so older
memdio and `plans/work-storage-format-spec-s53.md` keep working.

### Design points (a)–(d) and where they live (`memdio/core/storage.py`)

- (a) `vec_side(rowid INTEGER PRIMARY KEY, embedding BLOB)` created +
  registered (`vector_init`, per connection, same as `memories`) in
  `_init_db`: **storage.py:523-528**. `_VEC_SIDE_BATCH = 500` at :69.
- (b) `store()` writes the side row **inside the same transaction** as the
  main row (the commit below also carries the FTS row): :821-832. Side
  bytes are read back from the just-written main row, so both tables are
  bit-identical. `_find_similar` / `semantic_search` /
  `_detect_relations_and_contradictions` all funnel through `_vector_scan`
  (:648-668) and the semantic path (:1096-1104), which pick the table via
  `_vector_scan_source()` (:578-599). `delete()` drops the side row in the
  same transaction: :966. The model-switch re-embed loop refreshes side
  rows per row (same transaction): :1085-1092.
- (c) On every open `_backfill_vec_side()` (:601-645) copies missing side
  rows in **500-row single-statement transactions** (`INSERT OR REPLACE
  … SELECT … NOT IN … LIMIT ?`), so a kill mid-way simply leaves the rest
  for the next open (idempotent, resumable). Orphan side rows are swept
  (:637). Marker `('vec_side','1')` recorded in `memdio_meta` after a
  verified pass (:640-641) — informational; scans re-check live.
  Concurrency reuses the AP/s74 machinery: `PRAGMA busy_timeout=30000` +
  `_switch_to_wal` retry already in `__init__`; every statement is
  idempotent DDL/DML, so two processes opening the same store at once
  converge on one complete side table.
- (d) `_vector_scan_source()` (:578-599) uses `vec_side` **only while
  `COUNT(side) == COUNT(memories WHERE embedding IS NOT NULL)`**; any
  missing/incomplete/absent side table → main-table scan (correct results,
  old speed). The count check is index-only via the additive partial index
  `idx_memories_has_embedding ON memories((1)) WHERE embedding IS NOT NULL`
  — EXPLAIN confirms `SCAN memories USING INDEX idx_memories_has_embedding`
  (1.3 ms on the prod-shaped copy, no fat-row heap reads). A hand-dropped
  `vec_side` (documented rollback) is tolerated by `_side_write`
  (:558-576), which disables the side path and keeps the store writable.

### Deviations from the task text (each deliberate, each additive)

1. The partial index `idx_memories_has_embedding` on `memories` (see (d)):
   without it the per-scan completeness check is a fat-heap count
   (~2.4 ms at 3k rows, and it reads every heap page); with it the check
   costs 0.07 ms in the synthetic and 1.3 ms on the prod-shaped copy. It
   is a new index (additive); rollback drops it.
2. `vector_init('vec_side', …)` is called on every connection in
   `_init_db` — required by the sqlite-vector extension ("vector_full_scan:
   unable to retrieve context" without it; verified in a throwaway probe).
3. The open-time pass also **sweeps orphan side rows** (external DELETEs
   would otherwise skew the completeness check forever and silently keep
   the fallback path).
4. `_backfill_vec_side(max_batches=None)` takes a batch cap so the
   kill-in-the-middle test can deterministically simulate a killed pass.
5. The `semantic_search` re-embed path (model switch) refreshes side rows
   per re-embedded row — otherwise the fast path would serve stale
   vectors from the previous model (main table alone would be enough
   under the old code, but not once the side table is authoritative).
6. `store()` also still syncs FTS in the same commit (pre-existing
   behaviour, unchanged).

## Tests (temporary HOMEs only; production store never opened)

New file `tests/test_vec_side_table_at_s77.py` (7 tests, deterministic
sha256-seeded fake embedder, skips if the vector extension is absent):

| Requirement | Test |
|---|---|
| equivalence old-vs-new, 50 queries, top-10 ids+distances equal | `test_equivalence_50_queries_old_vs_new` (raw `_vector_scan` AND `semantic_search`, both forced through each scan table) |
| old-format store (no side table) opens, backfills, same results | `test_old_format_store_backfills_on_open` (also asserts the `memdio_meta` marker) |
| old-code-path write (row inserted without side row) | `test_old_code_path_write_picked_up_by_backfill` (correct results immediately via fallback, fast path after reopen-backfill) |
| kill-in-the-middle resume | `test_kill_mid_backfill_resumes` (batch=50, `max_batches=1`, partial count, reopen completes to 120/120) |
| two concurrent first opens | `test_two_concurrent_first_opens` (2 openers + a competing connection holding a write transaction, s74 pattern; both succeed, 60/60 side rows) |
| store() main+side one transaction / rollback takes both | `test_store_writes_main_and_side_in_one_transaction` (FTS sync broken → rollback leaves no main row, no side row) |
| delete keeps the fast path (no orphans) | `test_delete_removes_side_row_keeps_fast_path` |

Runs: `pytest tests/test_vec_side_table_at_s77.py -q` → **7 passed**.
Golden fixture decode unchanged: `tests/test_golden_decode.py` passes
(also inside the full suite below). Adjacent suites
(`test_storage.py`, `test_storage_first_run_wal_ap_s74.py`,
`test_shared_scan_and_overlap_s69.py`, `test_recall_resilience.py`,
`test_retrieval_v4.py`, `test_api.py`, `test_mcp_server.py`) → **87 passed**.
Full suite in the working tree after the last code edit:
**542 passed, 90 skipped** (90 are pre-existing env skips). Fresh-clone
full-suite run of the final commit recorded in the work report.

## Measurements (throwaway copies only; production untouched)

Method: masters built with the sqlite backup API from
`file:/root/memdio/index.db?mode=ro` (3,284 rows, 404,701,184 B; size+mtime
verified unchanged after every step: `404701184 1798204843` both times).
Master A = prod copy as-is (old path). Master B = A + first open of the new
code (backfilled: side 3,281 == main-emb 3,281; +6.5 MiB; backfill+s-open
1.41 s). Both masters converted to `journal_mode=DELETE` so each per-run
copy is a single file. Each iteration = fresh copy (+`fdatasync` +
`posix_fadvise(DONTNEED)` for cold), one timed window containing exactly
the production statement (`vector_full_scan(?, 'embedding', ?, 8)` joined
back to `memories`, `is_current=1`, ordered) or one real `memdio encode`
CLI run (before = worktree at d5e995d, after = working tree; model cache
pinned to the shared `/home/node/tmp/fastembed_cache`, fake HOME per run).
n=7 per block, run alone (machine otherwise idle; 1-min load at each block
start recorded in `results.jsonl`):

| block | min ms | median ms | load@start |
|---|---|---|---|
| scan_before_warm | 57.0 | **61.4** | 0.86 |
| scan_before_cold | 284.4 | **298.3** | 0.88 |
| scan_after_warm | 2.21 | **2.31** | 0.88 |
| scan_after_cold | 3.72 | **4.33** | 1.12 |
| encode_before_warm (clean) | 1260.1 | **1307.0** | 0.78 |
| encode_before_cold (clean) | 928.3 | **962.0** | 1.25 |
| encode_after_warm (clean) | 1225.4 | **1262.9** | 1.87 |
| encode_after_cold (clean) | 686.3 | **717.2** | 2.18 |

Scan: **26×/69× faster** (warm/cold). Encode of the short text:
**−44 ms warm / −245 ms cold median** on the clean re-run (a first run
interleaved with the test-suite load showed −175/−300; direction agrees).
Encode cold being *faster* than encode warm in both arms is the fresh-copy
dirty-page writeback slowing the warm runs — the before/after comparison
at each temperature is apples-to-apples. Model load (~1 s) dominates the
encode absolute numbers; the deltas track the scan deltas.

Fresh clone of the final commit (`git clone file:///home/node/work…77-clone`):
`pytest tests -q` → **504 passed, 128 skipped** (twice, stable) — the 38
extra skips vs the working-tree run are environmental (`compiled
memdio_rs_native extension not found`, opt-in `MEMDIO_S51_TMP`); the s77
file itself: **7 passed** in the clone.

Disk: before any of my copies `df /home/node` showed
`/dev/vdc 49G 28G 21G 58%`; mid-bench peak (masters + per-run copies)
`49G 31G 19G 62%`; after cleanup `df /home/node` shows
`/dev/vdc 49G 28G 21G 58%` again. Production `/root/memdio/index.db`:
size+mtime `404701184 1798204843` identical before, during and after the
whole measurement session (only ever opened `mode=ro`).
Throwaways created and deleted by me: `/home/node/tmp/opencode/s77-proto`,
`/home/node/tmp/opencode/s77-bench` (masters, per-run homes, results), the
`old-code` worktree (`git worktree remove`), and the fresh-clone dir. No
new mktemp HOMEs with `.rustup`/`.cargo` were created; the real HOME cache
was only pinned, never copied.

## Files touched

`memdio/core/storage.py`, `tests/test_vec_side_table_at_s77.py`,
`CHANGELOG.md` (line under `## Unreleased`),
`docs/history/migration-vec-side-s77.md`, this note. Nothing else staged.
