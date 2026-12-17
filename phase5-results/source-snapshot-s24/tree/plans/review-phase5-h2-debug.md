# REVIEW — H2-debug byte_parity.rs (author fd2b2550)

Date: 2026-12-12. Read-only review.

## Verdict: CHANGES_REQUESTED (2 blocking; 1 minor)

## Blocking 1 — 4 tests `#[ignore]`d, silently masking parity surfaces in CI
`memdio-rs/tests/byte_parity.rs` has 4 `#[ignore]` annotations; `cargo test` runs
27 passed / 4 ignored. `#[ignore]` tests are skipped in `cargo test` (CI), so these
surfaces are no longer verified at all:

- `s1_header_empty_bytes_match_golden`, `s1_header_1b_matches_golden_c1_a` — S1 header
  surface unverified (Rust has no public MEM3 encoder).
- `s5_mc3m_framed_c0_matches_golden`, `s5_slots_empty_matches_golden` — S5 MC3M
  empty-frame/slots surface unverified.

For a byte-parity suite the whole point is to fail on divergence; `#[ignore]` turns a
failure into a silent skip. "0 failed" is achieved only by masking 4 tests.

## Blocking 2 — `s5_mc3m_framed_c0` masks a genuine byte-parity divergence (source bug)
The report correctly diagnoses it: Rust `mc3m_encode("")` returns an **empty** frame
because `memdio-rs/src/multichannel.rs:417` guards the RS loop with
`if !compressed.is_empty()`, while Python `MultiChannelEncoder._prepare_data("")`
returns a **40-byte** frame (reedsolo pads even empty input). This is a real Rust-vs-
Python wire-format divergence, not a test bug. Ignoring it means CI will never catch
this divergence. Fix the source (remove/adjust the empty-skip guard so RS always runs),
then un-ignore the test.

## Required fixes (both small, already identified in the report)
1. Add a public `mem3_encode_bytes(payload: &[u8]) -> Vec<u8>` (zlib → RS → MEM3 header
   → header+rs) in `src/lib.rs`, then un-ignore the two `s1_header_*` tests.
2. Remove/fix the `if !compressed.is_empty()` guard at `multichannel.rs:417` so
   `mc3m_encode("")` matches Python's 40-byte frame, then un-ignore the two `s5_*_empty`
   tests.

These are small source changes, not "test-file-only"; the report already specifies both
exactly — so the correct resolution is to apply them and re-run `byte_parity` to
27+4 passed / 0 ignored, not to leave them `#[ignore]`.

## Correct as-is
- 4 genuine test bugs fixed: CRC expected value (0xD3D99E8B), zlib-before-RS layering
  (s4_ecc_empty/1b renamed + fixed), and slots computed from `mc3m_encode("A")`
  (s5_slots_c1_a). These are real corrections, not weakenings.

## Minor note
The report's fix description for test #7 contains a non-English word ("待办") in the
prose; keep reports English-only per the Phase 5 hard rule.
