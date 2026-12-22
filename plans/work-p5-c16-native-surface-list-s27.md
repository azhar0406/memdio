# P5 C16 native surface list (read-only) — s27

**Mode:** read-only enumeration. No source or evidence edits; this file is the only write.
**Probe:** `.venv/bin/python` (CPython 3.11.2); installed `memdio_rs_native` 0.1.0 (`.venv/lib/python3.11/site-packages/memdio_rs_native/__init__.py` + `.cpython-311-x86_64-linux-gnu.so`, mtime 2026-12-17 07:47) and the worktree `memdio_rs` fallback.
**Declared surface:** `memdio-rs/src/lib.rs:686-733` (`#[pymodule] fn memdio_rs_native` at 686-687; `m.add*` calls at 688-732).

## 1. Live counts (probe output)

```
== memdio_rs_native (site-packages .../__init__.py) 36 names
== memdio_rs (worktree memdio_rs/__init__.py) 53 names
== memdio (memdio/__init__.py) 0 names
== memdio.core (memdio/core/__init__.py) 0 names
native version: 0.1.0 magic: MEM3
fallback version: 0.1.0 magic: MEM3
shared: 13 | native-only: 23 | fallback-only: 41
```

`memdio` and `memdio.core` are namespace-only package roots (empty `__init__`); their public surface is in submodules (`memdio.core`: `ecc, encoder, facts, llm, multichannel, preference, rerank, retrieval_v4, storage, validators`). Selected submodule probes: `memdio.core.ecc -> [RSCodec, ReedSolomonECC]`, `memdio.core.multichannel -> [..., DecodeError, MultiChannelEncoder, ...]`, `memdio.core.encoder -> [BinaryEncoder, DecodeError, SimpleEncoder, ...]`, `memdio.core.llm -> [Callable, annotations, default_llm, os, store_llm]`.

## 2. Shared (13) — present in native and fallback

`HEADER_MAGIC`, `HEADER_SIZE`, `SAMPLE_RATE`, `SEGMENT_LENGTH`, `crc32`, `decode`, `ecc_decode`, `ecc_encode`, `encode`, `extension_version`, `header_magic`, `zlib_compress`, `zlib_decompress`.

These are exactly the 13 names `memdio_rs/_loader.py:56-70` imports from the native module and `:88-100` rebinds from the fallback, so the loader contract holds on both backends. Rust sources: `HEADER_MAGIC` `lib.rs:224`, `HEADER_SIZE` `:226`, SAMPLE_RATE/SEGMENT_LENGTH `:227-231`, zlib/crc `:234-251`, encode/decode `:519-535`, version/magic `:620-626`.

## 3. Native-only (23) — declared by Rust `#[pymodule]`, absent from fallback

Harness / harness-consumer (MC3M and DSP pipeline; used by tests/bench):
- `mc3m_encode_py` (`lib.rs:712`; 6 refs in tests/bench/scripts), `mc3m_decode_py` (`:713`; 0 refs)
- `encode_to_signal_py` (`:717`; 12 refs), `decode_from_signal_py` (`:718`; 9 refs)
- `dsp_encode_py` (`:720`; 9 refs), `dsp_decode_py` (`:721`; 8 refs)
- `MultiChannelEncoder` (`:726`; 55 refs), `DecodeError` (`:688`; 18 refs)
- `dsp_sample_rate` (`:722`; 0 refs), `dsp_segment_length_py` (`:723`; 0 refs), `DSP_SAMPLE_RATE` (`:724`; 0 refs), `DSP_SEGMENT_LENGTH` (`:725`; 0 refs)
- `MC3M_MAGIC` (`:727`; 0 refs), `MC3M_VERSION` (`:728`; 0 refs), `MC3M_HEADER_SIZE` (`:729`; 0 refs)

`_py` / bare-alias duplicates of shared names (the `wrap_pyfunction!` originals):
- `crc32_py` (`:691`), `decode_py` (`:693`), `ecc_decode_py` (`:695`), `ecc_encode_py` (`:694`), `encode_py` (`:692`), `zlib_compress_py` (`:689`), `zlib_decompress_py` (`:690`)
- `memdio_rs_native` (the extension submodule itself; `__init__.py` does `from .memdio_rs_native import *`)

All 23 are accounted for by `lib.rs:688-729`; none is undeclared.

## 4. Fallback-only (41) — in `memdio_rs`, absent from native

Pure-Python internals (the Rust side keeps equivalents internal, see §5):
- GF/RS: `_GF_EXP`, `_GF_LOG`, `_gf_mul`, `_gf_div`, `_init_gf`, `_poly_mul_gf`, `_poly_eval_gf`, `_rs_generator_poly`, `_rs_encode`, `_rs_berlekamp_massey`, `_rs_correct_errata`, `_rs_decode_block`
- DSP/codec: `_sincos_poly`, `_SIN_COEFFS`, `_COS_COEFFS`, `TWO_OVER_PI`, `PIO2_HI`, `PIO2_LO`, `_byte_to_freq`, `_freq_to_byte`, `_encode_bytes`, `_decode_bytes`, `_decode_freq_hz`, `_build_header`, `_parse_header`, `_chunks`
- Constants: `HEADER_FORMAT`, `HEADER_VERSION`, `DURATION_PER_BYTE`, `MIN_FREQ`, `MAX_FREQ`, `RS_DATA_SIZE`, `RS_NSYM`

Imports / module bookkeeping (not API): `List`, `Optional`, `annotations`, `math`, `np`, `struct`, `zlib`.

## 5. Rust-internal, missing from both Python surfaces

Declared `pub` in the crate but never added to the `#[pymodule]`, so neither `memdio_rs_native` nor `memdio_rs` exposes them:
- `ReedSolomonECC` (`lib.rs:109`), `CodecError` (`:204`)
- `encode_bytes` (`:349`), `decode_bytes` (`:387`), `decode_bytes_with_header` (`:541`), `mem3_encode_bytes` (`:268`)
- `Gf` (`memdio-rs/src/multichannel.rs:69`)
- `dsp_segment_length` (`memdio-rs/src/dsp.rs:54`) is exposed only through `dsp_segment_length_py` / `DSP_SEGMENT_LENGTH`.

The fallback's `_`-prefixed GF/RS/DSP helpers (§4) are the Python mirrors of these internals; they are public-by-accident module attributes, not a documented API.

## 6. Summary

- Declared native surface = 36 live names = 13 shared + 23 native-only; no undeclared or missing native name.
- The fallback satisfies the loader's 13-name contract (`_loader.py:56-70`) but lacks the native harness surface (MC3M/DSP pipeline, `MultiChannelEncoder`, `DecodeError`), which is native-only by design.
- Fallback-only names are internals, constants and imports; no fallback-only name is part of the loader contract.
