# Review r2 — plans/phase5-harness-chunks.md (2026-12-12)

Re-review after review-phase5-harness-chunks-20261212.md (verdict CHANGES_REQUESTED, D1 + D2 + one minor).
Every earlier finding is now applied; re-verified against the working copy. Cross-checked against
plans/phase5-parity-test-matrix.md (rows 1–21, S1–S7/N1–N5, codes B/R/G/S/D).

## D1 — H5 decode `except ImportError` citation — FIXED
Plan now cites decode skips at `L149–158` with skips at L116 and L156. Verified in
`memdio/core/encoder.py`: encode `except ImportError` at L116 (inside cited L111–116), decode
`try:` L150 → `except ImportError` at L156 (inside cited L149–158). PASS.

## D2 — H6 PARITY.md set-equality glob drops `test_codec_determinism.py` — FIXED
H6's proving test now names the four parity-test modules explicitly:
`test_native_python_byte_parity.py`, `test_codec_determinism.py`,
`test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py` — the determinism file can no
longer be silently dropped by the `tests/test_*parity*.py` glob. PASS.

## Minor — rust.yml matrix line citation — FIXED
Previously cited as "L64–65" while actual was L63/L64; plan cites L64–65 and
`.github/workflows/rust.yml` confirms `os:` at L64, `python-version:` at L65. Substance
(matrix untouched) unchanged. PASS.

## Other spot-checks (all PASS)
- H1: locator mirrors `tests/test_rust_dsp_cross_language.py` L105–145 (present; `rust` fixture
  at L105) ✓; `--check` drift gate + wheel-less venv hard-fail writable ✓; create targets absent ✓.
- H2: `memdio-rs/tests/byte_parity.rs` absent ✓; no `Cargo.toml` change ✓.
- H3: three-way parity over C0–C6; `ecc_encode` `memdio_rs/__init__.py` L145, reedsolo
  `memdio/core/ecc.py`; `ecc_encode(300)==364` correct ✓.
- H4: R8 vs `memdio/core/multichannel.py` `_prepare_data` (L70) ✓; RS 1/8/16 correctable,
  17 reject ✓.
- H5: 1e-9 at `dsp_parity_and_ecc.rs` L92/L95 ✓; 1e-6 at `test_rust_dsp_cross_language.py`
  L338/L471 ✓; `_encode_bytes` peak-normalization guard ✓; `lib.rs` L79 docstring ✓.
- H6: parity.yml absent ✓; R5 red-leg step present ✓.

## File-disjointness
No chunk shares a file with another: H1 (generator/locator), H2 (byte_parity.rs), H3 (two
parity/determinism test files), H4 (matrix + loader test files), H5 (five single-locus edits:
dsp_parity_and_ecc.rs, test_rust_dsp_cross_language.py, memdio_rs/__init__.py,
memdio/core/encoder.py, memdio-rs/src/lib.rs), H6 (parity.yml + rust.yml + PARITY.md). The only
cross-chunk coupling is the intended H1-goldens data dependency. No chunk touches
`docs/releases/phase0/*` or `memdio-rs/Cargo.toml`; none targets Agent37 / Mac Mini.

## Verdict
**APPROVED** — all prior review items applied; every chunk lists files/tests/acceptance;
no cross-chunk file ownership conflicts.
