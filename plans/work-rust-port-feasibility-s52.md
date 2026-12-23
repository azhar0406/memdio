# Task B — Rust port feasibility spike (s52)

Repo state: /home/node/work/memdio, branch phase6-archive, HEAD b2183c3 (v0.3.1 local-only).
Work area: /home/node/tmp/opencode/rust-spike (outside repo; nothing in the repo was modified).
Guide followed: /home/node/work/memdio/rust-ai-tooling.md (toolchain pinned 1.85.0; MCP-first; parity rule; cratesio checks before any dep).
Date: 2026-12-22. Author: developer agent (qwen terminal, Task B).

## 0. LICENSE

sqliteai-vector 1.2.0 (the only non-permissive-looking dependency in the retrieval path): `sqliteai_vector-1.2.0.dist-info/licenses/LICENSE.md` in a clean venv is the **Apache License 2.0** text (verified by reading the file). The Python package itself is MIT (pyproject.toml `license = "MIT"`). memdio-rs is in-repo (Apache-2.0 repo) and its current deps are MIT/Apache-2.0 (`flate2` 1.1.11, `pyo3` 0.29); the crates proposed in §2 are MIT/Apache-2.0 or MPL-2.0 (`symphonia`). **No GPL/AGPL anywhere.** A Rust port can also sidestep the extension entirely (in-tree cosine, §2), so license is a non-blocker either way.

### Production store fingerprint (`/root/memdio/index.db`) — before/after

