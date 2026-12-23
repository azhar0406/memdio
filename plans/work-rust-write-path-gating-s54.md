# TASK H — Rust write-path gating spike (s54)

Spike-only task: **no repo source changes**; deliverable is this document.
All work under `/home/node/tmp/opencode/rust-spike2` (outside the repo), on
COPIES of the golden vectors; the golden originals were read-only and their
sha256 is re-verified below. Local commits only — no push, no release.

Date: 2026-12-23. Branch `phase6-archive`, HEAD `f4008f1` (fe4e715 was the
task-start HEAD; an s55 doc commit landed during the spike — rebase-safe:
this file is the only commit here).

## Machine / OS

- Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC x86_64 (one machine)
- Intel(R) Xeon(R) E-2386G CPU @ 3.50GHz, 8 CPUs, 65,841,916 kB RAM (~62 GiB)
- rustc/cargo 1.100.1 (default) and 1.85.0 (`rustup` toolchain, repo pin) — both built the spike
- Python 3.11.2; golden-vectors venv (`memdio==0.3.0` clean venv: soundfile 0.14.0 / libsndfile 1.2.2);
  reference-embedding venv `v031-clean-venv` (fastembed 0.10.0, onnxruntime (py) 1.32.0)

## Crate picks (crates.io checked first, per guide; licenses; MSRVs)

| crate | version | license | declared MSRV | notes |
|---|---|---|---|---|
| flacenc | =0.5.1 | Apache-2.0 | not declared | builds with 1.85.0 and 1.100.1 |
| rusty_flac | =0.7.1 | Apache-2.0 | 1.85 | fits repo pin 1.85.0 |
| ort | =2.0.0-rc.10 | MIT OR Apache-2.0 | 1.81 | stable 1.14–1.16 are all YANKED; latest rc.15 needs 1.92 (>1.85 pin); rc.10 is the newest non-yanked version that fits the pin |
| tokenizers | =0.23.2 | Apache-2.0 | not declared | matches Python `tokenizers` 0.23.3 in the fastembed venv (same tokenizer.json) |
| serde_json | =1.0.145 | MIT OR Apache-2.0 | – | manifest parsing only |

OSV/audit (cratesio audit_dependencies, per crate):
- flacenc 0.5.1: transitive `heapless` advisories RUSTSEC-2020-0145 + RUSTSEC-2026-0574/0575/0576/0577 (use-after-free / inconsistent-state issues in heapless data-structure helpers, CVSS availability/high). Our lock resolves heapless 0.8.0 — advisory affected ranges predate the 0.7.x rewrite; verify against the advisory table before any production pin.
- ort 2.0.0-rc.10: transitive `smallvec` GHSA-43w2-9j62-hq99 (insert_many overflow, fixed in smallvec 1.6.1); resolved smallvec 1.16.7 / 2.0.0-alpha.10 → not affected.
- tokenizers 0.23.2: `paste` RUSTSEC-2024-0436 (unmaintained notice, not a vulnerability).
- rusty_flac 0.7.1: clean (1 dependency).

Resolved lock (spike/Cargo.lock): flacenc 0.5.1, rusty_flac 0.7.1, ort 2.0.0-rc.10,
ort-sys 2.0.0-rc.10, tokenizers 0.23.2, serde_json 1.0.145, heapless 0.8.0, smallvec 1.16.7.

## Build / run commands

```
cd /home/node/tmp/opencode/rust-spike2/spike
cargo build --release              # 1.100.1 — OK
cargo +1.85.0 build --release      # repo-pinned toolchain — OK (30 s)
# binaries land in $CARGO_TARGET_DIR=/home/node/cargo-target/release
cd ..
/home/node/cargo-target/release/flac_encode .
/home/node/tmp/opencode/golden-vectors/venv/bin/python scripts/prep.py
/home/node/tmp/opencode/golden-vectors/venv/bin/python scripts/verify.py
FE_CACHE_DIR=/home/node/tmp/fastembed_cache FE_OFFLINE=1 \
  /home/node/tmp/opencode/v031-clean-venv/bin/python scripts/references.py
/home/node/cargo-target/release/ort_embed .
```

ort 2.0.0-rc.10 default feature `download-binaries` fetched prebuilt ONNX
Runtime **1.22.0** at build time (version string in the built binary). The
Python fastembed reference ran on onnxruntime (py) **1.32.0** — the parity
numbers below therefore include a cross-runtime-version delta.

## Inputs (copies only; originals never written)

- `golden-vectors.json` sha256 `5d039b587c8dc19311f8c0da8738cb7646723ae7a58300a31f648f6432f830b2` (read-only)
- store copy `rust-spike2/store-copy/index.db` sha256 `a68f86039b075c22aebb3622ecea5dbefa177a18a5a373e2524195bc2f6f109e`
  == golden `store/index.db` sha256 (verified after the run; original re-checked, unchanged)
- First 200 memories (JSON order) → source sample streams extracted by decoding the
  golden `flac_blob`s with soundfile `dtype=int16` (FLAC is lossless; these are exactly the
  PCM streams memdio 0.3.0 encoded). All 200 blobs sha256-matched the golden `flac_blob_sha256`
  (`sha_mismatch: 0`). PCM: mono, 48 kHz, PCM_16 (asserted via `soundfile.info`).
  PCM total 48,852,480 bytes.

## (i) FLAC encode — per-crate results (200 texts each)

