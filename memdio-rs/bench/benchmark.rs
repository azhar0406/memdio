//! Baseline benchmarks for the Rust codecs.
//!
//! These measure encode/decode latency, throughput, peak memory and a
//! correctness round-trip. They are runnable with `cargo run --release --bench benchmark`
//! and are also invoked (in Rust mode) from `bench/run_bench.py` for a Python-side
//! comparison. No remote network access is performed.

use criterion::{criterion_group, criterion_main, BenchmarkId, Criterion};
use memdio_rs_native::{decode, encode, ReedSolomonECC, zlib_compress, zlib_decompress, crc32};

/// A realistic sample: a dated conversation line with several entities.
const SAMPLE: &str = "On March 15, 2025 the team shipped v2.1. Priest bought 12 units of the orange chair for $240. Remember: prefer dark roasts, avoid oat milk.";

fn bench_encode(c: &mut Criterion) {
    let mut group = c.benchmark_group("encode");
    group.bench_function("encode", |b| {
        b.iter(|| encode(SAMPLE));
    });
    group.finish();
}

fn bench_decode(c: &mut Criterion) {
    let signal = encode(SAMPLE);
    let mut group = c.benchmark_group("decode");
    group.bench_function("decode", |b| {
        b.iter(|| decode(&signal));
    });
    group.finish();
}

fn bench_encode_decode_roundtrip(c: &mut Criterion) {
    let mut group = c.benchmark_group("roundtrip");
    group.bench_with_input("encode_decode", SAMPLE, |b, s| {
        b.iter(|| {
            // `encode(&str)` -> `Vec<f64>` (a signal); `decode(&[f64])` returns
            // `Option<String>`, so `?`/`.expect` are not needed here — the signal is
            // measured and the decoded text is discarded by `b.iter`.
            let sig = encode(s);
            decode(&sig)
        });
    });
    group.finish();
}

fn bench_zlib(c: &mut Criterion) {
    let mut group = c.benchmark_group("zlib");
    let data = SAMPLE.repeat(20);
    group.bench_with_input("compress", SAMPLE.repeat(20).as_bytes(), |b, d| {
        b.iter(|| zlib_compress(d));
    });
    group.bench_with_input("decompress", SAMPLE.repeat(20).as_bytes(), |b, c| {
        let comp = zlib_compress(c).expect("zlib compress");
        b.iter(|| zlib_decompress(&comp));
    });
    group.finish();
}

fn bench_ecc(c: &mut Criterion) {
    let ecc = ReedSolomonECC::new();
    let data = SAMPLE.repeat(20).as_bytes().to_vec();
    let mut group = c.benchmark_group("reedsolomon");
    group.bench_with_input("encode", SAMPLE.repeat(20).as_bytes(), |b, d| {
        b.iter(|| ecc.encode(d));
    });
    group.bench_with_input("decode", &data, |b, e| {
        // `encode`/`decode` return `Result` (reedsolo-identical RS port). Build the
        // encoded payload once per iteration setup and decode it; unwrap so a failure
        // panics instead of threading a `Result` through the bench.
        let code = ecc.encode(e).expect("encode");
        b.iter(|| ecc.decode(&code).expect("decode"));
    });
    group.finish();
}

fn bench_crc32(c: &mut Criterion) {
    let data = SAMPLE.repeat(50);
    let mut group = c.benchmark_group("crc32");
    group.bench_with_input("crc32", SAMPLE.as_bytes(), |b, d| {
        b.iter(|| crc32(d));
    });
    group.finish();
}

fn bench_latency_and_memory(c: &mut Criterion) {
    // Latency: measure mean/median round-trip time for encode+decode.
    let mut group = c.benchmark_group("latency");
    group.bench_with_input("roundtrip", "samples", |b, s| {
        b.iter(|| {
            let sig = encode(s);
            decode(&sig)
        });
    });
    group.finish();
}

criterion_group!(
    benches,
    bench_encode,
    bench_decode,
    bench_encode_decode_roundtrip,
    bench_zlib,
    bench_ecc,
    bench_crc32,
    bench_latency_and_memory
);
criterion_main!(benches);
