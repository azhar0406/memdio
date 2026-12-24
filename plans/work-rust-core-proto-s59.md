# TASK W — Rust core end-to-end prototype (s59)

Date: 2026-12-24. Note only; the prototype lives OUTSIDE the repo at
`/home/node/tmp/opencode/rust-core-proto`. No repo source changed; no push/tag/
release/publish. Only repo file added: this note.

## What was built

`/home/node/tmp/opencode/rust-core-proto` — a small Rust CLI (`rust-core-proto`)
with `encode` and `decode` commands operating on COPY stores only.

- `encode <store-copy.db> <golden-vectors.json> <out-dir>`
  text → `mc3m_encode` (memdio-rs rlib, path dep, public API) → `dsp_encode_bytes`
  → f64 signal → PCM_16 quantization → `rusty_flac` 0.7.1 FLAC encode →
  `UPDATE memories SET flac_blob=? WHERE id=?` on the COPY + blobs in `<out-dir>/blobs/`.
  Quantization rule (matches libsndfile/soundfile 0.14.0, verified sample-by-sample):
  `round_ties_even(x * 32768).clamp(-32768, 32767)` as i16, little-endian mono 48 kHz.
- `decode <store-copy.db> <out-dir> [limit]`
  `flac_blob` → symphonia 0.6.1 FLAC decode (f32→f64) → `dsp_decode_bytes` →
  `mc3m_decode` → text; writes `<out-dir>/decoded/<i>.txt` (row order) and
  `decode-results.json` with per-row `ok`, timings and errors; compares text to
  `memories.content`.
- Crate: `memdio-rs` (path `/home/node/work/memdio/memdio-rs`), `symphonia 0.6`
  (default features), `rusty_flac =0.7.1`, `rusqlite 0.44` bundled,
  `serde_json =1.0.145`; `build.rs` links `libpython3.11` (same pyo3
  extension-module link shim as s52). Binary release 6,137,248 B.
- Toolchain: default rustc/cargo **1.100.1** (the prototype is outside the repo;
  it was NOT built with the repo pin 1.85.0 because `rusqlite 0.44` requires
  1.89 per s52 — a production port must resolve that pin/version choice).
- Encoder choice: s54 did not write a single "recommendation" sentence; it
  measured both candidates and reported `rusty_flac 0.7.1` as clean OSV (1 dep),
  MSRV 1.85, and 22.4% smaller blobs vs 14.8% for `flacenc` 0.5.1 (which carries
  heapless advisories and has no declared MSRV). This task therefore selected
  **rusty_flac 0.7.1**.

## Store copies (never wrote production)

`sqlite3` CLI is not installed on this host, so the equivalent SQLite online
backup (Python `sqlite3.Connection.backup`, the implementation behind
`sqlite3 .backup`) was used with the source opened as `file:...?mode=ro`:

- `/root/memdio/index.db` → `copy/index.db` (3244 rows, 400,728,064 B,
  sha256 `95bd4192043d1759e6202c57b7d00af5b136d2c73411852a7e0b5e117d448d06`,
  all rows `encoder_version=3`, total `length(flac_blob)=386,517,219`).
  Rust decode opened this COPY only (query-only; copy `index.db` sha unchanged
  after the run; SQLite left `-wal`/`-shm` sidecars beside the copy).
  Note: other agents were modifying `/root/memdio/index.db` concurrently during
  this task (size/mtime changed after the 04:00 snapshot); nothing here wrote it.
- `/home/node/tmp/opencode/golden-vectors/store/index.db` →
  `golden-orig/index.db` (214 rows, sha256
  `ad23bcf89cadae17a5ef8b4410099fdd610519a3ca2e4c7461bf39744d9cb6ad`), and
  `golden-copy/index.db` which the Rust `encode` updated in place with the 214
  Rust-encoded blobs. Golden originals were only read (`mode=ro` / soundfile
  reads) and were not modified.

## (a) PCM_16 sample-by-sample equality vs Python encoder (214 golden texts)

Inputs: all 214 records in `golden-vectors.json`. Python side = memdio 0.3.0
golden venv (`MultiChannelEncoder().encode(text)` +
`_signal_to_flac_blob(signal, 48000)`, soundfile 0.14.0 / libsndfile 1.2.2).
Rust side = `golden-out/blobs/<vector_id>.flac`; both read back with
`soundfile.read(..., dtype="int16")` and compared with `numpy.array_equal`.

| comparison (PCM_16 samples) | equal | diff |
|---|---|---|
| Rust vs fresh Python encoder (all 214) | **214** | 0 |
| Rust vs golden stored Python blobs | **214** | 0 |
| fresh Python vs golden stored blobs | **214** | 0 |

- Total samples compared: **49,391,040**; mismatched samples: **0**;
  max abs sample difference: **0**.