Same PCM samples, 48 kHz mono, bits_per_sample 16, flacenc fixed 4096-sample
blocks / default config, rusty_flac default block/compression:

| crate | encode pass | encode fail | soundfile read-back pass | read-back fail | retrieve pass* | retrieve fail* | total bytes | mean bytes | ratio vs Python |
|---|---|---|---|---|---|---|---|---|---|
| flacenc | 200 | 0 | 200 | 0 | 200 | 0 | 14,540,353 | 72,701.8 | 0.8518 |
| rusty_flac | 200 | 0 | 200 | 0 | 200 | 0 | 13,247,840 | 66,239.2 | 0.7761 |
| Python (soundfile 0.14.0 / libsndfile 1.2.2, golden blobs) | – | – | – | – | – | – | 17,069,292 | 85,346.5 | 1.0 |

\* read-back checks:
- `soundfile.info` on every Rust blob: 48,000 Hz, mono, subtype PCM_16 (0 anomalies).
- `soundfile.read(dtype=int16)` byte-identical to the source PCM stream for every
  blob of both crates (byte-identity, not just array equality).
- `StorageManager(base_path=<patched copy store>).retrieve()` on store COPIES with each
  crate's 200 blobs written into `flac_blob` (both crates): decoded text sha256 == golden
  `content_sha256` for 200/200 in both crates (full production decode path).

Both pure-Rust encoders produce SMALLER blobs than the Python encoder:
flacenc −14.8%, rusty_flac −22.4% of the Python total. Both round-trip losslessly
through libsndfile and through memdio's own `StorageManager.retrieve`.

## (ii) ONNX embeddings via `ort` — parity vs Python fastembed

- Model identity: fastembed `BAAI/bge-small-en-v1.5` → HF repo
  `Qdrant/bge-small-en-v1.5-onnx-Q`, file `model_optimized.onnx`
  (sha256 `51f1bd0addd6e859e42c2c8021a5e5461385bb676a649f4b269aa445449f2431`),
  tokenizer.json sha256 `d241a60d5e8f04cc1b2b3e9ef7a4921b27bf526d9f6050ab90f9267a1f9e5c66`.
  Python reference: fastembed 0.10.0 (onnxruntime 1.32.0); Rust: ort 2.0.0-rc.10 (ORT 1.22.0).
- Inputs/outputs (identical both sides): `input_ids`, `attention_mask`, `token_type_ids`
  int64 `[batch, seq]` → `last_hidden_state` float32 `[batch, seq, 384]`.
  Post-processing like fastembed: CLS (first-token) row + L2 norm.
- 50 short texts from the golden corpus; Python embedded as one batch, Rust one
  text per batch with no padding (mathematically identical under the attention mask).
- Cosine similarity (Rust vs Python), numpy cross-checked on the Python side:
  - **min 0.99999933**
  - **mean 0.99999972**
  - (max 0.99999987)

Semantic search in P1 needs exactly this path, and the gate holds: `ort` can run
the very ONNX model fastembed uses, with tokenizers-recreated inputs, and land
inside float-noise of the Python reference even across ONNX Runtime versions.

## Repo state checks

- Before: `git status` → only ` M status.md` (pre-existing), branch phase6-archive.
- After: this file is the only committed change (see `git show --stat HEAD`);
  `status.md` still the only other dirty file. No repo source touched; no writes to
  /root/memdio; golden originals untouched (sha256 re-verified above).

## What was NOT proven

- **PCM_24 / other encodings** and any non-FLAC formats: only PCM_16 mono 48 kHz
  FLAC (memdio's actual storage) was exercised. Nothing about v1/v2 legacy blobs.
- **ECC/metadata frames**: the golden signals include memdio's ECC payload, so ECC
  round-trips inside the samples, but no explicit test of ECC parameters or
  stream metadata (Vorbis comments, SEEKTABLE, PADDING) — libsndfile ignores them;
  a Rust-side reader is not being proposed here.
- **One machine only** (x86_64, single kernel/CPU): no cross-arch, no CI matrix.
- **No production-path performance benchmarking**: only functional encode/decode/
  parity. Throughput vs Python, cold-cache behaviour, memory ceilings, and the
  download-binaries fetch cost of ort are not quantified.
- flacenc block size 4096 + default config only; no tuning sweep. rusty_flac default
  compression level only. `par` (multithreaded) path of flacenc used with its defaults.
- `rusty_flac` 0.7.1 was released 2026-12-23 (same day, low download count) —
  long-term maintenance not assessed.
- ONNX: only bge-small-en-v1.5, only 50 short English sentences, CPU EP; no
  CUDA, no long-sequence truncation parity test, no batch>1 padding parity test.
- The ort path was run per-text; fastembed's batch>1 padding path on the Rust
  side was not exercised.

## Artifacts (all under /home/node/tmp/opencode/rust-spike2)

- `pcm/` 200 raw int16 source streams; `flac-flacenc/`, `flac-rusty_flac/` 200 each
- `out/manifest.json` (per-entry sizes + pcm sha256 + totals), `out/verify.json`
  (pass/fail tables), `out/sentences.json`, `out/py-embeddings.json`,
  `out/py-env.json`, `out/rust-embeddings.json`, `out/store-flacenc/`, `out/store-rusty_flac/`
- `scripts/prep.py`, `scripts/references.py`, `scripts/verify.py`
- `spike/` crate (`Cargo.toml`, `src/bin/flac_encode.rs`, `src/bin/ort_embed.rs`)
- `store-copy/index.db` (copy of golden store)
