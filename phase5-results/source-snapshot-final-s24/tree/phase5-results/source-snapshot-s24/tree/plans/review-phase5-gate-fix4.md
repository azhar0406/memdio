# REVIEW — gate-fix4 (author 7c53e6f9)

Date: 2026-12-13. Read-only.

## Verdict: CHANGES_REQUESTED (1 blocking, but not gate-fix4's own changes)

## Correct — the gate-fix4 changes themselves
- Steps 10/11 rewritten to `if grep … | grep -q .; then echo '<FORBIDDEN…>'; grep …;
  exit 1; fi` — prints the matched lines on failure (no longer a silent pass).
- Step 15 set-equality scoped to `tests/test_*parity*.py`-shaped names (legitimate
  non-parity mentions like `test_codec_determinism.py` are excluded from the equality).
- `PARITY.md` §4 gained `tests/test_parity_native_locator.py` (L153) so the contract holds.
- `bash -n scripts/phase5_verify.sh` → SYNTAX_OK.

## Blocking 1 — the report's "all 11 PASS" is not reproducible (concurrent regression)
Re-running `bash scripts/phase5_verify.sh` fails at step 2:
```
error: corrupt metadata encountered in …/libmemdio_rs_native.rlib
error[E0282]: type annotations needed --> tests/byte_parity.rs:565:35
          actual.extend_from_slice(&sample.to_le_bytes());
```
`memdio-rs/tests/byte_parity.rs` is now 710 lines (mtime 00:20:41) — restructured *again*
by a concurrent worker after the H2-wire 72-passing version (456 lines). L565's
`sample.to_le_bytes()` no longer infers `sample`'s type, and a stale `rlib` is corrupt.
This is **not** caused by gate-fix4 (which touched only `scripts/phase5_verify.sh` and
`PARITY.md`), but it means the full local verification is no longer green and the
report's summary ("all steps green") is stale.

## Required action
- Fix `byte_parity.rs:565` type inference (annotate `sample: f64`, or ensure
  `encode_bytes` returns a concrete `Vec<f64>`), and `cargo clean` the corrupt rlib,
  then re-run to a genuine 11-step PASS.

## Non-blocking note
The gate-fix4 step-10/11/15 edits are exactly the fix requested in the FINAL r2 review
(the print-on-failure + PARITY.md locator entry); only the "all green" outcome is
currently falsified by the concurrent byte_parity.rs regression.
