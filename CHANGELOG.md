# Changelog

All notable changes to memdio are documented here.

## 0.3.3 - 2026-12-26

### New: narrow `vec_side` vector side table (layout marker `2`)
- `memdio/core/storage.py`: vector scans now read a narrow additive
  `vec_side(rowid INTEGER PRIMARY KEY, mem_id TEXT NOT NULL, embedding BLOB)`
  side table instead of the fat `memories` table. The first open of an
  existing store creates the table (plus the partial index
  `idx_memories_has_embedding`) and backfills it automatically from
  `memories.embedding` in resumable 500-row batches, then records the
  `vec_side` = `'2'` marker in `memdio_meta`. Every later open runs a cheap
  repair pass first: side rows left stale by an out-of-band writer (a
  deleted main row, or a rowid reused by a different memory), orphan rows
  and NULL/wrong-length side blobs are swept and re-copied from the main
  table - and even a forced fast scan verifies each side row through
  `mem_id` and falls back to a full scan while the copy is unsound, so no
  row is ever silently dropped or scored with a foreign vector. Stores
  written by the pre-release marker-`1` layout are detected and rebuilt
  once into v2 (idempotent, batched, concurrent-open safe). The change is
  additive: `memories` keeps its `embedding` column and older memdio
  ignores the side table; `encoder_version` stays 3. Take a backup before
  upgrading. Rollback: remove the `vec_side` table (and
  `idx_memories_has_embedding`) and the `memdio_meta` `vec_side` marker.
  Measured on a production-shaped store (about 386 MiB, 3.3k rows):
  relation/semantic scan 61 ms warm / 298 ms cold -> 2.3 ms / 4.3 ms;
  results identical. Migration note:
  `docs/history/migration-vec-side-s77.md`; measurements and evidence:
  `plans/work-vec-side-table-at-s77.md`, `plans/work-vec-side-fix-az-s81.md`.

### Fixes
- `memdio/core/storage.py`: first-run WAL-mode race when several processes
  open a brand-new store at once. The journal-mode switch is retried for up to
  30 s (SQLite reports "database is locked" immediately for the switch,
  ignoring `busy_timeout`), so concurrent first CLI commands no longer fail
  with rc=1 `Error encoding memory: database is locked`. Existing WAL stores
  are unaffected.
- `memdio/core/storage.py`: the first-run model-cache check stays silent
  (treats the model as cached) if the FastEmbed registry lookup raises or
  finds no match, instead of printing the ~67 MB download notice on every run.

### Changed (modest)
- Relation and contradiction detection share one `vector_full_scan` (same
  relations, supersede flags and ids). `memdio` CLI commands close their
  SQLite connection, flush stdout/stderr and exit via `os._exit` with the same
  exit code; output order, exit codes, committed rows and WAL consistency are
  unchanged, and `memdio mcp` / `memdio serve` keep normal interpreter
  teardown.
- Whole `memdio encode` of a short text improves by roughly 5-9% (modest;
  no larger claim).

### New: `memdio warmup`
- `memdio/cli/main.py`: `memdio warmup` loads the semantic-search embedding
  model once and prints the elapsed seconds, letting the one-time model
  download be paid up front instead of inside the first
  `memdio semantic-search`. Clean-venv baseline (PyPI 0.3.0): cold first
  semantic-search 5.5 s, of which the model download alone is 4.7 s (85%);
  warm-cache processes pay ~0.5 s. Additive command only: storage format
  and search results are unchanged, and the first-run notice stays as-is
  for users who never run `warmup`. Tests: `tests/test_coldstart_warmup_v031.py`.

### Opt-in: `MEMDIO_USE_RUST`
- `MEMDIO_USE_RUST` exists but needs a source-built native extension
  (`memdio_rs`, built from `memdio-rs/` with maturin); the native wheel is NOT
  on PyPI. The default is unchanged: pure Python, no Rust import, no warning.
  With the extension installed and the loader self-check passing, the opt-in
  selects the Rust MC3M codec for encode/decode; without it one fallback
  warning line is printed and the pure-Python codec is used. The `.github`
  workflow `native-wheels.yml` only builds artifact wheels; nothing is
  published to PyPI.

### Known
- 3 old rows in the production store have no embedding (keyword search only).

## 0.3.2 — 2026-12-23 (patch: query-plan fix, first-run notice, docs correction, vector-query speed-up)

> v0.3.1 was tagged by the user on 2026-12-23 (05:48 UTC) but never published (no GitHub
> Release, no PyPI); it is superseded by 0.3.2, which folds the unpublished
> 0.3.1 changes and the `Unreleased` query-plan fix into one release.

