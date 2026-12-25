# Robustness characterization — memdio store (task AX / s80)

Local-only work in worktree `/home/node/work/memdio-wt-ax` (branch `task-ax-s80`).
No push / tag / upload. No edits to `memdio/core/storage.py`, version files,
CHANGELOG or workflows. A bug found is **reported**, not fixed in product code.

## Method

- Every memdio run uses a **throwaway HOME** (`~/memdio/index.db`) or a throwaway
  `base_path`; the live store is never opened for writing.
- Permission scenarios (read-only / unwritable) are meaningless as **root** (root
  bypasses the permission bits), so those cases drop to **uid 65534 (`nobody`)** via
  `setpriv --reuid 65534 --regid 65534 --clear-groups`. The worktree is world-readable
  and the CLI uses system `python3`, so `nobody` can run it with `PYTHONPATH` set.
- Production-shaped data is handled as a **copy only**: read open
  `file:<copy>?mode=ro&immutable=3`; the source
  `/home/node/prod-backups/index-20261225-post-at.db` is never written (size verified
  unchanged afterwards).
- CLI invoked inline: `python -c "from memdio.cli.main import app; app(sys.argv[1:])"`.

## Ranked issues (most → least severe)

| # | Issue | Impact | Graceful? | Test |
|---|-------|--------|-----------|------|
| R1 | Truncated `.db` → whole store unreadable | high (file-level data loss) | yes — typed error, exit 1 | `test_truncated_db_*` |
| R2 | Corrupted `flac_blob` → that record unreadable | medium (one record) | yes — typed error | `test_flac_blob_flip_in_db_*` |
| R3 | ECC/CRC don't cover the FLAC transport | medium (no recovery) | n/a (no crash) | `test_ecc_recovers_flac_blob` (xfail) |
| R4 | `max_page_count` doesn't cap writes via CLI (WAL) | low (simulation weak; durability OK) | n/a | `test_max_page_count_blocks_cli_encode` (xfail) |
| R5 | read-only DB/dir, missing/unwritable HOME → clean error | low (expected) | yes | `TestReadOnly`, `TestHomeFailures` |

Data-safety summary: the SQLite container is single-file, so **any** physical damage
to `index.db` (truncate, corruption) makes the *whole* file unreadable — there is no
per-record recovery at that layer. Per-record damage (`flac_blob` flip) only affects the
one record. ECC/CRC protect the reconstructed payload bytes, not the FLAC container.

---

## (a) Disk full — `PRAGMA max_page_count`

**CLI behaviour (realistic):** after capping at the current page count, a subsequent
`memdio encode` still **succeeds**; the row folds into the WAL and the store stays
healthy. `page_count` can grow well past `max_page_count` (observed 161 vs cap 26).

```
$ memdio encode "seed cli"                      -> "Memory stored with ID: ..."  (rc 0)
$ sqlite3 index.db "PRAGMA wal_checkpoint(TRUNCATE); PRAGMA max_page_count=24"
$ memdio encode "should fail disk full"         -> "Memory stored with ID: ..."  (rc 0)
$ memdio list                                    -> 2 records                  (rc 0)
PRAGMA integrity_check -> ok ; rows memories=2 ; rows vec_side=2   (main & side in lockstep)
```

**Genuine "database is full" path (single connection):** once the main file is capped at
its current size, the next `store()` that must extend it raises `OperationalError`
`database or disk is full`; the failing transaction **rolls back atomically**,
`integrity_check` stays `ok`, and existing rows stay in lockstep.

```python
s = StorageManager(base_path=...)
s.store("seed one"); s.store("seed two")
con = s._conn
con.execute("PRAGMA wal_checkpoint(TRUNCATE)")          # page_count == 29
con.execute("PRAGMA max_page_count=29")
s.store("must fail")  # -> sqlite3.OperationalError: database or disk is full
# after: integrity_check == 'ok'; memories == 2; vec_side == 2 (atomic rollback)
```

See `tests/test_robustness_ax_s80.py::TestDiskFull`.

## (b) Read-only DB file / read-only directory  (run as `nobody`)

```
# read-only DB file (dir writable by nobody, db chmod 444)
$ memdio encode "seed"        -> "Memory stored with ID: ..."  (rc 0)
$ chmod 444 memdio/index.db
$ memdio encode "must fail"   -> "Error encoding memory: attempt to write a readonly database"  (rc 1)

# read-only directory (memdio dir chmod 555)
$ memdio encode "seed"        -> ... (rc 0)
$ chmod 555 memdio
$ memdio encode "must fail"   -> "Error encoding memory: attempt to write a readonly database"  (rc 1)
```

