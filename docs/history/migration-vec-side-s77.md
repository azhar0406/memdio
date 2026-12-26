# Migration note: the `vec_side` vector side table (s77, layout v2 in s81)

Upgrading to a memdio build with the narrow vector side table needs **no
manual step**: on the **first open of an existing store** the new code
creates `vec_side(rowid INTEGER PRIMARY KEY, mem_id TEXT NOT NULL, embedding
BLOB NOT NULL)` (plus a small partial index on `memories` and a `vec_side`
marker row `= '2'` in `memdio_meta`) and **backfills** the side table from
the existing `memories.embedding` column in 500-row batches (one
transaction per batch, so an interrupted or concurrent pass is simply
resumed by the next open). A store already carrying the pre-release
marker-`1` layout (`vec_side` without the `mem_id` column) is dropped and
rebuilt **once** into this v2 layout - one extra pass over the embeddings,
then never again. On the production store (3,284 memories / ~405 MB) the
backfill pass took ~1.4 s and the database grew by ~6.5 MB.

**Take a backup of `index.db` before upgrading** (a plain file copy while
the server is quiesced, or `VACUUM INTO`), even though the migration is
purely additive — same rule as any schema touch.

The change is additive by construction: `memories` keeps its `embedding`
column and every existing row unchanged, `encoder_version` stays 3, and
older memdio builds keep reading and writing the store exactly as before
(they simply do not maintain `vec_side`; newer opens backfill whatever
they missed). Vector scans use the side table **only while it is verifiably
complete** and otherwise scan the main table as before, so results are
identical in every mixed state.

## Rolling the side table back

To remove the side table (e.g. to reclaim its ~1.5 % disk or after
downgrading the code):

```sql
DROP TABLE vec_side;
DROP INDEX idx_memories_has_embedding;
DELETE FROM memdio_meta WHERE key = 'vec_side';
```

`store()`/`delete()` detect the missing table and stop writing it, and all
vector scans fall back to the previous `vector_full_scan('memories', …)`
path — behaviour returns to the pre-0.3.3 code path with no data loss.