### Query-plan fix: materialized-subquery rewrite for vector similarity JOIN
- `memdio/core/storage.py`: both vector-similarity JOINs (`semantic_search`
  and `_find_similar`) now materialize the `vector_full_scan` result as a
  subquery before joining against `memories`, with `ORDER BY v.distance`.
  On a 3,196-row production store this takes the semantic-search query from
  **63.67 s → 0.0524 s** (measured, same query vector, same connection role).
  The old plan drove the join from `idx_memories_current` and scanned the
  virtual table one rowid at a time (O(n) re-filtering); the new plan scans
  the vector subquery first and searches `memories` by integer primary key.
  Storage format, result set, and result ordering (now explicitly by
  distance) are unchanged.
- Measured end-to-end encode speed-up (from `plans/work-encode-timing-s57.md`): `memdio encode on a copy of a 3,222-memory store (~398 MB): median 87.5 s (0.3.0, 3 runs, 73.7-88.2 s) -> 1.0 s (0.3.2, 3 runs, 0.9-1.5 s); identical top results; OS page cache not dropped; text of 50+ characters runs a second similarity query that was not timed`.

### Rust opt-in warning in `_loader.py` — NOT wired into the memdio CLI yet
- `memdio_rs/_loader.py`: when `MEMDIO_USE_RUST` is opted in but the compiled
  extension is not installed, one warning line is printed to stderr per
  process **only when code imports `memdio_rs._loader` directly**; the
  pure-Python codec continues as before (storage format and search results
  unchanged):
  `memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed; using pure Python (the opt-in is NOT wired into memdio's codec path yet)`
  A self-check failure on an *installed* extension stays silent as before;
  without the opt-in nothing is printed. **The `memdio` CLI / REST / MCP /
  `StorageManager` code never imports the loader**, so `MEMDIO_USE_RUST=1`
  currently changes nothing on the shipped CLI and prints no Rust warning.

### First-run embedding-model download notice
- `StorageManager._get_embedder()` (`memdio/core/storage.py`) now prints one
  line to stderr just before the ~67 MB FastEmbed model is downloaded:
  `memdio: downloading embedding model (~67 MB), first run only`
  Size measured in a clean venv (fastembed 0.10.0, Task R): 5 files,
  67,179,163 bytes downloaded; FastEmbed cache on disk 67,181,387 bytes of
  regular files (18 files + 6 symlinks; `du -sb` 67,226,806 bytes), ~64.1 MiB.
  Cache detection is best-effort (`_embed_model_is_cached` mirrors fastembed's
  `models--<org>--<name>` cache layout; on any introspection error the notice
  is suppressed so warm runs stay silent). Nothing else in the search path
  changed: no warmup command, no lazy-import rework, no speed-up code — the
  cold-start measurement for v0.3.0 (`bench-results/cold-start-0.3.0.md`,
  reviewed APPROVED in `bench-results/cold-start-0.3.0-review.md`: 3.27 s cold
  incl. download, 1.56 s warm) shows the current lazy-load behaviour is fine
  as-is; those two reports are committed with this release.

### Packaging / docs
- `pyproject.toml` version → `0.3.2`; `memdio/__init__.py` `__version__`
  synced. `memdio-rs/Cargo.toml` **stays at 0.1.0** (separate maturin wheel,
  same precedent as 0.3.0).
- README: `pip install` timing (~15–30 s) and the first-semantic-search
  model download are now documented; the Rust opt-in paragraph now says
  plainly that `MEMDIO_USE_RUST` is **not wired** into the memdio codec path
  yet (the fallback warning in `_loader.py` is only reached when the loader
  is imported directly, not by the `memdio` CLI).
- Tests: opt-in stderr warning exact-line + continue and silence without
  opt-in in `tests/test_rust_loader_optin.py`; first-run notice on an empty
  cache, silent when cached in `tests/test_first_run_model_notice.py`; real
  CLI subprocess notice test and docs/warning wording guard added.

## 0.3.0 — 2026-12-22

### Rust native extension with `MEMDIO_USE_RUST` opt-in
> **Correction (2026-12-23, shipped with 0.3.2):** the `MEMDIO_USE_RUST`
> opt-in was **never wired** into memdio's CLI / REST / MCP / `StorageManager`
> codec path in 0.3.0 or 0.3.1 — no application code imports
> `memdio_rs._loader`. The loader works only when imported directly, and
> `backend()` / `using_rust()` / `fallback_reason()` report loader state
> only. `memdio encode` / `memdio decode` always use the pure-Python codec.
> The clean-venv check below imported `memdio_rs._loader` directly, not the
> `memdio` CLI. See `docs/releases/v0.3.0/correction.md`.
- Added the Rust re-implementation of memdio's core codecs (`memdio-rs/`,
  PyO3 cdylib `memdio_rs_native`): zlib, Reed-Solomon ECC, CRC32 and
  frequency encode/decode. Ports are parity-verified against the
  pure-Python reference (`memdio_rs/`), byte-identical where Python
  defines the format (CI `parity.yml` matrix: 2 OS × 4 Python × rust=0/1).
