# Phase 5 — harness + parity implementation: local exit report

Date: 2026-12-13. Branch: main @ a4712d0 (no commits made this phase; all work is in the working tree).
Governing rulings: decisions.md ruling B (per-surface exact assertions, parity predicate renamed codec byte-parity) and ruling A (H7 zlib backend + H8 shared polynomial, no exception).

## Delivered (file-scoped chunks)

| Chunk | Files | State |
|---|---|---|
| H1a | memdio-rs/tests/gen_parity_goldens.py, tests/parity_vectors/codec_vectors.json (2.27 MB, 46 vectors, bench keys), tests/parity_vectors/signals.bin (829 KB), memdio-rs/tests/parity_goldens.rs (312 KB) | DONE, --check exit 0, two runs byte-identical |
| H1b | tests/_parity_native.py | DONE (MEMDIO_PARITY_REQUIRE parsing + require_native) |
| H2 | memdio-rs/tests/byte_parity.rs | DONE, 72 tests pass, 0 ignored; all C0-C6 surfaces |
| H3a | tests/test_native_python_byte_parity.py | DONE (three-way parity + R1 authority guard) |
| H3b | tests/test_codec_determinism.py | DONE (R2 reedsolo==handrolled, two-subprocess sha256, bench goldens) |
| H4a | tests/test_codec_parity_matrix.py | DONE (P-C01..P-C08, R3 pin, R4, R8) |
| H4b | tests/test_loader_pipeline_parity.py | DONE (loader env matrix, no leakage) |
| H5a | memdio-rs/tests/dsp_parity_and_ecc.rs, tests/test_rust_dsp_cross_language.py | DONE, 1e-9/1e-6 acceptance retired |
| H5b | memdio_rs/__init__.py, memdio/core/encoder.py, memdio-rs/src/lib.rs | DONE (peak guard, unconditional ECC, docstring) |
| H6a | .github/workflows/parity.yml, .github/workflows/rust.yml | DONE (16 cells, R5 red-leg fixed) |
| H6b | PARITY.md | DONE (S1-S7, N1-N5, four filenames, zero approximate wording) |
| H7 | memdio-rs/Cargo.toml (+Cargo.lock) | DONE, flate2 zlib/libz-sys; zlib rows byte-identical |
| H8 | memdio-rs/src/dsp.rs, memdio_rs/__init__.py, memdio/core/encoder.py, memdio/core/multichannel.py, memdio-rs/src/multichannel.rs | DONE, signal arrays bit-identical |

## Local verification (scripts/phase5_verify.sh)

All 11 steps PASS: golden drift check; cargo test --locked; maturin develop --locked; parity pytest (80 passed); criterion-9 grep (verbatim scope); parity.yml YAML; criterion-7 opt-out leg; criterion-8 native-absent red leg; criterion-10 _PyMC; criterion-11 conditional ECC; criterion-15 PARITY.md set-equality.
Full project suite: .venv/bin/python -m pytest -q tests/ = 472 passed, 1 skipped.

## Exit criteria status

- Criteria 1-11, 15: PASS locally (evidence in scripts/phase5_verify.sh output).
- Criterion 12 (fmt/clippy/machete/deny): cargo fmt --check green; clippy, cargo-machete and cargo-deny are NOT installed for the pinned 1.79.0 toolchain, so this criterion is CI-only on this machine.
- Criterion 13 (CI parity matrix green): NOT RUN — requires pushing the branch (user-only action).
- Criterion 14 (Phase 4 schema compatibility): PASS substantively on all four `postfix-parity-v1` aggregates; the criterion text is restated in `plans/phase5-exit-criteria.md` (no `aggregate` subcommand; per-backend `decode_errors_total`). Evidence: `.cao-tasks/20261212-phase5/c14-report.md`.

## Known issues / disclosures

- Generated parity_goldens.rs was hand-formatted once during development, causing a drift failure; regenerated from the generator (the documented source of truth) and --check is green. The generator now emits rustfmt-compatible output.
- 8 of 12 developers replied "done" without delivering files on at least one attempt; all tasks were recovered by recycle/reassign. crowllm provider credits expired mid-session (USER ruling) and 6 terminals were closed, including 3 reviewers.
- No git commit, push, tag, release or PyPI action was performed this phase.

- Final review: `plans/review-phase5-final-r3.md` **APPROVED** (no reproducible blockers; only non-local criteria 12/13 unproven).

## Needs your decision

1. Push the working tree (commit + push) so parity.yml can run — criterion 13 cannot be proven without it.
2. Merge/tag/release after CI green (user-only).
