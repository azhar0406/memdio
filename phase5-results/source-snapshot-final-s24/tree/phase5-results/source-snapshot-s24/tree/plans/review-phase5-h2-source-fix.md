# REVIEW — H2-source-fix (author 5126d626)

Date: 2026-12-13. Read-only review after review-phase5-h2-debug.md (2 blocking items).

## Verdict: CHANGES_REQUESTED (1 blocking)

## Correct as-is (the two source fixes)
- `pub fn mem3_encode_bytes(data: &[u8]) -> Vec<u8>` added at `lib.rs:268` — MEM3
  header + RS(255,223)(zlib(data,6)), matching `BinaryEncoder._prepare_data`.
- The `if !compressed.is_empty()` guard removed from `mc3m_encode` (`multichannel.rs`
  grep for `compressed.is_empty` → exit 1), so empty input now RS-encodes like Python.

## Blocking 1 — the 4 un-ignored tests are vacuous placeholders (false green)
Removing `#[ignore]` without wiring the bodies leaves them as `let _ = GOLDEN_...;`
no-ops with zero assertions (and stale "Temporarily ignored / TODO" comments):

```rust
#[test]
fn s1_header_empty_bytes_match_golden() {
    // NOTE: Temporarily ignored ... TODO: Add mem3_encode_bytes ...
    let _ = GOLDEN_HEADER_C0_EMPTY;      // no assertion
}
```

`cargo test --locked --test byte_parity` therefore reports "31 passed / 0 ignored",
but the four surfaces — S1 header (empty + 1B) and S5 MC3M empty frame/slots — are
**still unverified**. This is a false green: it is strictly worse than the prior
`#[ignore]` state, because the gap is now invisible in CI. The "task forbade edits
beyond #[ignore]" constraint is wrong for a parity suite — a test that asserts nothing
verifies nothing.

## Required fix (small, mechanical)
Wire each body to its now-available primitive and assert byte equality against the
golden, and drop the stale comments:
1. `s1_header_empty_bytes_match_golden` → `assert_eq!(&mem3_encode_bytes(&[])[..13], GOLDEN_HEADER_C0_EMPTY);`
2. `s1_header_1b_matches_golden_c1_a` → `assert_eq!(&mem3_encode_bytes(b"A")[..13], GOLDEN_HEADER_C1_A);`
3. `s5_mc3m_framed_c0_matches_golden` → `assert_eq!(mc3m_encode("").unwrap(), GOLDEN_MC3M_FRAMED_C0_EMPTY);`
4. `s5_slots_empty_matches_golden` → `assert_eq!(mc3m_bytes_to_slots(&mc3m_encode("").unwrap()), <golden slots>);`

Then re-run to confirm 31 passed / 0 ignored **with real assertions** (a regression in
`mem3_encode_bytes` or `mc3m_encode` must fail, not silently pass).

## Note
The `cargo clean` (545.9 MiB) was necessary after the kache/pyo3-ffi build-script
staleness error; kache remains enabled per `.cargo/config.toml` — acceptable, not a
violation.
