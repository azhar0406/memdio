# P6-C16-NATIVE-SURFACE-LIST-FIX-S27 — Native Surface Enumeration

**Task:** refine the enumeration of `memdio_rs_native`, `memdio_rs` and `memdio` surfaces to resolve count consistency.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Live counts (non-dunder attributes)

Probed via `.venv/bin/python` using `[a for a in dir(module) if not a.startswith('_')]`.

| Surface | Count |
|---|---|
| `memdio_rs_native` | 36 |
| `memdio_rs` | 30 |
| `memdio` | 0 (Namespace-only) |

### Decomposition
- **Shared (both surfaces):** 13 attributes.
- **Native-only:** $36 - 13 = 23$ attributes.
- **Fallback-only (non-dunder):** $30 - 13 = 17$ attributes.

---

## 2. Fallback-only Surface Analysis (incl. internals)

The "fallback-only" set is divided between public non-dunders and internal helpers.

### 2.1 Public non-dunder fallback-only attributes (17)
`DURATION_PER_BYTE`, `HEADER_FORMAT`, `HEADER_VERSION`, `List`, `MAX_FREQ`, `MIN_FREQ`, `Optional`, `PIO2_HI`, `PIO2_LO`, `RS_DATA_SIZE`, `RS_NSYM`, `TWO_OVER_PI`, `annotations`, `math`, `np`, `struct`, `zlib`.

### 2.2 Internal fallback-only attributes (23)
Attributes starting with `_` (excluding `__*__` dunders):
`_COS_COEFFS`, `_GF_EXP`, `_GF_LOG`, `_SIN_COEFFS`, `_build_header`, `_byte_to_freq`, `_chunks`, `_decode_bytes`, `_decode_freq_hz`, `_encode_bytes`, `_freq_to_byte`, `_gf_div`, `_gf_mul`, `_init_gf`, `_parse_header`, `_poly_eval_gf`, `_poly_mul_gf`, `_rs_berlekamp_massey`, `_rs_correct_errata`, `_rs_decode_block`, `_rs_encode`, `_rs_generator_poly`, `_sincos_poly`.

### 2.3 Total Fallback Surface
Total non-dunder items (Public + Internal) = $17 + 23 = 40$ attributes.

---

## 3. Surface Comparison Summary

| Component | Count |
|---|---|
| Shared Surface (L13) | 13 |
| Native-only Surface | 23 |
| Fallback-only Surface (non-dunder) | 40 |
| **Total Fallback Surface** | **53** ($13 + 40$) |

This resolves the internal inconsistency in the original report: the "fallback-only" count of 41 was an error resulting from including the module name `memdio_rs` itself. Using the set of all non-dunder attributes (Public $\cup$ Internal), the count is exactly 40, and the arithmetic $13 + 40 = 53$ holds.

## 4. Loader Contract Verification

The 13 shared names are exactly as defined in the loader contract:
`HEADER_MAGIC`, `HEADER_SIZE`, `SAMPLE_RATE`, `SEGMENT_LENGTH`, `crc32`, `decode`, `ecc_decode`, `ecc_encode`, `encode`, `extension_version`, `header_magic`, `zlib_compress`, `zlib_decompress`.

---

## 5. Rust-Internal Symbols (Absent from Python)

The following are defined in the Rust source but correctly absent from the Python surfaces:
- `ReedSolomonECC` (lib.rs:109)
- `CodecError` (lib.rs:204)
- `encode_bytes` (lib.rs:349)
- `decode_bytes` (lib.rs:387)
- `decode_bytes_with_header` (lib.rs:541)
- `Gf` (multichannel.rs:69)
- `dsp_segment_length` (dsp.rs:54)
