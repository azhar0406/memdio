# Phase 5 — Rust/Python Parity Precheck (read-only)

**Task:** for each Rust-side parity item the Phase 5 harness claims to cover, locate the
Python reference and the *current* Rust binding, and state the assertion a Phase 5 parity
test must make to be meaningful. No source was changed. Line numbers are from the working
copy as it exists today (verified by reading each file), not from the plan's citations.

Legend: `B` = byte-equal (`==`), `R` = byte-exact recovery (four legs), `S` = structural
(accept/reject agree), `D` = determinism, `G` = golden. `—` = n/a.

## 1. Format-authority register (plan §1.1)

| Item | Python ref (file:line) | Rust ref (file:line) | Gap? |
|---|---|---|---|
| A1 HEADER_MAGIC/VERSION/SIZE, build/parse header | `memdio_rs/__init__.py` L42-45, L196-198, L200-209; prod `memdio/core/encoder.py` L9-12, L106-121 | `lib.rs` L222-224 consts, `build_header` L262-270, `parse_header` L278-307 | no |
| A2 zlib compress/decompress, level 6 | `memdio_rs/__init__.py` L61-70; prod `encoder.py` L109 | `lib.rs` `zlib_compress`/`zlib_decompress` L232-246 | no |
| A3 CRC32 IEEE-802.3 | `memdio_rs/__init__.py` L73-75; `encoder.py` L119, L143 | `lib.rs` `crc32` L249-259 (`!crc` = IEEE poly 0xEDB88320) | no |
| A4 RS(255,223) encode/decode | fallback `memdio_rs/__init__.py` `_rs_encode` L122-142, `ecc_encode` L145-159, `ecc_decode` L162-177; prod `memdio/core/ecc.py` L6-25 (`reedsolo.RSCodec(32)`) | `lib.rs` `ReedSolomonECC` encode L139-147 / decode L158-196; `multichannel.rs` `Gf::encode_chunk` L121-149, `decode_block` L165-221 | **y** (see #3) |
| A5 MEM3 encode/decode + encode_bytes/decode_bytes | fallback `memdio_rs/__init__.py` `_encode_bytes` L211-227, `_decode_bytes` L230-240, `_decode_freq_hz` L243-269, `encode` L274-281, `decode` L283-303; prod `encoder.py` L106-121/L166-222 | `lib.rs` `encode_bytes` L326-344, `decode_bytes` L350-359, `encode` L483-492, `decode` L497-500, `decode_bytes_with_header` L503-519 | **y** (see #1) |
| A6 MC3M encode/decode/bytes-slots | `memdio/core/multichannel.py` L28-31, L70-95, L159-176, L178-184, L186-207, L209-288 | `multichannel.rs` `mc3m_encode` L416-438, `mc3m_decode` L460-517, `mc3m_decode_ecc` L530-591, `mc3m_bytes_to_slots` L595-612, `mc3m_slots_to_bytes` L616-630 | **y** (see #4) |
| A7 DSP encode/decode (MC3M tones) | `memdio/core/multichannel.py` `encode` L186-207, `decode` L209-288 | `dsp.rs` `dsp_encode_bytes` L172-211, `dsp_decode_bytes` L220-... | no (see #1 for MC3M peak-norm) |
| B0 bench golden ordering/seed | `memdio-rs/bench/run_repeats.py` derive_seed L171-173, shuffle_cells L179-192, codec_order L160-163 | — (no Rust symbol; Rust consumes the seed) | n/a (golden, not codec) |

## 2. Byte-identical surfaces (plan §1.2, asserted `==`)

| # | Surface | Python authority | Rust site | Assertion Phase 5 must make | Gap? |
|---|---|---|---|---|---|
| S1 | MEM3 header `<4sBII` LE | `memdio_rs/__init__.py` L196-209; `encoder.py` L106-121 | `lib.rs` L262-307 | `encode_bytes(header)==memdio_rs _build_header` and `parse_header` rejects bad magic/version/short (S) | no |
| S2 | zlib level-6 stream | `memdio_rs/__init__.py` L61-63; `encoder.py` L109 | `lib.rs` L232-237 | `zlib_compress(b)==zlib.compress(b,6)` byte-equal across hosts | **y** (latent #7) |
| S3 | CRC32 | `memdio_rs/__init__.py` L73-75 | `lib.rs` L249-259 | `crc32(b)==zlib.crc32(b)&0xFFFFFFFF` | no |
| S4 | RS(255,223) systematic, chunk 223, no pad | `memdio_rs/__init__.py` `_rs_encode` L122-142, `ecc_encode` L145-159, `ecc_decode` L162-177; prod `ecc.py` L17-25 | `lib.rs` L139-196; `multichannel.rs` L121-221 | `encode/decode` == `reedsolo` for {0,1,223,224,300,1000,B}; `ecc_encode(300)==364` | **y** (#3) |
| S5 | MC3M frame `<4sBII` v3 + 3→4×6-bit, big-endian, zero-pad tail | `memdio/core/multichannel.py` L159-184 | `multichannel.rs` L416-438, L595-630 | `mc3m_bytes_to_slots/slots_to_bytes` byte-equal to `MultiChannelEncoder._bytes_to_slots`; frame `==` `_prepare_data` output | **y** (#4) |
| S6 | Encode-side signal (MEM3 + MC3M): sin+Hann+norm | fallback `memdio_rs/__init__.py` `_encode_bytes` L211-227 (**no norm**); prod `encoder.py` L166-184 (**norm L181-183**); `multichannel.py` L186-207 (norm) | `lib.rs` `encode_bytes` L326-344 (**no norm**); `dsp.rs` `dsp_encode_bytes` L172-211 (norm) | `memdio_rs.encode == BinaryEncoder.encode == native.encode` sample arrays `==` (R3); MC3M `dsp_encode_bytes == MultiChannelEncoder` | **y** (#1) |
| S7 | ECC correction output ≤16 errs/block | `memdio_rs/__init__.py` `ecc_decode` L162-177 | `multichannel.rs` `decode_block` L165-221 | corrected data bytes == original for ≤16-symbol errors; reject at 17 | **y** (subset of #3) |

## 3. Behaviour-equivalent surfaces (plan §1.3, no byte claim)

| # | Surface | Python ref | Rust site | Assertion | Gap? |
|---|---|---|---|---|---|
| N1 | Decode FFT magnitudes / peak bin | `memdio_rs/__init__.py` L243-269; `multichannel.py` L209-288 | `lib.rs` `segment_fft_magnitudes` L369-389; `dsp.rs` `segment_rfft_magnitudes` L136 | only `R` recovery; magnitudes NOT byte-compared (N1 reason) | no |
| N2 | Reject malformed blobs | `encoder.py` L123-164; `memdio_rs/__init__.py` L200-209 | `lib.rs` `parse_header` L278-307, `DecodeError` L528 | structural same reject-stage; when accept, identical output | no |
| N3 | Loader opt-in/fallback | `memdio_rs/_loader.py` backend/`using_rust`/`fallback_reason` L24-115 | n/a (Python selects module) | structural backend identity; both produce same golden framed bytes | n/a |
| N4 | Throughput/latency | `bench/run_bench.py` L289-335 | same | Phase 4 statistics; not a Phase 5 byte assertion | n/a |
| N5 | `_PyMC` DSP sub-reference | `tests/test_rust_dsp_cross_language.py` L147-171 (`_prepare_data` raises `NotImplementedError`) | `dsp.rs` | only byte-exact recovery; never framing | **y** (#5) |

## 4. Gaps a Phase 5 harness would actually catch (ranked)

1. **MEM3 encode normalization (S6/#1).** `lib.rs::encode_bytes` (L326-344) and the
   fallback `memdio_rs._encode_bytes` (L211-227) both omit the peak normalization that
   production `BinaryEncoder.encode` (encoder.py L181-183) and the MC3M DSP path apply.
   Rust↔production `==` on the MEM3 sample array will fail until `lib.rs` gains the same
   normalization (plan P5-L, test `test_mem3_signal_normalization_pinned` R3). **This is
   the single most likely hard fail.** The MC3M side is already aligned (dsp.rs L197-210
   normalizes; `dsp_parity_and_ecc.rs` already asserts peak≈1.0 at L94-95).

2. **Conditional ECC wire path (OQ-9/#2).** `encoder.py` L111-116 (encode) and L149-157
   (decode) skip ECC on `ImportError`, producing a non-RS wire format the Rust decoder
   cannot parse. Rust never conditionals (always RS). `P5-K` removes it; `§5.11` grep
   (`! grep -n 'except ImportError' memdio/core/encoder.py`) catches the shipped divergent
   path. Structural, not numeric.

3. **Hand-rolled RS vs reedsolo unproven (R2/#3).** `memdio_rs` fallback `ecc_encode`
   (hand-rolled GF, L145-159) is asserted byte-equal to `reedsolo` but no committed test
   currently proves it; `memdio/core/ecc.py` uses `reedsolo.RSCodec(32)` and Rust ports
   `reedsolo`. `P5-B`'s `test_ecc_reedsolo_equals_handrolled` + `ecc_encode(300)==364`
   (`S4`/`S7`) is the meaningful assertion. Also the only surface that catches a real
   divergence in the fallback authority itself.

4. **MC3M framing not asserted vs production (R8/#4).** Current DSP cross-language tests
   build their framing with `tests/test_rust_dsp_cross_language.py::_framed` (L260-282),
   which uses **raw zlib, no RS** (`payload = compressed`), unlike production
   `MultiChannelEncoder._prepare_data` (RS-framed). No test currently asserts
   `mc3m_*` byte-equality against the production slot packer (`L159-184`). `P5-C`
   `test_mc3m_framing_byte_identical` + `P5-H` reroute to production. Any drift in
   big-endian bit order / zero-pad would be caught only here.

5. **DSP tests anchored to a non-production framing authority (N5/#5).** `_PyMC`
   (`test_rust_dsp_cross_language.py` L147-171) raises `NotImplementedError` in
   `_prepare_data`; the DSP roundtrip runs against `_framed`, not `multichannel.py`.
   `P5-H` moves MC3M framing assertions to production `MultiChannelEncoder` and keeps
   `_PyMC` for DSP only. Structural authority gap.

6. **Existing tolerance predicates the plan forbids.** `dsp_parity_and_ecc.rs` L92
   (`< 1e-9`) and L95; `test_rust_dsp_cross_language.py` L338 and L471 (`< 1e-6`).
   `§5.9` grep and `P5-G`/`P5-H` (acceptance becomes `R` + MC3M invariants, metric only a
   diagnostic) remove them. The grep catches the live tolerance acceptance.

7. **zlib cross-platform byte identity (OQ-3, latent).** `flate2` resolves (Cargo.lock
   L239-247) to `zlib-rs`/`miniz_oxide`, not CPython's zlib. Byte-identity is required but
   is only asserted via the committed golden (P5-0a) + CI matrix; no local cross-host
   test exists yet. `S2` golden equality is the assertion; a backend mismatch surfaces as
   a golden drift failure.

## 5. Notes / caveats

- **Line-number drift:** plan citations are approximate. Real sites differ, e.g. RS ECC in
  `lib.rs` spans L139-196 (plan said L139-178), `decode_bytes_with_header` at L503-519
  (plan folded into L483-526), `mc3m_encode` at L416 (plan said L460-616). The functions
  named are all present and correctly implemented; only line ranges shifted.
- **Loader (N3):** `memdio_rs/_loader.py` exists (L24 `_USE_RUST`, L105 `using_rust`,
  L115 `fallback_reason`). Selection is a Python concern; Phase 5 asserts structural
  backend identity + identical golden framed bytes, no Rust site.
- **Golden files do not exist yet** (`tests/parity_vectors/codec_vectors.json`,
  `memdio-rs/tests/parity_goldens.rs`, `gen_parity_goldens.py`) — Phase 5 creates them
  (P5-0a). Their absence is expected, not a parity gap.
- `_framed` in the existing test deliberately drops RS (DSP-only cross-check). That is
  acceptable for DSP roundtrip but it is exactly why the MC3M *L1* framing must get its
  own production-backed assertion (#4).

Citations re-verified 2026-12-12: all `file:line` pointers re-checked against the working
copy after D1/D2 fixes — A4 fallback `_rs_encode` L122-142, `ecc_encode` L145-159,
`ecc_decode` L162-177; S4/S7 updated to match; N1 corrected to `dsp.rs`
`segment_rfft_magnitudes` L136. Adjacency + range-only checks pass (0 beyond EOF, all named
symbols present).
