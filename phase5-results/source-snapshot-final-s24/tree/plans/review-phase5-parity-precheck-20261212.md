CHANGES_REQUESTED

# Review — plans/phase5-parity-precheck.md (independent, 2026-12-12)

Spot-checked 13 rows against the actual working-copy files. Python:
`memdio_rs/__init__.py`, `memdio_rs/_loader.py`, `memdio/core/encoder.py`,
`memdio/core/ecc.py`, `memdio/core/multichannel.py`,
`tests/test_rust_dsp_cross_language.py`; Rust: `memdio-rs/src/lib.rs`,
`memdio-rs/src/multichannel.rs`, `memdio-rs/src/dsp.rs`,
`memdio-rs/tests/dsp_parity_and_ecc.rs`, `memdio-rs/Cargo.lock`. No source or
artifact was changed. Only this file was written.

## Checked-rows table

| Row | Cited site | Actual (working copy) | Cite OK? | Assertion catches gap? |
|---|---|---|---|---|
| A1 header | lib.rs consts L222-224, `build_header` L262-270, `parse_header` L278-307; py `__init__.py` L42-45/196-198/200-209, `encoder.py` L9-12/106-121 | matches (parse_header L278-307 ✓, build_header L262-270 ✓) | ✓ | n/a (no gap) |
| A2 zlib | lib.rs `zlib_compress`/`zlib_decompress` L232-246; py L61-70, encoder L109 | matches (L232-246 ✓; py L61-68) | ✓ | n/a (gap #7 latent only) |
| A3 CRC32 | lib.rs `crc32` L249-259 (`!crc`, poly 0xEDB88320); py L73-75 | matches | ✓ | n/a |
| A4 RS | lib.rs `ReedSolomonECC` encode L139-147 / decode L158-196; `multichannel.rs` `Gf::encode_chunk` L121-149 / `decode_block` L165-221; `ecc.py` L6-25 | Rust + ecc.py match ✓; **fallback `__init__.py` numbers wrong** (see D1) | ✗ (fallback) | yes (gap #3) |
| A5 MEM3 | lib.rs `encode_bytes` L326-344, `decode_bytes` L350-359, `encode` L483-492, `decode` L497-500, `decode_bytes_with_header` L503-519; py L211-227/229-241/243-272/274-281/283-303 | matches (all Rust sites exact) | ✓ | yes (gap #1) |
| A6 MC3M | `multichannel.rs` `mc3m_encode` L416, `mc3m_decode` L460, `mc3m_decode_ecc` L530, `mc3m_bytes_to_slots` L595, `mc3m_slots_to_bytes` L616; py `multichannel.py` L28-31/70-95/159-176/178-184/186-207/209-288 | matches (all def sites exact) | ✓ | yes (gap #4) |
| A7 DSP | `dsp.rs` `dsp_encode_bytes` L172-211, `dsp_decode_bytes` L220; py `multichannel.py` encode L186-207 / decode L209-288 | matches | ✓ | n/a (peak-norm already aligned) |
| S6 normalization | `encoder.py` L181-183 (norm); lib.rs `encode_bytes` L326-344 (no norm); py fallback L211-227 (no norm); `dsp.rs` L197-209 (norm) | matches exactly — production normalizes, Rust+fallback do not | ✓ | yes — `==` on samples would hard-fail (gap #1) |
| S7 / N1 FFT | lib.rs `segment_fft_magnitudes` L369-389; `dsp.rs` `segment_rfft` L136 | lib.rs ✓; **dsp.rs fn is `segment_rfft_magnitudes`, not `segment_rfft`** (see D2) | ✗ (name) | yes (subset of gap #3) |
| N3 loader | `_loader.py` L24 `_USE_RUST`, L105 `using_rust`, L115 `fallback_reason` | matches | ✓ | n/a (structural) |
| N5 `_PyMC` | `test_rust_dsp_cross_language.py` L147-171 (`_prepare_data` raises `NotImplementedError`); `_framed` L260-282 raw-zlib no-RS (`payload = compressed` L278) | matches exactly | ✓ | yes (gap #5) |
| Gap #6 tolerances | `dsp_parity_and_ecc.rs` L92 `< 1e-9`, L94-95 peak≈1.0; test L338 and L471 `< 1e-6` | matches exactly | ✓ | yes (grep catches live tolerance) |
| Gap #7 zlib | `Cargo.lock` flate2 L239 → `miniz_oxide` L245 + `zlib-rs` L246; `Cargo.toml` `flate2 = "1.1.11"` | matches | ✓ | yes (golden drift surfaces backend mismatch) |

## Defects

- **D1 — A4 fallback line numbers are wrong (contradicts the header's "verified by
  reading each file").** `memdio_rs/__init__.py`: `_rs_encode` is cited L122-149 but
  actually spans L122-142; `ecc_encode` is cited L157-166 but is actually L145-159;
  `ecc_decode` is cited L169-180 but is actually L162-177. The def-site starts for
  `ecc_encode` (L145, not L157) and `ecc_decode` (L162, not L169) are shifted by 7-12
  lines. The Rust-side and `ecc.py` citations are correct; only these three fallback
  ranges are stale. The substantive gap (#3) is unaffected, but a document whose value
  proposition is accurate file:line pointers must not carry stale ranges while claiming
  they were verified.

- **D2 — N1 cites a non-existent symbol.** `dsp.rs` has `segment_rfft_magnitudes`
  (L136), not `segment_rfft`. The cited name is truncated; the function exists and does
  what the row describes, so the gap judgment is unaffected, but the symbol name is wrong.

## Substance verdict

The gap analysis is correct and well-founded. Gap #1 (MEM3 peak-normalization:
production `encoder.py` L181-183 normalizes while `lib.rs::encode_bytes` and the
fallback `_encode_bytes` do not) is real and would hard-fail the S6 sample-array `==`
assertion. Gaps #2-#7 are each correctly diagnosed and paired with assertions that would
actually catch them (verified against the live `_framed` no-RS fixture, the
`NotImplementedError` in `_PyMC._prepare_data`, the `< 1e-9`/`< 1e-6` tolerance
predicates, and the flate2→miniz_oxide/zlib-rs lockfile resolution).

## Verdict

CHANGES_REQUESTED — substance is sound; two citation defects must be fixed before the
document can be treated as line-accurate: (D1) the three A4 fallback line ranges in
`memdio_rs/__init__.py`, and (D2) the N1 symbol name `segment_rfft` →
`segment_rfft_magnitudes`. No other changes required.
