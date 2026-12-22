# Phase 5 — DSP/ECC test inventory (QA, no source changes)

Scope: every DSP/ECC test in the two existing pre-H5 files, what each asserts,
which are tolerance-based **today** (exact lines), and which H5a (tolerance
removal) will re-specify.

## Files

| File | Role |
|---|---|
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | Pure-Rust unit/integration: DSP parity vs reference math, FFT boundary/stress, CRC-first vs ECC decode compatibility. |
| `tests/test_rust_dsp_cross_language.py` | Cross-language interop (Python ↔ compiled `memdio_rs_native`): DSP encode/decode seam + full MC3M text↔signal pipeline. |

Note: `tests/_parity_native.py` (H1) mirrors the locator/fixture logic but owns no
DSP/ECC *tests* of its own — it is consumed by the parity suite, not inventoried
here.

## File 1: `memdio-rs/tests/dsp_parity_and_ecc.rs`

Pure-Rust. Imports `memdio_rs_native::{decode_from_signal, dsp_decode_bytes,
dsp_encode_bytes, encode_to_signal, mc3m_decode, mc3m_decode_ecc, mc3m_encode,
mc3m_bytes_to_slots}`.

### 1.1 `mod parity_ref` (L28–123)

| # | Test fn (line) | What it asserts | Tolerance today? |
|---|---|---|---|
| 1 | `rust_dsp_signal_matches_reference_math` (L71–96) | Pure-Rust reference math (`ref_encode`, tone+Hann+peak-normalize) reproduces Rust `dsp_encode_bytes` signal sample-for-sample; peak-normalized to 1.0. | **YES** — `assert!(max_diff < 1e-9, ...)` **L92**; `assert!((rust_peak - 1.0).abs() < 1e-9)` **L95**. |
| 2 | `reference_signal_decodes_back_with_rust_dsp` (L98–122) | `ref_encode` signal decodes back through `dsp_decode_bytes` to the source slot bytes (3-byte granularity). Exact. | No. |

### 1.2 `mod boundary` (L133–172)

| # | Test fn (line) | What it asserts | Tolerance today? |
|---|---|---|---|
| 3 | `dsp_full_pipeline_boundary_text` (L142–161) | Full text→signal→text pipeline (`encode_to_signal`/`decode_from_signal`) recovers every input incl. unicode/empty edge cases through FFT+parabolic path. Exact. | No. |
| 4 | `dsp_full_pipeline_stress_many_slots` (L163–171) | Long multi-slot string round-trips; stresses per-segment FFT resolution + zero-padding. Exact. | No. |

### 1.3 `mod crc_vs_ecc` (L187–251)

| # | Test fn (line) | What it asserts | Tolerance today? |
|---|---|---|---|
| 5 | `clean_payload_both_decode` (L196–202) | Clean framed blob: CRC-first `mc3m_decode` AND error-correcting `mc3m_decode_ecc` both succeed and agree. Exact. | No. |
| 6 | `single_byte_corruption_detect_vs_correct` (L206–222) | 1 flipped payload byte (idx 20): CRC-first **rejects**, ECC **corrects** and recovers text. Exact. | No. |
| 7 | `dsp_path_aligns_with_crc_first_detecting` (L227–236) | DSP path (`dsp_decode_bytes`→`mc3m_decode`) is the detecting path; clean DSP signal round-trips framed blob losslessly and CRC-first still accepts. Exact. | No. |
| 8 | `double_corruption_detect_vs_correct` (L241–251) | 2 flipped symbols (idx 16, 100): CRC-first rejects; ECC still corrects and recovers (RS(255,223) up to 16). Exact. | No. |

**Tolerance-based in this file (today): L92, L95 — both inside test 1.**

## File 2: `tests/test_rust_dsp_cross_language.py`

Cross-language. Loads compiled `memdio_rs_native` via `rust()` module fixture
(L105–139). Python reference DSP codec is class `_PyMC` (L147–252, **DSP
sub-reference only, never framing authority** — R1/N5). Production full-pipeline
adapter `_PyMCEnc` (L390–402) wraps `memdio.core.multichannel.MultiChannelEncoder`.

