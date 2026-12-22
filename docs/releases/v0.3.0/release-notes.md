# memdio v0.3.0 — Release Notes

**Status:** release-prep complete; not yet tagged, not yet on PyPI (publishing
remains a user-only action, `NEEDS_USER.md` U3–U5).

**Date:** 2026-12-21 (cut prepared from `phase6-archive` HEAD `6a7ce02`).

## What's in 0.3.0

### Rust native extension, opt-in via `MEMDIO_USE_RUST`
- `memdio-rs/` (crate `memdio-rs`, extension module `memdio_rs_native`) ports
  the core codecs — zlib, Reed-Solomon ECC, CRC32/CRC32, frequency
  encode/decode to FLAC — with byte-parity verified against the pure-Python
  reference in CI (`parity.yml`, 2 OS × 4 Python versions × rust=0/1).
- Activation is opt-in and safety-checked: `memdio_rs/_loader.py` uses the
  native module only when `MEMDIO_USE_RUST` is truthy **and** a codec
  round-trip self-check passes; otherwise the bundled pure-Python
  `memdio_rs` package answers (API-identical). `backend()` / `using_rust()` /
  `fallback_reason()` expose which path is live.
- **The PyPI wheel does not contain the Rust extension.** Verified on this
  cut: `memdio-0.3.0-py3-none-any.whl` (hatchling) is pure-Python
  (`Root-Is-Purelib: true`, zero native binaries in the wheel). The extension
  is a **separate** `memdio_rs-*.whl` built by `maturin build --release`
  in `memdio-rs/` (see `rust.yml`), versioned from `Cargo.toml`
  (`0.1.0`) — exactly as the v0.2.0 release shipped `memdio_rs-0.1.0` wheels
  next to `memdio-0.2.0` (`docs/releases/phase0/provenance.md`).
- With `MEMDIO_USE_RUST=1` and no native wheel installed (e.g. plain
  `pip install memdio`), memdio silently falls back to pure Python —
  verified in a clean venv: `backend() → python-fallback`,
  `fallback_reason() → "No module named 'memdio_rs_native'"`, encode/decode
  round-trip OK.

### Database-locked fix (commit `4be66d1`)
- `fix(api): guard single API instance and serialize SQLite access for
  concurrent connections` — `connect(timeout=30)` + `PRAGMA busy_timeout=30000`
  before WAL init (was `timeout=10`, no pragma) plus `_INIT_LOCK`/`RLock`
  serialization with rollback-on-exception (`memdio/core/storage.py`).
- Discriminating regression: `tests/test_cli_concurrent_encode_s50.py`
  (s50→s51) — 2000-memory pre-fill, 16 workers × 20 parallel CLI encodes
  while a writer pins the DB for 12 s (> the pre-fix 10 s timeout, < the
  fixed 30 s). It fails on `4be66d1^` and passes on the fix; opt-in
  (`@pytest.mark.slow`, needs `MEMDIO_S51_TMP`), ~150 s.

### Phase 6 / Phase 7 work
- Phase 6: stale-claims sweep (D-10), docs consolidation (D-11), C5
  acceptance MET (vote v1797793091 A, review r3), all C6 streams approved.
- Phase 7 (plan s40, vote v1797794409 A): fix5 deferred plan (P7-1),
  doc-drift sweeper `scripts/doc_drift_sweep.py` (P7-2), user-gated-items
  census incl. `NEEDS_USER.md` (P7-3), scratch inventory (P7-5), C7
  release-cut gate reviews s44/s46/s49 with user rulings D-017…D-020.

### Packaging / CI hygiene
- `pyproject.toml` version → `0.3.0`; `memdio-rs/Cargo.toml` stays `0.1.0`
  (the maturin wheel's version derives from `Cargo.toml`; the PyPI wheel
  never reads it).
- pytest `slow` marker registered; CI Pytest step deselects slow tests
  (`-m "not slow"`), keeping the default CI leg ~40% faster than with the
  s50 regression inline (measured: 104 s incl. everything else vs +151 s
  for the s50 leg alone).
- `norecursedirs` excludes committed phase4/phase5 evidence snapshot trees
  from test collection (they caused repo-wide `ImportPathMismatchError`).

## Known caveats
- **Semantic search is slow on first use.** The ONNX embedding model
  (FastEmbed) is lazy-loaded on the first semantic operation
  (`StorageManager._get_embedder()` in `memdio/core/storage.py`: deferred
  `from fastembed import TextEmbedding` + model construction), so the first
  call pays the model-load cost (the docstring itself notes "Lazy-load
  FastEmbed ONNX model — no PyTorch, 284MB RAM"); subsequent calls reuse the
  cached embedder. Pre-existing behaviour, documented per the s53 review.
- README performance table rows remain single-run development numbers under
  the **UNVERIFIED** banner; verified numbers live in `phase4-results/`.
- On hosts where `python3` has no linkable `libpython`,
  `tests/test_rust_extension.py::test_cargo_build` fails at link stage
  (pre-existing environment limitation; CI wheel builds use `maturin`'s
  extension-module link which does not link libpython).
