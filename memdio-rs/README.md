# memdio-rs — Rust extension (Phase 0)

Optional Rust acceleration for memdio's core codecs. The public memdio API and
database format are unchanged; this crate only reimplements the *codec* steps
(zlib + Reed-Solomon ECC + CRC32 + frequency encode/decode) in Rust for parity,
with a safe pure-Python fallback.

## Layout

- `memdio-rs/src/lib.rs` — Rust crate source. Pure Rust reimplementation of the
  memdio codecs (no external audio stack; uses `flate2` for zlib and
  `reed-solomon-erasure` for RS(255, 223) ECC). Exposes a PyO3 module
  `memdio_rs` with the same function names as the pure-Python fallback.
- `memdio-rs/bench/benchmark.rs` — Criterion benchmarks (encode/decode/roundtrip
  latency, throughput, zlib/ECC/crc32 microbenchmarks).
- `memdio_rs/` (Python package, at repo root) — dependency-light pure-Python
  reference implementation used when the compiled extension is unavailable or
  `MEMDIO_USE_RUST` is unset. Same public API as the Rust extension.
- `memdio_rs/_loader.py` — single import point: picks the compiled extension
  under the `MEMDIO_USE_RUST=1` opt-in, otherwise the pure-Python fallback.
- `memdio_rs/benchmark.py` — codec round-trip benchmark (latency/throughput/peak
  memory).
- `memdio_rs/benchmark_storage.py` — storage-layer benchmark (store/retrieve/FTS
  with ranked hot functions, latency, throughput, peak memory).
- `tests/test_rust_extension.py` — tests for the extension and fallback.

## Build the compiled extension

Requires Rust (rustc/cargo) and maturin.

```bash
cd memdio-rs
maturin build --release        # produces target/wheels/memdio_rs-*.whl
maturin develop --release      # install into the active venv (editable)
```

### macOS build note (host toolchain limitation)

On this host (macOS 27.x with the Xcode SDK's system `ld64`), the extension
module sometimes links to a Mach-O that `dlopen` rejects with
"mis-aligned LINKEDIT string pool" / truncated `LC_SEGMENT_64` load commands.
That is a host `ld64` behavior, not a code bug — the crate compiles cleanly and
the pure-Python fallback is the guaranteed-working path. See
`.cao-tasks/20261204-1600-rust-phase0/dev-result.md` for details.

## Enable the Rust backend

By default memdio uses the pure-Python fallback (no compiled dependency). To use
the compiled extension when it builds:

```bash
export MEMDIO_USE_RUST=1
python -c "import memdio_rs; from memdio_rs import _loader; print(_loader.backend())"
```

## Tests

```bash
python -m pytest tests/test_rust_extension.py -q
```

## Benchmarks

```bash
python -m memdio_rs.benchmark --short      # codec round-trip
python -m memdio_rs.benchmark_storage --short  # store/retrieve/FTS + hot functions
```

No remote calls or network access are made by any of the above.
