# FINAL Phase 5 review

Date: 2026-12-13. Read-only. `bash scripts/phase5_verify.sh` run, summary pasted below.

## Verify-script summary (real output)
```
  PASS  1. golden-generator drift check
  PASS  2. cargo test --locked (memdio-rs)
  PASS  3. maturin develop --locked (rebuild native wheel)
  PASS  4. parity pytest (5 files, MEMDIO_PARITY_REQUIRE=1)   → 80 passed
  FAIL  5. exit-criterion-9 tolerance grep gate (exit 1)
  RESULT: FAIL (first failure: 5. exit-criterion-9 tolerance grep gate)
```
Step 5 fails on `tests/test_rust_dsp_cross_language.py:237`:
`p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0` — the parabolic-
interpolation **divide-by-zero guard** (a computation guard, not an acceptance
tolerance).

## Verdict: CHANGES_REQUESTED (1 blocking)

## Blocking 1 — verify script step 5 false-fails on the allowlisted divide guard
The script's step-5 grep scope is
`test_native_python_byte_parity.py test_codec_determinism.py test_codec_parity_matrix.py
test_loader_pipeline_parity.py test_rust_dsp_cross_language.py byte_parity.rs`.
Exit criterion 9's authoritative scope is
`tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
memdio-rs/tests/byte_parity.rs` — which does **not** include
`test_rust_dsp_cross_language.py` (its name lacks "parity"). The script's step 5 is
therefore stricter than the criterion and matches the allowlisted `1e-10` divide guard,
so `bash scripts/phase5_verify.sh` does not complete cleanly even though the criterion
is satisfiable.
Fix (one line): drop `test_rust_dsp_cross_language.py` from step 5's grep list (align
with criterion 9), or allowlist the `abs(denom) > 1e-10` divide guard.

## Verified satisfiable (everything else)
- **(a) locally-provable criteria**: step 1 golden `--check` OK; step 2 `cargo test
  --locked` green (byte_parity 72/0/0); step 3 maturin OK; step 4 pytest **80 passed**
  (native 11 + determinism 4 + matrix 12 + loader 11 + cross-language 42). Step 5's
  false-fail is the script bug, not a criterion failure.
- **(b) zero tolerance**: authoritative criterion-9 grep exits 1 (clean) on the correct
  scope; the only `1e-[0-9]` anywhere is the allowlisted divide guard, which the exit
  criteria correctly exclude.
- **(c) H7/H8 real**: `flate2 = { default-features = false, features = ["zlib"] }`
  (libz-sys) in Cargo.toml; `_sincos_poly` in encoder.py (4 refs) and `poly_sin/poly_cos`
  in dsp.rs (6 refs) — the shared polynomial.
- **(d) 16-cell workflow**: `os × python 3.11–3.14 × rust ["0","1"]`, `MEMDIO_PARITY_REQUIRE=1`,
  R5 red-leg `pip install pytest` + `set +e`/`rc=$?`/`test "$rc" -ne 0` present.
- **(e) unproven = CI-evidence only**: S8 (red-leg CI), S10 `_PyMC`, S11
  `except ImportError`, S12 fmt/clippy/machete/deny, S13 CI-green, S14 aggregate fixture,
  S15 PARITY.md set-equality, S16 manual review — none needs to block a local verdict.

## Required change
Fix `scripts/phase5_verify.sh` step 5 to match criterion-9's file scope; re-run to a
clean `PASS` on all 6 steps. No test/source/golden/workflow changes are needed.
