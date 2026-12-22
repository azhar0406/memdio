# Phase 5 FINAL re-review, round 3

Date: 2026-12-13. Corrected from round-2 CHANGES_REQUESTED.

## Correction: the E0282 was a stale/corrupt build artifact, not the file
- `byte_parity.rs` L562 is `let signal = encode_bytes(framed);` → `Vec<f64>`, so
  `sample.to_le_bytes()` at L565 is unambiguous. The current file is correct.
- `cargo clean -p memdio-rs` ("Removed 318 files, 111.3 MiB") cleared the corrupt
  `target/debug/deps/libmemdio_rs_native.rlib`; the round-2 E0282/corrupt-metadata
  errors were a stale rlib, exactly as the supervisor stated.
- After the clean, `cargo test --locked` (whole workspace) compiles and passes
  (29 + 72 + 5 + 8 + 1 test bins), and `cargo test --locked --test byte_parity`
  = 72 passed / 0 / 0.

## Verify script end-to-end — 11 steps, all PASS (re-run this round)
```
PASS  1.  golden-generator drift check
PASS  2.  cargo test --locked (memdio-rs)
PASS  3.  maturin develop --locked (rebuild native wheel)
PASS  4.  parity pytest (5 files, MEMDIO_PARITY_REQUIRE=1)
PASS  5.  criterion-9 zero-tolerance grep gate (verbatim scope)
PASS  6.  parity.yml YAML parse
PASS  7.  criterion-7 opt-out leg (MEMDIO_USE_RUST=0)
PASS  8.  criterion-8 red leg (scratch venv, native absent -> nonzero)
PASS  10. criterion-10 no _PyMC framing authority
PASS  11. criterion-11 no conditional ECC path
PASS  15. criterion-15 PARITY.md set-equality + wording
RESULT: PASS (all steps green)
```

## Verdict: APPROVED

- gate-fix4 changes (steps 10/11 robust print-on-failure; step 15 `test_*parity*`
  scoping; PARITY.md §4 `test_parity_native_locator.py` entry) are correct.
- No real, reproducible blockers remain locally. The only unproven criteria are the
  non-local ones: 12 (clippy/machete/deny not installed for the pinned 1.79.0 toolchain)
  and 13 (CI needs a push).

## Note — criterion 14 is being restated (per c14-report)
Acknowledged: exit-criterion 14 is being restated (no `run_repeats.py aggregate`
subcommand; per-backend `decode_errors_total`). My round-2 "provable via the mac2
fixture's aggregate path" framing is superseded by that restatement; the fixture's
accuracy fields (`accuracy.python.status="PASS"`, `rust.status="PASS"`,
`wrong_fraction_max=0.0`, `decode_errors_total=0`, `known_divergences=[]`) remain the
verifiable data regardless of the final command shape.