- Sizes: Rust FLAC 26,897,565 B vs Python/golden 34,837,648 B (77.21%, −22.79%).
- Evidence: `out-a.json`, `py-out/encode-results.json`, `scripts_measure.py`,
  `scripts_verify_a.py`.

## (b) Rows written by Rust read back in Python (memdio decode path)

On `golden-copy/index.db` after Rust `encode`:
- 214/214 rows' `flac_blob` bytes equal `golden-out/blobs/<vid>.flac`.
- `StorageManager(base_path=golden-copy).retrieve(memdio_id)` (memdio 0.3.0):
  **214/214** sha256 == golden `content_sha256`; **0 failures**.
- Evidence: `py-out/retrieve-b.json`, `scripts_b.py`.

## (c) Rust decode of all rows in the production copy equals Python

`copy/index.db` (3244 rows, 386,517,219 blob bytes):
- Rust `decode`: **3244/3244** rows ok (decoded text == stored `content`),
  **0 failures**, 3244 decoded text files verified against DB content.
- Python reference decode (`_flac_blob_to_signal` + `MultiChannelEncoder.decode`,
  read-only DB connection): **3244/3244** == stored `content`, 0 failures.
- Python-decoded text vs Rust-decoded text: **3244 equal / 0 diff**.
- Evidence: `copy-decode-out/decode-results.json`, `py-out/pydecode-copy.json`,
  `scripts_pydecode.py`, `scripts_verify_a.py`.

## Timings (same inputs, same host, sequential clean runs)

Machine: same host as s54 (x86_64, Xeon E-2386G). Wall-clock, warm OS cache,
single process; per-row timers in `Instant` (Rust) / `perf_counter` (Python).

| workload (same inputs both sides) | Python | Rust | notes |
|---|---|---|---|
| encode 214 golden texts → FLAC blob | **198,836.3 ms** (signal 197,953.4 + FLAC write 882.9) | **2,690.4 ms** (signal 2,028.1 + FLAC 662.3) | Rust ≈ 73.9× faster end-to-end; earlier Rust run 2,345.9 ms shows run variance |
| decode 214 Rust-written rows (golden-copy) | **7,699.4 ms** (`StorageManager.retrieve`) | **5,810.6 ms** (FLAC 511.9 + codec 5,298.7) | Python includes soundfile FLAC read + decode |
| decode all 3244 production-copy rows | **66,331.7 ms** (FLAC read 6,258.3 + codec 59,917.5) | **54,317.2 ms** (FLAC 3,984.4 + codec 50,332.9) | clean run; an earlier Rust run overlapping Python encode took 86,622.5 ms (CPU contention), not used as the clean number |

What is measured: above wall-clock totals from the same 214 texts and from the
same 214/3244 store rows on this machine. What is NOT measured: cold-cache or
file-system-cold runs, memory/peak RSS, multi-threaded or concurrent workloads,
other machines/architectures, FLAC encode tuning sweeps, production-store
behaviour, and embedding/write-path SQL beyond the FLAC blob update. Python
encode timing is pure-Python memdio 0.3.0 + soundfile; Rust timing includes
mc3m/dsp + PCM_16 quantization + rusty_flac.

## Build / run (offline, no publish)

```
cd /home/node/tmp/opencode/rust-core-proto
cargo build --release --offline      # OK (deps already cached); cargo clippy --release --offline clean
/home/node/cargo-target/release/rust-core-proto encode golden-copy/index.db \
  /home/node/tmp/opencode/golden-vectors/golden-vectors.json golden-out
/home/node/cargo-target/release/rust-core-proto decode copy/index.db copy-decode-out
```

No `cargo publish`, no push/tag/release, no network access needed after cached
dependencies. Crate sources: `Cargo.toml`, `Cargo.lock`, `build.rs`, `src/main.rs`;
scripts `scripts_measure.py`, `scripts_b.py`, `scripts_pydecode.py`,
`scripts_verify_a.py`; outputs `golden-out/`, `py-out/`, `golden-decode-out/`,
`copy-decode-out/`, `*results*.json`, `out-a.json`.

## Caveats / not proven

- Only FLAC/PCM_16 mono 48 kHz (v3) stores; no v1/v2 legacy, PCM_24, metadata,
  ECC-corruption, or concurrency tests.
- Prototype links the repo's `memdio-rs` crate by path and runs on default
  rustc 1.100.1; repo-pinned 1.85.0 build was not attempted (rusqlite 0.44
  MSRV 1.89 per s52). No packaging/wheel/no-Python-runtime distribution tested.
- Production copy is a single 04:00 snapshot (3244 rows); production file was
  changing concurrently due to other agents, so the snapshot is not tied to a
  particular production version.
- Decode timings are single-run and can vary with CPU contention (observed
  54.3 s vs 86.6 s on the same 3244 rows while another heavy measurement ran).
- Repo test suite was NOT run (repo source untouched; baseline 3438 passed /
  74 skipped / 0 failed). Only this note was added and committed locally.