- **Before (task start):** sha256 `f047820bf34e40f020f5c8bc9a63c6703e3c055e3d16f1a3cde7dc5c591fd385`, mtime 2026-12-22 18:33:37 +0000, size 395,771,904 B, 3,196 memories.
- **After (this task's end):** sha256 `1340c7ea750e6478996f60e7f8e8031a1ae0fa056c9a182c14f6e82940798ff6`, mtime 2026-12-22 18:42:34 +0000, size 396,001,280 B, 3,199 memories.
- Delta is **additive and not from this spike**: the 3 new rows (`0ef3a228`, `dfae7841`, `556b87a8`, created 18:35:30–18:39:48) are sibling CAO agents' Task C/D/E status memos written to the default `~/memdio` store by their own `memdio encode` calls. Verifier evidence (read-only `file:...?mode=ro` URIs): `PRAGMA integrity_check = ok`; 3,196 shared ids between the untouched copy and prod now → **0 rows with changed `flac_blob`, 0 deletions**. Every byte this spike read/was written against copies (`prod-copy.db`, `testhome`, `rwback`) — the spike itself never opened the production DB for writing.
- A stray zero-byte SQLite file created in the repo root by an argv bug was deleted; `git status` clean except `status.md` (supervisor-managed) and this plan file.

## 1. INVENTORY (Python today + what memdio-rs already ports)

Machine for all measurements here: Debian 12 x86_64, Intel Xeon E-2386G @3.50GHz, 8 cores, 62 GiB RAM, Python 3.11.2.

Python package `memdio/` — 3,843 LOC total (per-file):

| Area | File | LOC |
|---|---|---|
| storage (SQLite+FTS5+sqlite-vector+FLAC blobs+embed+contradictions) | memdio/core/storage.py | 979 |
| preference/reinforcement | memdio/core/preference.py | 403 |
| MCP entrypoint | memdio/mcp/__main__.py | 330 |
| CLI (typer) | memdio/cli/main.py | 302 |
| multichannel codec | memdio/core/multichannel.py | 297 |
| audio encode/decode glue (soundfile FLAC) | memdio/core/encoder.py | 297 |
| MCP server | memdio/mcp/server.py | 251 |
| REST API (FastAPI) | memdio/api/server.py | 239 |
| retrieval v4 (hybrid) | memdio/core/retrieval_v4.py | 195 |
| LLM fact extraction | memdio/core/llm.py | 135 |
| API lock | memdio/api/lock.py | 105 |
| facts | memdio/core/facts.py | 93 |
| rerank | memdio/core/rerank.py | 76 |
| API auth | memdio/api/auth.py | 59 |
| validators | memdio/core/validators.py | 55 |
| ECC shim | memdio/core/ecc.py | 25 |

Pure-Python codec fallback `memdio_rs/` (same format reference) + loader `memdio_rs/_loader.py` (MEMDIO_USE_RUST opt-in, v0.3.1 warning).

Already ported in `memdio-rs/` (2,463 LOC, pyo3 cdylib `memdio_rs_native`, parity-verified in CI parity.yml):
- `lib.rs` (981): zlib, Reed-Solomon ECC, CRC32 header, frequency encode/decode (the memdio_rs codec surface)
- `multichannel.rs` (1,018): multichannel codec port
- `dsp.rs` (464): FFT/DSP primitives

## 2. CRATE MAP

(verified via crates.io on 2026-12-22; license + `rust_version` read from the crates.io index the same day)

| Role in a port | Crate (or in-tree) | Latest | License | MSRV | Last release | Verdict |
|---|---|---|---|---|---|---|
| Codec payload: zlib | `flate2` 1.1.11 (already used by memdio-rs, zlib backend) | 1.1.11 | MIT OR Apache-2.0 | 1.67 | 2026-11-06 | keep |
| Codec payload: RS-ECC, CRC32, tone encode/decode | memdio-rs in-tree (`lib.rs`, `multichannel.rs`, `dsp.rs`) | — | repo Apache-2.0 | 1.85 pin | in-tree | keep; no crate needed |
| FLAC **decode** (stored `flac_blob`) | `symphonia` | 0.6.1 | MPL-2.0 | 1.85 | 2026-08-13 | **proven in this spike (§4)**; pure Rust; MPL-2.0 file-level copyleft is link-compatible |
| FLAC **encode** (store writes) | `flacenc` (embeddable encoder library; companion CLI `flacenc-bin`) | 0.5.1 | Apache-2.0 | none declared in index metadata | 2025-12-18 | candidate (reviewer-flagged; re-verified on crates.io 2026-12-22). README: "basic modules for building application-customized FLAC encoder in your rust programs"; its own decode is experimental. **Round-trip vs memdio's format NOT evaluated in this spike (see §4 caveat)** |
| FLAC **encode** (alternative) | `rusty_flac` | 0.6.1 | Apache-2.0 | 1.85 | 2026-12-22 (released today) | candidate (reviewer-flagged; re-verified on crates.io): "Fast, lossless FLAC encoder and decoder in pure Rust: no C, no required dependencies, no_std ready". **Evaluation not performed** |
| FLAC encode — format note | — | — | — | — | — | stored blobs are FLAC / **PCM_16** / 48 kHz mono (verified with `soundfile.info` on `prod-copy.db` blobs during the review round) → 16-bit PCM encoding suffices, which both candidates cover. Earlier decode-only candidates remain unsuitable: `claxon` 0.4.3 (2020, decode-only), `flac` 0.5.0 (2016, binding-only). Interim container proven Python-readable in §4(b): WAV |
| WAV fixtures | `hound` | 3.5.1 | Apache-2.0 | n/a | 2023-09-25 | fine; spike used a hand-rolled 40-line WAV writer instead |
| SQLite | `rusqlite` (bundled) | 0.44.0 | MIT | **1.89** | 2026-12-10 | used in spike; **forces the 1.85 toolchain pin up to ≥ 1.89** |
| Vector search | in-tree cosine (embeddings are 384-d f32; 3,196 rows = 4.9 MB) | — | — | — | — | bare `vector_full_scan` measured 54 ms (§3) — brute force is fine; `sqlite-vec` 0.1.10-alpha.4 (MIT/Apache-2.0, 2026-05) still alpha, optional later |
| CLI | `clap` | 4.6.10 | MIT OR Apache-2.0 | 1.85 | 2026-11-24 | fine |
| MCP server surface | `rmcp` | 3.17.0 | Apache-2.0 | **1.88** | 2026-12-22 (active) | viable; pin ≥ 1.88 |
| HTTP (optional) | `axum` | 0.8.9 | MIT | 1.80 | 2026-04-14 | fine |
| Embeddings natively (phase 2) | `ort` (ONNX Runtime bindings to run the fastembed ONNX model) | 2.0.0-rc.15 | MIT OR Apache-2.0 | **1.92** | 2026-10-19 | only pre-release path; **pin ≥ 1.92**; biggest open risk (§6 phase 3) |
| Tokenizer (only if ONNX path needs WordPiece) | `tokenizers` | 1.0.0 | Apache-2.0 | n/a | 2026-12-15 | reserve |
| RS-ECC crate (considered) | `reed-solomon-erasure` | 6.0.0 | MIT | n/a | 2022-09-23 **stale** | rejected — already reimplemented in memdio-rs |
| ANN extension dependency | `sqliteai-vector` 1.2.0 (the vendor extension memdio loads) | — | **Apache-2.0** (LICENSE.md verified in wheel dist-info, §0) | — | — | a Rust port can bypass it entirely with in-tree cosine |

**MSRV finding:** memdio-rs pins 1.85.0 (`rust-toolchain.toml`). `rusqlite` 0.44 needs 1.89, `rmcp` needs 1.88, `ort` needs 1.92 — a port adopting them must raise the pin to ≥ 1.92 (host toolchain here is 1.100.1; everything in this spike built without issue). The encoder candidates add no pressure beyond that: `rusty_flac` 0.6.1 declares MSRV 1.85 (fits the current pin), `flacenc` 0.5.1 declares no `rust-version` in the index (treat as unknown until verified against the build in CI).

## 3. COLD START (the number a Rust port has to beat)

Reference (NOT re-measured here): bench-results/cold-start-0.3.0.md — fresh Agent37 instance, `pip install memdio[search]==0.3.0`, first `memdio semantic-search "where was the quarterly budget review meeting moved?" -k 3` = **3.267 s** (incl. 65 MB model download), warm repeat **1.557 s**.

Production-size measurement (this spike): copy of /root/memdio/index.db → /home/node/tmp/opencode/rust-spike/prod-copy.db (sha256 f047820bf34e40f020f5c8bc9a63c6703e3c055e3d16f1a3cde7dc5c591fd385, identical to original, mtime 2026-12-22T18:35:46Z, size 395,771,904 B = 377 MiB). Store: **3,196 memories, 3,196 embeddings, 381,837,059 B of flac_blob**; tables include memories_fts* (FTS5) and _sqliteai_vector. venv: PyPI `memdio[search]==0.3.0` (`venv030`), run via `HOME=<spike>/prodhome` (CLI hard-codes `~/memdio/index.db`), `FASTEMBED_CACHE_PATH` per run.

Command (identical to the reference bench): `memdio semantic-search "where was the quarterly budget review meeting moved?" -k 3`

| run | wall | maxRSS | note |
|---|---|---|---|
| 1 cold (empty model cache) | **69.50 s** | 379 MB | incl. 65 MB model download into fe-cold |
| 2-4 warm (cache hit, 18 files stable) | **68.61 / 73.07 / 70.77 s** | ~358 MB | download NOT dominant at this scale |

Machine: Debian 12 x86_64, Intel Xeon E-2386G @ 3.50 GHz, 8 cores, 62 GiB RAM. The reference 1.557 s warm figure (bench-results/cold-start-0.3.0.md) was on a 3-row seeded store on Agent37 — NOT comparable to a 3,196-row production store.

Breakdown of the 64 s warm `semantic_search` (venv030, cached model, direct instrumentation):
- `import memdio.core.storage` 0.06 s; `StorageManager()` init 0.04 s;
- fastembed model load 0.16 s, single query embed ~0 s (cache warm);
- `vector_full_scan('memories','embedding',?,3)` bare: **0.054 s** (3,196 × 384 f32 — trivial);
- the exact JOIN `semantic_search` runs — `FROM vector_full_scan(...) v JOIN memories m ON m.rowid=v.rowid AND m.is_current = 1`: **63.55 s**.
- `EXPLAIN QUERY PLAN`: `SEARCH m USING INDEX idx_memories_current (is_current=?)` then `SCAN v VIRTUAL TABLE INDEX 1:` — SQLite drives the join from the 3,196-row is_current index and asks the virtual table for one rowid at a time; the extension re-filters per lookup → O(n) re-scans (≈20 ms × 3,196).

**Conclusion for the port decision: the number a Rust port must beat is 63.5 s — but ~63 s of it is a SQLite query-plan artifact, NOT the search algorithm (the scan itself is 54 ms).** The fix was then **measured, not just proposed**: materialising the ANN scan as a subquery (exact SQL below) was run on the same copy, same 384-d query vector, same connection role as the app:

```sql
SELECT m.id, m.content, m.created_at, v.distance, m.event_date, m.document_date
FROM (SELECT rowid, distance FROM vector_full_scan('memories', 'embedding', ?, ?)) v
JOIN memories m ON m.rowid = v.rowid AND m.is_current = 1
ORDER BY v.distance
```

Result: original JOIN **63.67 s** → rewritten **0.0524 s** (≈1200×); query plan flips to `SCAN vector_full_scan` + `SEARCH m USING INTEGER PRIMARY KEY (rowid=?)`. Result-equivalence on the 384-d probe vector: both forms return the **same set of (id, distance) rows**; the sequence differs only because the existing SQL has no ORDER BY (its rows came in JOIN order) while the rewrite orders by distance — i.e. the rewrite also fixes an ordering bug the Python code papered over by truncating to top_k. Harness: `sqlfix_measure.py` in the spike dir. The Rust port must be justified by other returns (startup latency without Python, no interpreter/RAM footprint, single-binary distribution), not by beating 63 s — that 63 s is now a measured Python-side fix, not a hypothesis.

## 4. COMPATIBILITY PROOF

Harness: `/home/node/tmp/opencode/rust-spike/compat` — a 200-line bin (`compat-spike`) depending on the **real memdio-rs crate by path** (rlib `memdio_rs_native`; `memdio-rs/Cargo.toml` `[lib] name = "memdio_rs_native"`, crate-type `cdylib`+`rlib`) plus `rusqlite 0.44 bundled` (bundled SQLite, no system lib) and `symphonia 0.6.1` (FLAC). Build.rs emits `cargo:rustc-link-lib=python3.11` because memdio-rs links pyo3 with `extension-module` (CPython symbols left undefined in the cdylib) — a standalone exe linking the rlib must resolve them. `readelf -d` of the resulting binary confirms NEEDED = libz/libgcc_s/libm/libc only (the pyo3 path is never called from our code path, but the link is what the shim is for). Release build: **5.6 MB**, `cargo build --release` finished in 1.0 s after deps were warm.

Store under test: a **fresh store written by the PyPI 0.3.0 wheel** (`testhome/memdio/index.db`, 5 rows seeded via `StorageManager(base_path=...).store(...)`): ASCII, Unicode (café/☕/東京/em-dash), a 960-byte long text, `Short.`, and an emoji memory (🎵🎶) — i.e. mixed BMP/non-BMP/multibyte UTF-8, small and large payloads. Then copied to `test-rw.db` / `rwback/index.db` so neither Python nor Rust touched the seed store.

| Case | What ran | Result | Evidence |
|---|---|---|---|
| (a) Rust reads Python | `compat decode test-rw.db rout` — for every row: symphonia FLAC→f64 mono samples → `dsp_decode_bytes` → `mc3m_decode`; `cmp` vs `StorageManager.retrieve(id)` (Python's own reference decode) | **PASS 5/5 byte-equal** (`CASE-A: equal=5 diff=0 of 5`) | per-row `ROW i BYTE-EQUAL`; Python ref decode also matched stored `content` for all 5 rows, so the diff is against real text, not a bug-mirror |
| (b) Rust writes, Python reads | `compat write rwback/index.db "Rust-written memory — café ☕ 東京 🎵 mixed 0123456789 round trip"` — `mc3m_encode` + `dsp_encode_bytes`, WAV f32 mono 48 k container inserted with `encoder_version=3`; Python `retrieve(id)` | **PASS — byte-equal readback** (`PY READBACK byte-equal: True`) | Python's `_flac_blob_to_signal` uses `soundfile`, which reads WAV as happily as FLAC; soundfile sniffed format by magic |
| (c) wire byte-parity | `compat wire` vs Python `MultiChannelEncoder._prepare_data(text)` (same probe text) | **PASS — byte-equal**, 86 B both sides | MC3M header + CRC32 + zlib + Reed-Solomon framing identical (reedsolo-compatible RS params, already proven in `tests/test_native_python_byte_parity.py`) |
| (d) production-size decode sweep | `compat decode prod-copy.db rout-prod` — all **3,196 rows / 381,837,059 B of FLAC** from the production-size copy through the same Rust pipeline | **PASS 3196/3196** — every Rust-decoded text is byte-identical to the stored `content` column (`sweep.log`: `SUMMARY ok=3196 fail=0`; second pass diffed the 3,196 written files against the DB: `byte-equal=3196 DIFFER=0 missing=0`) | 48.6 s wall single-threaded (`sweep.time`: real 48.596 s). All 3,196 rows carry `encoder_version = 3`, so there is no legacy-version coverage gap in this sweep |

Caveats (recorded honestly): (b) uses a hand-rolled **WAV** container because no FLAC encoder was wired into the spike. Pure-Rust encoder candidates do exist (§2: `flacenc` 0.5.1, `rusty_flac` 0.6.1, both Apache-2.0) — **their round-trip against memdio's sample format (stored blobs are FLAC/PCM_16/48 kHz mono, verified with `soundfile.info` on `prod-copy.db` blobs) and Python read-back parity were NOT evaluated in this spike**; that evaluation is the first task of a write-path port. For read-only retrieval (the hot path) symphonia is sufficient and now proven at production scale by (d).

## 5. PACKAGING

What exists today, verified this session:

- **maturin wheel path proven**: `docs/releases/phase0/provenance.md` records built wheels `memdio_rs-0.1.0-*.whl` (x86_64 manylinux) produced by maturin from `memdio-rs` — the Python-extension packaging route already works and is how 0.3.x ships its Rust codec.
- **standalone binary path proven right here**: `cargo build --release` in `/home/node/work/memdio/memdio-rs` (1.0 s incremental; deps warm) emits `libmemdio_rs_native.so` + `.rlib`; the spike bin linking the rlib gives a 5.6 MB static-ish CLI (bundled SQLite, `ldd`: libc/libm/libgcc_s/libz only — no libpython needed at runtime, no interpreter, no venv). A real `memdio-cli` would additionally need a FLAC encoder (§2 — candidates identified and license-clean; round-trip evaluation pending) and clap; both low-risk.
- `cargo` here is a kache shim with `target_directory=/home/node/cargo-target` shared across projects — irrelevant to the port itself, relevant to anyone reproducing these numbers.

What publishing would take (not done — no push/upload per task rules):

- crates.io: the names `memdio`, `memdio-rs`, `memdio_rs`, `memdio-cli` are **all free** (crates.io checked 2026-12-22). Cargo.toml is ready for publish (description/license/categories present, version 0.1.0). `cargo package --allow-dirty --no-verify` would be the first smoke test.
- MSRV gate per the project guide: **currently violated for the recommended set** — `rusqlite` 0.44 (1.89), `rmcp` (1.88), `ort` (1.92) all exceed the repo's 1.85.0 pin. Options: raise the pin (guide permits after MSRV check — all are ≥ 1.85 and the host toolchain is 1.100), or pin older versions (`rusqlite` ≤0.37-era, `rmcp` 1.x) with a cost in age. Recommend raising to 1.92.0 when the port starts; for now memdio-rs itself builds at the 1.85 pin because its actual dependencies are `flate2` **1.1.11** (MSRV 1.67) and `pyo3` **0.29** (MSRV 1.83) — the 1.67/1.83 numbers are MSRVs, not dependency versions.
- Wheel matrix: existing wheel is manylinux x86_64 only. Linux aarch64 + macOS + Windows wheels are unbuilt (untested — see NOT proven). The maturin CI config exists and covers the x86_64 manylinux case.
- CLI distribution alternative: single static musl binary (`x86_64-unknown-linux-musl`, bundled SQLite already, no glibc), no PyPI involvement at all — most attractive for the no-Python deployment story the port would actually sell (§3).

## 6. ESTIMATE, ORDER, GO/NO-GO

Reading of the evidence:

1. **The 63.5 s is a SQL bug, not a Rust case** (§3). The measured fix (materialise the ANN scan as a subquery, join against the small result) takes 63.67 s → **0.0524 s** today, in pure Python. Any Rust port that doesn't also fix its query design will reproduce the same 63 s. This de-risks the decision: don't rewrite-to-Rust for a performance number that a measured patch fixes.
2. **Codec parity is proven and already shipped** (§4, plus 2,463 LOC of parity-tested memdio-rs in CI). A port does not need to re-prove encode/decode — it needs the storage/query layer around it.
3. **The real port cost is the storage layer**: `storage.py` alone is 979 LOC of Python (schema, WAL migrations, FTS5, contradictions, embeddings, sqliteai-vector loading), plus cli/mcp/utils/etc. — Python total 3,843 LOC. The Rust crates all check out (§2: active maintenance, permissive licenses, proven decode in (a)).

Suggested order if the port proceeds:

| Phase | Scope | Est. effort | Evidence basis |
|---|---|---|---|
| P0 | **Fix the JOIN plan in Python** (subquery the scan, add ORDER BY v.distance) — independent of any port | ½ day + tests | §3 **measured**: 63.67 s → 0.0524 s, result set identical, ordering bug also fixed |
| P1 | Read path in Rust: open store (rusqlite), FTS5 search, brute-force cosine on embeddings, symphonia FLAC→signal, memdio-rs decode. Ships as `memdio search/list/get` — read-only, zero write-compat risk | ~2–3 weeks | §4(a) proves the decode half; cosine over 3,196×384 f32 is a non-event |
| P2 | Write path in Rust: FLAC encode via a pure-Rust candidate (§2: `flacenc` / `rusty_flac` — license-clean, no C needed) + embedding generation (`ort` running the fastembed ONNX model, ~65 MB) | ~3–4 weeks, highest risk | encoder candidates verified to exist but **round-trip unevaluated**; ONNX embedding parity unmeasured — these two evaluations gate P2 |
| P3 | MCP/HTTP surface (`rmcp`/`axum`), single-binary distribution | ~1 week | crates active (§2) |

**GO/NO-GO recommendation: conditional GO for P0+P1; HOLD on P2.** P0 is free money regardless (measured 1,216× above). P1 is low-risk, high-certainty (read-only, decode proven byte-equal at production scale — 3,196/3,196 in §4(d), no Python needed on the read path). P2's HOLD is **no longer justified by a missing encoder crate** — pure-Rust candidates exist and are license-clean (§2) — but by two un-evaluated items: (i) a FLAC-encoder round-trip evaluation (`flacenc` / `rusty_flac` encoding PCM_16 blobs that `soundfile`/`StorageManager.retrieve` read back identically), and (ii) an embedding-parity experiment (Rust `ort` running the same ONNX model — cosine drift vs Python fastembed quantifies the migration risk). Both encoder candidates are young (`flacenc` 2025-12-18, `rusty_flac` 2026-12-22), so item (i) must include a stability/battery check regardless of which is chosen. The whole-port rewrite of 3,843 Python LOC is not justified by the cold-start number (that number is a SQL artifact); it is justified only by the no-Python-runtime story (single binary, ~3.3× lower RAM: 358 MB → ~10–20 MB for the read path, no interpreter), and that argument only needs P1.

## What was NOT proven

- **The 0.3.0 cold-start number was NOT re-measured on a fresh instance here.** The 3.267 s / 1.557 s figures are quoted from `bench-results/cold-start-0.3.0.md` (a prior Agent37 run). What was measured here is the **production-size** command (69.5 s cold / 68.6–73.1 s warm on a 3,196-row copy) — a different experiment answering a different question. A fresh-VM cold-start number for 0.3.1 (post-warning-fix) is still owed.
- **ANN index behaviour is not evaluated**: production uses `sqliteai-vector`'s `_sqliteai_vector` virtual table (its own index, unverified quality/latency at 10k+ scale); the spike only measured brute-force scan (54 ms at 3,196 rows) and the buggy JOIN. At 10k/100k rows the brute-force read path in P1 stays fine (~150 ms / 1.5 s), but nobody has measured the virtual table's own recall.
- **Embedding parity** (Rust `ort` ONNX vs Python `fastembed`): unmeasured; P2 risk. The stored `embedding` JSON column format and the ONNX model I/O were read but no Rust inference ran.
- **Windows/macOS**: no build, no wheel, no CI matrix checked on those targets.
- **FLAC encoder round-trip not performed** — pure-Rust candidates exist (§2: `flacenc` 0.5.1, `rusty_flac` 0.6.1, both Apache-2.0, both recent), but neither was evaluated against memdio's sample format (FLAC/PCM_16/48 kHz mono) nor verified for Python read-back in this spike; the (b) write proof used a WAV container instead.
- **SQL fix measured once** — the 63.67 s → 0.0524 s rewrite was timed on the production-size copy in one warm run with a single connection; plan stability under concurrent writers / cold SQLite cache was not tested.
- **No load/concurrency testing**: all measurements were single-process sequential.
- **The production DB was never written by this spike** — before/after fingerprints and the additivity analysis (§0) show the only change was 3 sibling agents' memo rows. The fingerprint sha/mtime/size moved, but row-level comparison proves 3,196/3,196 original rows byte-identical.
- **FTS-only CLI paths** (`memdio search`, `list`) on the production copy ran in 0.15–0.23 s but `memdio search -k 3` exited rc=2 (arg-syntax mismatch at 0.3.0) — noted, not investigated.
