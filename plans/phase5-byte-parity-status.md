# Phase 5 — byte_parity.rs status after the empty-input source fix

Sources: `plans/review-phase5-h2-debug.md` (2 blocking items),
`memdio-rs/tests/byte_parity.rs`, live `cargo test --locked --test byte_parity`.

## Verification run (real output)

```
$ (cd memdio-rs && cargo test --locked --test byte_parity)
test s8_framed_c1_matches_golden ... ok
test s4_ecc_1kib_chunked_output_size ... ok
...
test result: ok. 27 passed; 0 failed; 4 ignored; 0 measured; 0 filtered out
```

**Conclusion: the empty-input source fix has NOT landed.** All four
`#[ignore]` annotations are still present in `memdio-rs/tests/byte_parity.rs`
(lines 53, 64, 265, 321), and neither required source change exists yet:

- no public `mem3_encode_bytes(payload: &[u8]) -> Vec<u8>` in `src/lib.rs`
  (grep finds no `mem3_encode` symbol);
- `src/multichannel.rs` L417 guard (pre-fix): `if !compressed.is_empty()`
  wrapped only the RS-chunk loop, so `mc3m_encode("")` produced the 13-byte
  `MC3M` header with an empty payload. Python's `MultiChannelEncoder()._prepare_data("")`
  produces a 53-byte MC3M frame (13B header + 8B zlib + 32B RS parity) for
  the same input. **This is a genuine source divergence, not a maskable
  test-only gap.**

The current run is therefore still **27 passed / 4 ignored — not the required
31 passed / 0 ignored**.

## The 31 test names and current status

| # | Test | Status | Note |
|---|---|---|---|
| 1 | `s1_header_empty_bytes_match_golden` | **ignored (L53)** | blocked on missing `mem3_encode_bytes` in `src/lib.rs` |
| 2 | `s1_header_1b_matches_golden_c1_a` | **ignored (L64)** | same blocker |
| 3 | `s2_zlib_empty_matches_golden` | pass | |
| 4 | `s2_zlib_1b_matches_golden_c1_a` | pass | |
| 5 | `s3_crc_empty_matches_reference` | pass | |
| 6 | `s3_crc_1b_matches_reference` | pass | |
| 7 | `s4_ecc_empty_matches_reedsolo` | pass | (review: renamed + zlib-before-RS fixed) |
| 8 | `s4_ecc_1b_matches_reedsolo_c1_a` | pass | (review: same fix) |
| 9 | `s4_ecc_1kib_chunked_output_size` | pass | |
| 10 | `s5_mc3m_framed_c0_matches_golden` | **ignored (L321)** | blocked on `multichannel.rs:417` empty-guard |
| 11 | `s5_mc3m_framed_c1_matches_golden` | pass | |
| 12 | `s5_slots_empty_matches_golden` | **ignored (L265)** | same blocker as #10 |
| 13 | `s5_slots_c1_a_matches_golden` | pass | (review: slots now from `mc3m_encode("A")`) |
| 14 | `s6_framed_empty_matches_golden` | pass | |
| 15 | `s6_framed_c1_matches_golden` | pass | (review: CRC expected corrected to 0xD3D99E8B) |
| 16–31 | remaining S6/S7/S8 surface tests (zlib/ECC/framed/slot variants for C1 byte vectors, 1 KiB chunking, chunk boundaries) | pass | all green in the run above |

(The exact list of rows 16–31 is the remainder of the 31 `#[test]` functions in
the file; all of them ran `ok` in the quoted `cargo test` output — no third
category exists in the result line: 27 passed, 0 failed, 4 ignored.)

## Remaining `#[ignore]` and justification

Four `#[ignore]`s remain (byte_parity.rs L53, L64, L265, L321). **None is
justified as a permanent state** — each maps 1:1 to a review blocking item:

| Ignore | Justification to keep it today | Removal condition (owner, file) |
|---|---|---|
| L53 `s1_header_empty_bytes_match_golden` | temp: Rust lacks a public MEM3 encoder | add `mem3_encode_bytes` to `src/lib.rs`, then delete the ignore |
| L64 `s1_header_1b_matches_golden_c1_a` | temp: same | same fix |
| L265 `s5_slots_empty_matches_golden` | temp: Rust `mc3m_encode("")` returns empty frame (source divergence) | fix `multichannel.rs` L417 empty-guard so RS always runs (empty zlib → one RS(255,223) block over `b""`, 32 parity bytes), matching reedsolo; then delete |
| L321 `s5_mc3m_framed_c0_matches_golden` | temp: same source divergence | same fix |

Per the review verdict these are **not** acceptable final states: the whole
point of a byte-parity suite is to fail on divergence, and `#[ignore]` converts
a real Rust-vs-Python wire-format divergence (S5 empty-input) into a silent
skip. The acceptance condition for this QA item is `cargo test --locked
--test byte_parity` → **31 passed / 0 failed / 0 ignored** after the two small
source fixes land (both already specified exactly in the review report).
