# Phase 5 test mapping (refreshed against current tree)

| File | Mapping | Outcome |
|---|---|---|
| tests/test_loader_pipeline_parity.py | Python parity suite (`test_*parity*.py`) | PASS |
| tests/test_codec_parity_matrix.py | Python parity suite | PASS |
| tests/test_codec_determinism.py | Python parity suite | PASS |
| tests/test_native_python_byte_parity.py | Python parity suite | PASS |
| memdio-rs/tests/byte_parity.rs | Rust byte-parity suite | PASS |
| memdio-rs/core/encoder.py | No conditional ECC wire-format path remains | PASS |
| memdio-rs/bench/run_repeats.py | Phase 4 schema (aggregate) — seven accuracy checks | BLOCKED (fmt/clippy/machete/deny tools not installed) |
| memdio-rs/tests/dsp_roundtrip.rs | DSP roundtrip parity | PASS |
| memdio-rs/tests/codec_roundtrip.rs | Codec roundtrip parity | PASS |
| memdio-rs/tests/gen_parity_goldens.py | Parity golden generator | PASS |
| memdio-rs/tests/parity_goldens.rs | Parity goldens | PASS |

All mapped paths verified present on disk; no source or test files edited.
Stale entries removed per prior refresh.
