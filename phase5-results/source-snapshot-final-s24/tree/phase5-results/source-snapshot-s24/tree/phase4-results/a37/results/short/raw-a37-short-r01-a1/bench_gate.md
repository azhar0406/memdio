# memdio Rust Phase-0 benchmark gate

- generated: 2026-12-12T16:40:36+00:00
- host: Linux-4.19.0-gvisor-x86_64-with-glibc2.36
- python: 3.11.2
- active backend: **rust**
- accuracy tolerance (explicit): 0.25
- required semantic speedup: 1.3x

## Verdict: FAIL

Failures:
- semantic: real Rust measurement missing (no Rust semantic scan exposed yet (crate implements codec only; a cosine_scan_top_k entry would be measured here))
- semantic speedup >= 1.3x: data missing

## Measurements

| metric | Python | Rust | speedup |
|--------|-------:|-----:|--------:|
| codec mean round-trip (ms) | 13.596 | 10.942 | 1.243x |
| codec accuracy | 1.0000 | 1.0000 | - |
| semantic mean query (ms) | 10.405 | n/a | n/a |

Codec here is the **real storage codec** (`MultiChannelEncoder`, MC3M). Storage Rust detail: measured.
Standalone memdio_rs (MEM3) informational: 17.750 ms (not a storage/semantic speedup).

Semantic Python detail: measured
Semantic Rust detail: no Rust semantic scan exposed yet (crate implements codec only; a cosine_scan_top_k entry would be measured here)

## Checks

- PASS — active_rust
- PASS — tolerance_explicit
- PASS — codec_measured
- PASS — accuracy_python
- PASS — accuracy_rust
- PASS — semantic_python_measured
- FAIL — semantic_rust_measured
- FAIL — semantic_speedup

## Limitations

- The **real** semantic path (`StorageManager.semantic_search`) needs `sqlite_vector` + `fastembed`; when they are absent the report measures a real cosine-scan **probe** over synthetic float vectors (a pure-Python re-implementation of the cosine-scan/ranking step, NOT the production `vector_full_scan` path) and flags it with `proxy: true` + a `proxy_note`. Embedding generation (the model) is excluded for both sides because it is not a scan cost.
- A probe is a *real* latency for the scan/ranking step but is NOT a real semantic measurement. `semantic_python_measured` / `semantic_rust_measured` require a genuine (non-proxy) measurement, and a probe can never satisfy the gate. The gate still requires >= 1.3x semantic speedup over real numbers on both sides.
- Active Rust is required by the gate; the prebuilt `memdio_rs/*.so` may fail to `dlopen` (mis-aligned LINKEDIT string pool).
- The isolated `memdio-rs/bench/benchmark.rs` criterion bench is preserved for pure-Rust codec microbenchmarks and is not this gate.