- The loader is opt-in when imported directly: `memdio_rs/_loader.py`
  activates `memdio_rs_native` only when `MEMDIO_USE_RUST` is set to
  `1`/`true`/`yes`/`on` **and** the extension loads and passes a
  round-trip codec self-check. Otherwise it uses the bundled pure-Python
  fallback (`backend()` → `python-fallback`, `fallback_reason()` reports
  why). This describes loader state only; the opt-in is **not wired** into
  the shipped memdio codec path.
- **Packaging reality (verified 2026-12-21):** the `memdio` PyPI wheel
  built from this repo is **pure-Python** (`py3-none-any`,
  `Root-Is-Purelib: true`, wheel contains no `memdio_rs_native` binary).
  The Rust extension is a **separate** `memdio_rs-*.whl` wheel built
  with `maturin build --release` from `memdio-rs/` — see `.github/workflows/
  rust.yml` / `parity.yml`. Installing `memdio` from PyPI and setting
  `MEMDIO_USE_RUST=1` without the native wheel installed still runs the
  pure-Python codec on the CLI (the loader is not imported by the CLI;
  direct loader import in a clean venv reports
  `fallback_reason()` = "No module named 'memdio_rs_native'" and its
  encode/decode round-trip is OK).

### Phase 6 / Phase 7 work
- Phase 6: stale-claims sweep and docs consolidation (D-10, D-11);
  C5 acceptance **MET** (vote v1797793091 A; review r3 APPROVED); all
  C6 streams approved.
- Phase 7 (plan `plans/phase7-plan-s40.md`, vote v1797794409 A):
  P7-1 fix5 deferred plan, P7-2 doc-drift sweeper
  (`scripts/doc_drift_sweep.py`), P7-3 user-gated-items census
  (`NEEDS_USER.md`), P7-5 scratch inventory (census/list-only); C7
  release-cut gate reviews (s44/s46/s49) and user rulings D-017…D-020.

### Fix: "database is locked" on concurrent encodes (commit `4be66d1`)
- `4be66d1` — *fix(api): guard single API instance and serialize SQLite
  access for concurrent connections*: `sqlite3.connect(..., timeout=30)`
  and `PRAGMA busy_timeout=30000` set **before** WAL init (previously
  `timeout=10` with no busy_timeout), plus `_INIT_LOCK` + per-instance
  `RLock` with rollback-on-exception in `memdio/core/storage.py`.
- Discriminating regression test: `tests/test_cli_concurrent_encode_s50.py`
  — 2000-memory pre-fill, 16 workers × 20 parallel CLI `encode` calls
  against one shared DB while a holder pins a write transaction for 12 s
  (> the pre-fix 10 s busy timeout, < the fixed 30 s one). The test fails
  on `4be66d1^` and passes on `4be66d1` (s50/s51 evidence). It is marked
  `slow` (≈160 s, needs `MEMDIO_S51_TMP` scratch dir) and CI deselects
  it (`-m "not slow"`); run it explicitly with `pytest -m slow`.

### Known issue: semantic search is slow on first use
- The ONNX embedding model (FastEmbed `TextEmbedding`) is **lazy-loaded on
  first use**: `StorageManager._get_embedder()` (`memdio/core/storage.py`,
  docstring "Lazy-load FastEmbed ONNX model — no PyTorch, 284MB RAM") imports
  and constructs the model on the *first* semantic operation, so the first
  `search`/semantic call pays the model-load cost (seconds; weights cached
  after that) while later calls reuse the loaded embedder. Pre-existing
  behaviour, documented per the s53 release-prep review — not a 0.3.0
  regression.

### Packaging / CI
- Root `pyproject.toml` version → `0.3.0`. `memdio-rs/Cargo.toml`
  **stays at 0.1.0**: the PyPI build (hatchling) never reads it, and the
  separate maturin wheel's version comes from `Cargo.toml` — precedent:
  the v0.2.0 release shipped `memdio_rs-0.1.0-*.whl` alongside
  `memdio-0.2.0-py3-none-any.whl` (`docs/releases/phase0/provenance.md`).
- pytest: registered the `slow` marker; `norecursedirs` keeps the
  committed Phase-4/5 evidence snapshot trees out of test collection
  (their duplicate-basename copies caused repo-wide collection errors).