Shared L1 framing fixture `_framed(text)` (L260–282) builds MC3M header +
zlib(payload) **without real RS** (comments L273–277 state DSP is agnostic to
payload semantics; RS is L1's concern, covered elsewhere).

### 2.1 DSP-layer tests (shared framed bytes)

| # | Test fn (line) | What it asserts | Tolerance today? |
|---|---|---|---|
| 1 | `test_python_encode_rust_decode` (L301–311), param ×7 | Python `_PyMC.encode` (numpy) → Rust `dsp_decode_py` (radix-2 FFT) recovers exact framed bytes. numpy-vs-radix2 decode seam. Exact. | No. |
| 2 | `test_rust_encode_python_decode` (L314–324), param ×7 | Rust `dsp_encode_py` → Python `_PyMC.decode` (numpy pocketfft) recovers exact framed bytes. Reverse direction. Exact. | No. |
| 3 | `test_rust_and_python_signals_match_within_tolerance` (L327–338) | Rust `dsp_encode_py` and Python `_PyMC.encode` produce the same signal (shape + near-exact agreement). | **YES** — `assert np.max(np.abs(py_sig - rust_sig)) < 1e-6, ...` **L338**. |
| 4 | `test_Unicode_and_longer_payloads_interoperate` (L341–352) | Longer/multi-slot inputs round-trip both directions (py→rs, rs→py), exact bytes. Exact. | No. |
| 5 | `test_FFT_boundary_values_roundtrip` (L355–368) | Slot values at band extremes (0, 255, 0x80) round-trip both directions, exact bytes. Exact. | No. |

### 2.2 Full MC3M pipeline tests (production-equivalent both sides)

| # | Test fn (line) | What it asserts | Tolerance today? |
|---|---|---|---|
| 6 | `test_full_mc3m_python_encode_rust_decode` (L419–424), param ×9 | `MultiChannelEncoder.encode` → `rust.decode_from_signal_py` → text. Exact text. | No. |
| 7 | `test_full_mc3m_rust_encode_python_decode` (L441–446), param ×9 | `rust.encode_to_signal_py` → `MultiChannelEncoder.decode` → text. Exact text. | No. |
| 8 | `test_full_mc3m_signal_agreement_within_tolerance` (L449–473) | Rust + Python produce near-identical **full** signal for same text; shape equal + near-exact agreement. | **YES** — `assert np.max(np.abs(py_sig - rust_sig)) < 1e-6, ...` **L471**. |
| 9 | `test_full_mc3m_long_multiblock_roundtrip` (L476–483) | Long multi-slot payloads round-trip both directions at accuracy 1.0. Exact text. | No. |
| 10 | `test_full_mc3m_native_binding_verified` (L486–502) | Compose fns bound inside `memdio_rs_native` (via `__module__`), not the Python fallback; native round-trips. Exact. | No. |

### 2.3 Locator regression tests (not DSP/ECC parity — included for completeness)

These pin the `memdio_rs_native`-only locator; they are **not** DSP/ECC signal
tests and H5a does not touch them, but they live in this file.

| # | Test fn (line) | What it asserts | Tolerance today? |
|---|---|---|---|
| 11 | `test_locator_selects_new_native_when_present` (L540–545) | Renamed artifact present → locator returns it. Exact. | No. |
| 12 | `test_locator_skips_old_only_no_false_pass` (L548–555) | Old-only env → locator returns None, never the stale `memdio_rs` .so. Exact. | No. |
| 13 | `test_locator_new_beats_old` (L558–564) | Both present → newest (renamed) selected. Exact. | No. |
| 14 | `test_rust_fixture_skips_when_no_new_extension` (L567–592) | Fixture body skips cleanly when no renamed extension. Exact. | No. |

**Tolerance-based in this file (today): L338 (test 3), L471 (test 8).**

> Non-test tolerance (not an acceptance assert, do not conflate): L237 in
> `_PyMC.decode` — `p = 0.5*(alpha-gamma)/denom if abs(denom) > 1e-10 else 0.0`.
> This is the FFT parabolic-peak guard constant inside the reference decoder, not
> a test assertion. It survives H5a (it is decoder math, not acceptance).

## Tolerance-based today — exact lines (the H5a re-specification targets)

| File | Line | Test | Current predicate |
|---|---|---|---|
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | **L92** | `rust_dsp_signal_matches_reference_math` | `assert!(max_diff < 1e-9, ...)` |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | **L95** | `rust_dsp_signal_matches_reference_math` | `assert!((rust_peak - 1.0).abs() < 1e-9)` |
| `tests/test_rust_dsp_cross_language.py` | **L338** | `test_rust_and_python_signals_match_within_tolerance` | `np.max(np.abs(py_sig - rust_sig)) < 1e-6` |
| `tests/test_rust_dsp_cross_language.py` | **L471** | `test_full_mc3m_signal_agreement_within_tolerance` | `np.max(np.abs(py_sig - rust_sig)) < 1e-6` |

Per Ruling B (vote `v1797096405`, `decisions.md` D-005): the "5-segment
concatenated blob" predicate is **void**. Parity acceptance = **per-surface
exact assertions** — header bytes, zlib stream, RS blocks, MC3M slots, and
normalized-signal shape/peak — with byte recovery exact. These four tolerance
asserts are the only numeric-acceptance lines in the two files; the rest are
already byte-/text-exact.

## What H5a (tolerance removal) re-specifies

H5a = Phase 5 chunk H5 items 1–2 (file-disjoint with H5b items 3–5). Per the
H5a task and `plans/phase5-harness-chunks.md` item 38 (worker note: split 5a =
items 1–2, Rust/test tolerance removal → 5b = items 3–5, normalization trio).

**H5a re-specifies EXACTLY the four tolerance-based tests / two lines above:**

1. `memdio-rs/tests/dsp_parity_and_ecc.rs` — **retire the 1e-9 acceptance at
   L92/L95** (test 1, `rust_dsp_signal_matches_reference_math`). The `max_diff`
   and `rust_peak` numbers become **printed diagnostics only**; acceptance
   becomes **byte-exact recovery** (the reference signal decodes back to the
   source slots via `dsp_decode_bytes`) + **MC3M invariants** (peak == 1.0 or
   all-zero, exact segment-multiple length, finite samples — the
   `assert_normalized_peak` / `assert_segment_multiple` / `assert_finite`
   invariants already defined in `tests/_parity_native.py`, mirrored in-Rust).
2. `tests/test_rust_dsp_cross_language.py` — **replace the 1e-6 signal
   acceptance at L327–340 and L471** (tests 3
   `test_rust_and_python_signals_match_within_tolerance` and 8
   `test_full_mc3m_signal_agreement_within_tolerance`) with **byte-exact
   recovery both ways** (py→rs and rs→py decode to the exact source text/bytes).
   The `np.max(np.abs(...))` signal diff becomes **diagnostic-only**.

**H5a additionally retargets** (R8/N5): the MC3M **framing** asserts at
production `memdio/core/multichannel.py` `_prepare_data` (the
`MultiChannelEncoder` framing bytes), keeping the test-local `_PyMC` class as a
**DSP sub-reference only** — never cited as the framing authority. This is the
R1 guard: `_PyMC` is not cited as format authority (per
`tests/_parity_native.py` L210–218 and plan §0.5/N5).

**H5a does NOT touch** (no change): the exact-recovery tests 2, 4, 5, 6, 7, 9, 10
in the Python file and tests 2–8 in the Rust file (all already byte/text-exact),
nor the locator regression tests 11–14, nor the non-test decoder guard constant
L237.

**Not H5a (H5b, items 3–5, separate file-disjoint worker):** the
normalization-pin trio — `memdio_rs/__init__.py`, `memdio/core/encoder.py`,
and `memdio-rs/src/lib.rs` peak-normalize edits (the "5 single-locus edits"
split). The R1 guard test ("no `_PyMC` cited as authority") and the R3 signal
normalization pin live in H4's matrix / H5b territory, not H5a.
