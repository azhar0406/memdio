# s80 — vec_side hardening: deterministic tests (task AV)

Branch `task-av-s80` (local only, never pushed). Deterministic-only suite:
`tests/test_vec_side_hardening_av_s80.py` — **12 passed, 2 strict-xfailed**
in a throwaway HOME (`HOME=/home/node/tmp/opencode/av-s80/home
TMPDIR=/home/node/tmp/opencode/av-s80/tmp python3 -m pytest -q
tests/test_vec_side_hardening_av_s80.py`, 3.5s). No product-code changed.
No threads, no racing processes. The prod-shaped checks run on a plain
file COPY of `/home/node/prod-backups/index-20261225-post-at.db`
(411MB, `shutil.copyfile`; the source is never SQLite-opened and is
stat-checked before/after to prove it stayed untouched).

## Findings, by severity

### F1 (high, strict xfail) — stale side rows are never repaired
An external (SQL-only, pre-AT-style) `DELETE FROM memories` leaves an
orphan side row. When a later external INSERT **reuses that rowid** with a
new embedding, counts balance (side == main), so `_vector_scan_source()`
keeps the fast path ON and serves the OLD vector. `close()`+reopen does
not fix it: the backfill copy is

```sql
INSERT OR REPLACE INTO vec_side(rowid, embedding)
SELECT m.rowid, m.embedding FROM memories m
WHERE m.embedding IS NOT NULL
  AND m.rowid NOT IN (SELECT rowid FROM vec_side)   -- <-- skips existing rowids
```

so a rowid the side table already has is NEVER replaced — despite the
docstring claim "INSERT OR REPLACE also repairs stale side rows"
(memdio/core/storage.py, `_backfill_vec_side`). The stale vector then
persists forever: semantic search silently scores that memory by the wrong
vector (measured: sim 1.0 on the main scan vs ~0.0 via the stale side row).
Minimal repro: `test_rowid_reuse_stale_side_row_repaired_on_open`.
**Suggested fix** (self-heals F1 and F2 in one statement):

```sql
INSERT OR REPLACE INTO vec_side(rowid, embedding)
SELECT m.rowid, m.embedding FROM memories m
LEFT JOIN vec_side v ON v.rowid = m.rowid
WHERE m.embedding IS NOT NULL
  AND (v.rowid IS NULL OR v.embedding IS NOT m.embedding);
```

plus correct the docstring.

### F2 (medium, strict xfail) — wrong-length blobs corrupt results invisibly
`vector_full_scan` on a wrong-length `vec_side.embedding`:
* 8-byte blob: the row is **silently dropped** from scan results (recall
  loss) while the completeness check (COUNT of non-NULL only) keeps the
  fast path ON — it is blind to the corruption;
* embedding + 1 extra byte: **tolerated**, correct sim returned (trailing
  byte ignored);
* nothing ever repairs it — reopen leaves the bad blob (len stays 8) and
  the backfill skips the rowid (F1).
Tests: `test_wrong_length_side_blob_scanned_with_garbage_not_crashing`
(facts) + `test_wrong_length_side_blob_must_not_corrupt_scores` (expected
behaviour, xfail). **Suggested fix**: require `SUM(LENGTH(embedding) <>
dim*4) = 0` in `_vector_scan_source()`'s completeness check (BLOB LENGTH is
bytes; keeps the check index-cheap), so mismatches fall back; F1's
byte-compare backfill then heals the row.

### F3 (info) — orphan side rows are detected and harmless (task item a)
SQL-only main delete → counts (side N, main N-1) → fast path **off**
(scans fall back to `memories`; the fast path does NOT stay on until the
next open). No ghost is possible: the scan JOINs rowids back to `memories`
(and filters `is_current=1`), so orphan rowids can never surface, even
with the vec_side scan forced. The next open's sweep
(`DELETE FROM vec_side WHERE rowid NOT IN (SELECT rowid FROM memories)`)
removes the orphan and the fast path returns, marker intact. Verified on
a fresh store and on the prod-shaped COPY. Caveat observed there: with
`foreign_keys=ON` a raw SQL delete must first clear `memory_relations`
rows (the prod test picks an unrelated victim; memdio's own `delete()`
does this cleanup).

### F4 (info) — superseded / is_current churn (item b)
Side table is unaware of `is_current`; supersede/unsupersede leaves it and
the fast path untouched; results are filtered post-JOIN (default excludes,
`include_superseded=True` includes). Keeping vectors of superseded rows in
vec_side is consistent with the `memories` scan and harmless.

### F5 (info) — NULL-embedding rows (item c)
Invisible to BOTH scan sources (vector_full_scan skips NULL even on the
main table), not counted by completeness, never copied by the backfill.
`semantic_search`'s own auto-embedding pass embeds them and writes the
side row in the same transaction, after which they are findable — tested.

### F6 (info) — double open / marker / half-populated (item f)
Reopening repeatedly is idempotent (no duplicated side rows, marker '1').
Deleting the marker while connected does not change the fast path
(live-count check only); the next open restores it. A half-populated
vec_side disables the fast path (fallback keeps results correct) and the
open-time backfill completes it. **Item (d)**: a main row inserted without
a side row while the fast path is active IS found by semantic search
before any backfill — the count imbalance flips the scan to `memories`,
which sees it; the next open copies the side row and the fast path
returns. **Item (e)**: see F2.

## Suggested follow-ups (not applied here)
1. F1 byte-compare backfill + docstring fix (one statement, no schema change).
2. F2 length term in `_vector_scan_source()` completeness check.
3. Docs note that vec_side self-heals only at open — long-lived processes
   keep the fallback (correct but slow) until then after external writes.
