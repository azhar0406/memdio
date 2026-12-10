# memdio Phase-0 profiling harness

Baseline measurement for the store / retrieve / semantic / FTS hot paths of the
**current Python implementation**, so later Rust work has something to compare
against. This directory is owned by the profiling workstream and does not touch
packaging or the strict benchmark gate.

## Run

```sh
# Full baseline (200 memories, 50 queries, 3 passes) -> profiling/results/
.venv/bin/python profiling/profile_memdio.py

# Fast smoke check
.venv/bin/python profiling/profile_memdio.py --quick

# Custom scale / destination
.venv/bin/python profiling/profile_memdio.py --corpus 500 --repeats 5 --out-dir /tmp/prof
```

Outputs are written last, as one complete write each:

- `profiling/results/profiling_baseline.json` — machine-readable measurements
- `profiling/results/profiling_baseline.md` — ranked tables and per-workload detail

## Workloads

| workload | measures | real code path |
|----------|----------|----------------|
| `store` | per-memory ingest latency | `StorageManager.store()` (codec encode + FLAC write + FTS insert) |
| `retrieve` | per-memory read latency | `StorageManager.retrieve()` (FLAC read + codec decode) |
| `fts` | per-query FTS5 latency | `StorageManager.search()` |
| `semantic_scan` | per-query top-k cosine scan | numpy proxy for sqlite-vector `vector_full_scan` |

`store` and `retrieve` are additionally decomposed into their codec vs
FLAC/IO components so the report can attribute where time is spent.

## Known environment limitations

- `fastembed` and `sqlite_vector` are not installed here, so the real
  `StorageManager.semantic_search()` path (query embedding + vector extension
  scan) cannot run. `semantic_scan` uses synthetic unit-normalised 384-dim
  float32 vectors and an in-memory numpy scan — the same shape of work, but a
  lower bound that excludes BLOB reads, joins and embedding-model cost.
- The prebuilt `memdio_rs` extension in `.venv` is a stale, mis-aligned Mach-O
  `.so` that fails to `dlopen`, so the active codec backend is the Python
  fallback. All timings are that fallback.

## Tests

```sh
.venv/bin/python -m pytest profiling/test_profile_memdio.py -q
```
