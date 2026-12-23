# Changelog

All notable changes to memdio are documented here.

## Unreleased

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
  distance) are unchanged. No version bump (stays 0.3.1).

## 0.3.1 — 2026-12-22 (patch: clearer fallback / first-run UX; no speed-up code)

### Rust opt-in: no longer silent when the extension is missing
- `memdio_rs/_loader.py`: when `MEMDIO_USE_RUST` is opted in but the compiled
  extension is not installed, one warning line is printed to stderr per
  process and the pure-Python codec continues as before (storage format and
  search results unchanged):
  `memdio: MEMDIO_USE_RUST=1 but the Rust extension is not installed; using pure Python`
  A self-check failure on an *installed* extension stays silent as before;
  without the opt-in nothing is printed.

### First-run embedding-model download notice
- `StorageManager._get_embedder()` (`memdio/core/storage.py`) now prints one
  line to stderr just before the ~65 MB FastEmbed model is downloaded:
  `memdio: downloading embedding model (~65 MB), first run only`
  Cache detection is best-effort (`_embed_model_is_cached` mirrors fastembed's
  `models--<org>--<name>` cache layout; on any introspection error the notice
  is suppressed so warm runs stay silent). Nothing else in the search path
  changed: no warmup command, no lazy-import rework, no speed-up code — the
  cold-start measurement for v0.3.0 (`bench-results/cold-start-0.3.0.md`,
  reviewed APPROVED in `bench-results/cold-start-0.3.0-review.md`: 3.27 s cold
  incl. download, 1.56 s warm) shows the current lazy-load behaviour is fine
  as-is; those two reports are committed with this release.

### Packaging / docs
- `pyproject.toml` version → `0.3.1`; `memdio/__init__.py` `__version__`
  synced (stale at 0.1.0 since the project rename — nothing read it, but a
  wrong version attribute is a bug waiting to happen). `memdio-rs/Cargo.toml`
  **stays at 0.1.0** (separate maturin wheel, same precedent as 0.3.0).
- README: `pip install` timing (~15–30 s) and the first-semantic-search
  model download are now documented; the fallback wording updated (it is no
  longer silent under `MEMDIO_USE_RUST=1`).
- Tests: +2 (opt-in stderr warning exact-line + continue; silence without
  opt-in) in `tests/test_rust_loader_optin.py`, +2 (first-run notice on an
  empty cache, silent when cached) in `tests/test_first_run_model_notice.py`.

## 0.3.0 — 2026-12-21 (release prep; not yet published to PyPI)

### Rust native extension with `MEMDIO_USE_RUST` opt-in
- Added the Rust re-implementation of memdio's core codecs (`memdio-rs/`,
  PyO3 cdylib `memdio_rs_native`): zlib, Reed-Solomon ECC, CRC32 and
  frequency encode/decode. Ports are parity-verified against the
  pure-Python reference (`memdio_rs/`), byte-identical where Python
  defines the format (CI `parity.yml` matrix: 2 OS × 4 Python × rust=0/1).
- The extension is opt-in: `memdio_rs/_loader.py` activates
  `memdio_rs_native` only when `MEMDIO_USE_RUST` is set to
  `1`/`true`/`yes`/`on` **and** the extension loads and passes a
  round-trip codec self-check. Otherwise memdio silently uses the
  bundled pure-Python fallback (`backend()` → `python-fallback`,
  `fallback_reason()` reports why).
- **Packaging reality (verified 2026-12-21):** the `memdio` PyPI wheel
  built from this repo is **pure-Python** (`py3-none-any`,
  `Root-Is-Purelib: true`, wheel contains no `memdio_rs_native` binary).
  The Rust extension is a **separate** `memdio_rs-*.whl` wheel built
  with `maturin build --release` from `memdio-rs/` — see `.github/workflows/
  rust.yml` / `parity.yml`. Installing `memdio` from PyPI and setting
  `MEMDIO_USE_RUST=1` without the native wheel installed simply falls
  back to the pure-Python codec (verified in a clean venv:
  `fallback_reason()` = "No module named 'memdio_rs_native'", encode/
  decode round-trip OK).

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