Both fail cleanly with exit 1 and a clear message — **no crash**. (As root these
would spuriously succeed; the test drops to `nobody`.)

## (c) Corrupted `flac_blob` (flip bytes)

Flip bytes in the stored FLAC blob, write it back, then `retrieve()`:

```
flip bytes[100:105] of flac_blob  -> retrieve() raises (LibsndfileError: Internal psf_fseek() failed)
```

The FLAC container is structurally sensitive, so **soundfile fails before the
MC3M CRC/ECC layer** — the message is **not readable**, but the failure is a clean
typed error (no crash, exit 1 through the CLI).

**ECC / CRC at the payload layer** (where they actually operate):

- **CRC32** is stored in the MC3M/BinaryEncoder header over the RS-encoded payload and
  is checked **first**. One flipped payload byte:
  ```
  MultiChannelEncoder._extract_data(corrupt) -> ValueError: CRC mismatch: 0x363302f1 vs 0x9d7e98b0
  ```
- **Reed-Solomon ECC** `RS(255,223)` (32 parity symbols, corrects **≤16 bytes / 255**) is
  the second layer, reached only after CRC passes:
  ```
  flip   1 byte -> decode OK (corrected)
  flip  16 bytes -> decode OK (corrected)
  flip  17 bytes -> ReedSolomonError -> "unrecoverable/corrupt memory blob"
  flip  30 bytes -> ReedSolomonError -> "unrecoverable/corrupt memory blob"
  ```
  (Confirmed against the 464-byte RS payload of a ~400-byte input.)

So: **CRC** guarantees "corrupt or nothing" (fails before ECC); **ECC** repairs up to
16 symbol errors per codeword, else the blob is declared unrecoverable. Neither
recovers a *FLAC-container* corruption, which soundfile rejects first.

See `tests/test_robustness_ax_s80.py::TestEccCrcPayload`, `TestCorruptedFlacBlob`.

## (d) Truncated DB file

```
truncate index.db to 40% of its size
$ memdio list                          -> "Error listing memories: database disk image is malformed"  (rc 1)
$ memdio info x                        -> "Error: database disk image is malformed"                     (rc 1)
$ memdio encode "after truncate"       -> "Error encoding memory: database disk image is malformed"     (rc 1)
sqlite3: con.execute("SELECT COUNT(*) FROM memories") -> sqlite3.DatabaseError: database disk image is malformed
```

The whole store is unreadable once truncated; **failure is graceful** (typed error,
exit 1, no crash). No partial writes are observable — the damage is all-or-nothing at
the SQLite container level.

## (e) HOME missing / unwritable  (run as `nobody`)

```
# HOME under an unwritable root-owned tree (cannot create ~/memdio)
$ memdio encode "must fail"   -> "Error encoding memory: [Errno 13] Permission denied: '/.../memdio'"  (rc 1)

# HOME is a 555 root-owned dir
$ memdio encode "must fail"   -> "Error encoding memory: [Errno 13] Permission denied: '/.../memdio'"  (rc 1)
```

Both fail cleanly with exit 1 and a `Permission denied` message — **no crash**.

## Production-shaped data (copy only)

```
cp prod-backups/index-20261225-post-at.db  ->  throwaway copy
sqlite3 "file:<copy>?mode=ro&immutable=3"   -> PRAGMA integrity_check = ok
                                              SELECT COUNT(*) FROM memories = 3286
source size before == after (411656192 bytes)  # untouched
memdio list  (on a copy inside a throwaway HOME) -> "Found 100 memory(s)"  (rc 0)
```

Schema (`memories`, `memories_fts*`, `vec_side`, `_sqliteai_vector`,
`memory_relations`, `memdio_meta`) is compatible with the current build, so the copy is
readable end-to-end.

## Acceptance

- `python -m pytest -q tests/test_robustness_ax_s80.py` (throwaway HOME): **15 passed,
  2 xfailed** (the 2 xfails are the documented limitations R3/R4).
- Deliverables committed locally in the worktree:
  `tests/test_robustness_ax_s80.py` and `plans/work-robustness-ax-s80.md`.
