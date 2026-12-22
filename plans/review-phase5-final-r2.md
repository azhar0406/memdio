# Phase 5 FINAL re-review (r2)

Date: 2026-12-13. Re-ran `bash scripts/phase5_verify.sh` myself.

## Verify script — all 11 steps PASS (pasted)
```
PASS  1.  golden-generator drift check
PASS  2.  cargo test --locked (memdio-rs)
PASS  3.  maturin develop --locked (rebuild native wheel)
PASS  4.  parity pytest (5 files, MEMDIO_PARITY_REQUIRE=1)   → 80 passed
PASS  5.  criterion-9 zero-tolerance grep gate (verbatim scope)
PASS  6.  parity.yml YAML parse
PASS  7.  criterion-7 opt-out leg (MEMDIO_USE_RUST=0)
PASS  8.  criterion-8 red leg (scratch venv, native absent -> nonzero)
PASS  10. criterion-10 no _PyMC framing authority
PASS  11. criterion-11 no conditional ECC path
PASS  15. criterion-15 PARITY.md set-equality + wording
RESULT: PASS (all steps green)
```
Prior blocking item (step-5 false-fail on the `1e-10` divide guard) is fixed.

## Verdict: APPROVED

## (a) criterion-9 scope matches exit-criteria L13 — YES (verbatim)
Script step 5 now greps exactly
`tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`,
matching `plans/phase5-exit-criteria.md` L13 (criterion 9) word-for-word; the
`test_rust_dsp_cross_language.py` DSP file is out of scope per the supervisor note, so
its `abs(denom) > 1e-10` divide guard no longer triggers a false fail.

## (b) no step is a no-op — YES, with one cosmetic gap
- Steps 10/11 use `if grep … | grep -q .; then echo '<FORBIDDEN…>'; grep …; exit 1; fi`,
  so a violation **prints the offending lines** and fails.
- Step 5 uses `test -z "$(grep … || true)"` — it **correctly detects** (fails when grep
  finds a match), but the `$()` swallows the match so it does not echo which line
  violated. Not a no-op (it fails correctly); purely a diagnostic-print difference.
  Non-blocking.

## (c) H7/H8 still real — YES
`Cargo.toml`: `flate2 = { default-features = false, features = ["zlib"] }` (libz-sys).
`encoder.py` uses `_sincos_poly` (4 refs); `dsp.rs` has `poly_sin`/`poly_cos`. Verified.

## (d) only-unproven criteria
- **12 (Rust fmt/clippy/machete/deny)** — NOT locally provable: `cargo-clippy` is not
  installed for the pinned `1.79.0` toolchain ("'cargo-clippy' is not installed for the
  toolchain '1.79.0-aarch64-apple-darwin'"), and `cargo machete` / `cargo deny` report
  "no such command". Confirmed.
- **13 (CI matrix green)** — needs a push/CI run; not local.
- **14 (Phase 4 schema fixture)** — **provable with the repo fixture.** The frozen
  `phase4-results/mac2/results/long/postfix-parity-mac.json` carries the required fields:
  `accuracy.python.status = "PASS"`, `accuracy.rust.status = "PASS"`,
  `wrong_fraction_max = 0.0`, `decode_errors_total = 0`, `known_divergences = []`.
  The criterion's own note still requires recording the concrete aggregate command
  (`run_repeats.py aggregate …` + fixture path) in Phase 5 evidence — that recording is
  the remaining action, not a fixture gap.

## Non-blocking note
Step 5's negative grep fails correctly but does not echo the offending line (steps 10/11
do). Align it to the `if grep …; then echo …; exit 1; fi` pattern for consistency.
