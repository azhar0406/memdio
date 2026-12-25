# Changelog

All notable changes to memdio are documented here.

## Unreleased

- CLI fast exit: `memdio` commands now close their SQLite connection, flush stdout/stderr and exit via `os._exit` with the same exit code (s67 proposal #6); output order, exit codes, committed rows and WAL consistency are unchanged. The server commands `memdio mcp` and `memdio serve` intentionally opt out of fast exit and keep normal interpreter teardown (their SQLite connections are owned by `memdio/mcp/server.py` / `memdio/api/server.py`; guarded by `tests/test_cli_fast_exit_ak_s70.py`).
- `memdio/core/storage.py`: the first-run WAL-mode conversion in `StorageManager.__init__` is now retried for up to 30 s while a competing process holds the database. SQLite reports "database is locked" *immediately* for the journal-mode switch (busy_timeout is not honoured there), so several CLI commands creating the same fresh store at once used to fail with rc=1 `Error encoding memory: database is locked` — the root cause of the flaky `test_concurrent_cli_encodes_fast_exit` CI failure (s74). Behaviour for existing (already-WAL) databases is unchanged.
- `memdio/core/storage.py`: `_embed_model_is_cached` stays silent (returns `True`) when the FastEmbed model-registry lookup raises or finds no match, instead of falling back to `repo_id = model_name` which printed the `~67 MB` download notice on every run.
- `memdio/core/storage.py`: semantic scans now read a narrow additive `vec_side(rowid, embedding)` side table instead of the fat `memories` table (s77). s75 measured the scan cost as per-byte with the flac blobs dominating (3,284-row production store: 61 ms warm / 298 ms cold for the relation-scan window), while scanning only `(rowid, embedding)` and joining back by rowid gives byte-identical results — the same store drops to 2.3 ms warm / 4.3 ms cold (~26×/69×; `memdio encode` of a short text −44 ms warm / −245 ms cold median, clean re-run; the first, load-polluted run showed −175/−300). The table is created + registered on open (additive schema; `memories` keeps its embedding column unchanged and older memdio still reads the store); missing side rows are backfilled idempotently in resumable 500-row batch transactions on every open with a `vec_side` marker in `memdio_meta`; `store()` writes the side row in the SAME transaction as the main row and `delete()` removes it; superseded/re-embedded rows stay in sync; and every vector scan falls back to the old main-table scan whenever the side table is missing or incomplete, so results are always correct. `encoder_version` stays 3. Migration + rollback note: `docs/history/vec-side-table-migration.md`; measurements and evidence: `plans/work-vec-side-table-at-s77.md`.
- `memdio/core/storage.py`: relation + contradiction detection now share ONE `vector_full_scan` (identical relations, supersede flags and ids; s67 #4), and `store()` overlaps the embedding-model load on a background thread joined before embedding, falling back to the old synchronous order on any failure (s67 #2); details and timings in `plans/work-encode-fast-aj-s69.md`.
- `memdio/core/storage.py`: removed the s67 #2 background embedding-model load after an interleaved idle-machine A/B showed no wall-clock benefit on short or long texts (`plans/work-encode-remeasure-al-s71.md`); the model again loads synchronously in `_get_embedder()` and the single shared relation scan of s67 #4 is unchanged.
- CI: `.github/workflows/native-wheels.yml` (s73) is a build-only wheel producer for the `memdio_rs` native extension: it runs only on `v*` release tags and `workflow_dispatch`, builds Linux x86_64 manylinux_2_28 wheels (pinned pip maturin 1.17.0, zig 0.17.1 linker, no Docker) and macOS arm64 wheels for Python 3.11-3.14 on the pinned Rust 1.92.0 toolchain, smoke-tests each wheel (import + encode/decode round trip) and uploads them as workflow artifacts (7-day retention). Nothing is published to PyPI by this workflow; the PyPI `memdio` wheel stays pure-Python.

### Rust opt-in wired into the MC3M codec path (signal encode/decode only)
- `memdio/core/multichannel.py` + `memdio_rs/_loader.py`: `MEMDIO_USE_RUST`
  (any of `1`/`true`/`yes`/`on`, read once at import) now selects the native
  Rust MC3M codec for text<->signal encode/decode when the `memdio_rs_native`
  extension is installed and passes the round-trip self-checks in the loader
  (legacy MEM3 pair plus the MC3M pair, ASCII + unicode samples). This covers
  `memdio encode`/`decode`, `StorageManager`, the REST API and the MCP server,
  which all go through `MultiChannelEncoder`. FLAC/soundfile writing, the
  MC3M v3 framing and the SQLite schema are unchanged; `encoder_version`
  stays 3. Without the extension the CLI prints exactly one line
  (`memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed; using pure Python`)
  — the stale "(the opt-in is NOT wired into memdio's codec path yet)"
  suffix was dropped because the opt-in **is** wired now; a self-check
  failure on an installed extension still falls back silently. The default
  (variable unset) is unchanged: pure Python, `memdio_rs*` never imported,
  no warnings. The native wheel is still **not on PyPI** — build it from
  source (`maturin build --release` in `memdio-rs/`, README has the
  commands); the opt-in does nothing without it. Tests:
  `tests/test_rust_mc3m_wiring_s66.py` (loader selector + opt-in spellings,
  CLI fallback warning, golden-fixture native read/write parity, CLI
  byte-parity with cross-decode both ways) and the rewritten
  `tests/test_docs_optin_wired.py`; details and timings in
  `plans/work-rust-p2a-wiring-s66.md`.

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
