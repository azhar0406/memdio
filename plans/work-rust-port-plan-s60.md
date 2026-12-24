# Rust port plan (s60)

Synthesis of s52 (feasibility spike), s53 (storage-format spec), s54
(write-path gating spike), and s55 (opt-in wiring findings). This document
plans the work; it does not start any port. No source is changed.

- Repo: `/home/node/work/memdio`, branch `phase6-archive`.
- Project license: **MIT** (`LICENSE`).
- Date: 2026-12-24. Author: developer agent (Task X).
- Source notes cited as `s52`, `s53`, `s54`, `s55` throughout, plus `s59`
  (Task W, the core-prototype that proved the codec end-to-end).

> **Note on Task W (rust-core-proto, s59):** `plans/work-rust-core-proto-s59.md`
> **now exists** and its results are folded in here (the prototype lives outside
> the repo at `/home/node/tmp/opencode/rust-core-proto/`; no repo source was
> changed). s59 proved the core codec end-to-end: **decode 3244/3244 rows
> byte-identical to Python**, **encode 214/214 PCM_16 samples identical**
> (49,391,040 samples, 0 diffs), **encode ~12 ms vs ~0.93 s per text** and
> **decode 54.3 s vs 66.3 s on 3,244 rows** (codec-only, not the full CLI).
> s59 selected **`rusty_flac` 0.7.1** (pinned exactly, behind a small
> FLAC-interface) and built on default rustc **1.100.1**, because
> `rusqlite 0.44` needs 1.89 and the repo's 1.85 pin could not be used (see
> §5). This plan's s59 citations update the note below; no prototype
> measurements are invented here.

---

## 1. Goal and scope

Bring memdio's hot path (read, search, decode) and eventually its write path to
a single Rust binary with no Python runtime, while keeping the on-disk format
byte-compatible and keeping the Python package as a fully functional fallback.

The port is justified by the **no-Python-runtime story** — single static
binary, ~3.3× lower RAM (358 MB Python process → ~10–20 MB read path, per
s52 §6), no interpreter/venv — **not** by the cold-start number, which s52 §3
showed is a SQL query-plan artifact (63.67 s → 0.0524 s with a pure-Python
subquery rewrite, already shipped in 0.3.2).

The s59 (Task W) core-prototype timed **only the codec** (FLAC encode/decode of
`flac_blob`), not the full CLI command, on the same host as s54 (x86_64 Xeon
E-2386G). Per-text **encode** was about **12 ms** in Rust vs about **0.93 s** in
Python (2,690.4 ms vs 198,836.3 ms over 214 golden texts; Rust ≈ 73.9× faster).
The **PCM_16** samples were **byte-identical** on **214/214** texts —
**49,391,040** samples compared, 0 mismatches — and the Rust-written FLAC blobs
read back equal in Python. **Decode** of the production copy was only **54.3 s**
(Rust) vs **66.3 s** (Python) over **3,244** rows. The reviewer's own snapshot
of the same store at review time held 3,250 rows (the production DB was being
modified concurrently, so the snapshot is not tied to a fixed version); the
measured 3,244-row copy is representative. Caveats: decode timings are
single-run (a contention-affected run reached 86.6 s), and W covered only FLAC/
PCM_16 mono 48 kHz v3 — no embeddings, concurrency, or other machine.

In scope: a Rust `memdio` crate ecosystem, a pip-hybrid wheel wiring
`MEMDIO_USE_RUST=1` into the codec path per s55 Option A, a standalone binary,
and a maturin PyPI wheel. Out of scope here: any actual code/port work.

## 2. What stays in Python

Per s52 §6 and s55 §5, the following remain Python unless a later phase
explicitly ports them:

- **REST API** (`memdio/api/`, FastAPI, 239+105+59 LOC, s52 §1) — `axum` is
  viable (s52 §2) but the API surface is thin glue; keep Python until a Rust
  binary is the primary distribution.
- **MCP server** (`memdio/mcp/`, 330+251 LOC, s52 §1) — stays in Python
  throughout P1–P3 (provisional, D-026 item 7). `rmcp` 3.17.0 is viable
  (s52 §2) but the protocol surface is large; not ported.
- **LLM fact extraction** (`memdio/core/llm.py`, 135 LOC) and **rerank**
  (`memdio/core/rerank.py`, 76 LOC) — external LLM/HTTP calls; no codec work,
  low port value.
- **preference/reinforcement** (`memdio/core/preference.py`, 403 LOC) —
  application logic, not a hot path.
- **validators** (`memdio/core/validators.py`, 55 LOC) and **ECC shim**
  (`memdio/core/ecc.py`, 25 LOC) — trivial, but depend on Python conventions.
- The **pure-Python MC3M fallback** (`memdio/core/multichannel.py`, 297 LOC)
  stays as the default `MEMDIO_USE_RUST`-unset path per s55 Option A.

## 3. Crate layout

Three crates, workspace-rooted under a new `rust/` directory (the existing
in-tree `memdio-rs/` cdylib stays as the Phase-1 binding target):

| Crate | type | role | source basis |
|---|---|---|---|
| `memdio-core` | `rlib` | storage layer: open store (rusqlite bundled), FTS5 search, brute-force cosine over embeddings, symphonia FLAC→signal decode, memdio-rs codec. Pure library, no Python. | s52 §4(a),(d) prove decode parity; s53 spec defines schema. |
| `memdio-py` | `cdylib` (pyo3) | Python binding exposing `encode_signal`/`decode_signal` MC3M callables + storage read API; wires `MEMDIO_USE_RUST=1` per s55 Option A. | extends current `memdio-rs/` (which today exposes only legacy MEM3, s55 §5). |
| `memdio-cli` | `bin` | standalone `memdio` binary: clap CLI, links `memdio-core` + `memdio-rs`, bundled SQLite, no Python. | s52 §5 proves a 5.6 MB static-ish binary links the rlib today. |

The existing `memdio-rs/` crate (`lib.rs`, `multichannel.rs`, `dsp.rs`, 2,463
LOC, parity-tested in CI per s52 §1) becomes the codec layer of `memdio-core`;
its `cdylib` target is reused by `memdio-py`.

## 4. Distribution options

### 4a. pip hybrid (MEMDIO_USE_RUST=1 wired per s55 Option A)
- The maturin wheel ships `memdio_rs_native` (already proven, s52 §5).
- s55 §5 Option A design: extend `memdio_rs/_loader.py` with an MC3M selector
  using `encode_to_signal_py`/`decode_from_signal_py` (native, byte-identical
  to Python `MultiChannelEncoder` per s55 §5); `memdio/core/multichannel.py`
  dispatches to the loader when `MEMDIO_USE_RUST=1`, falls back to pure Python
  otherwise. Storage format (MC3M v3 / SQLite schema) unchanged.
- Gate: the full T1–T7 test plan in s55 §5 (loader self-check, CLI subprocess
  byte parity on golden vectors, cross-decode, regression) must pass before
  this lands. This is a feature change, not a one-line import (s55 §5, §7).
- Default (`MEMDIO_USE_RUST` unset) stays pure Python — zero behavior change.

### 4b. pure-Rust binary via cargo install and brew
- `memdio-cli` bin: `cargo install memdio-cli` from crates.io (names `memdio`,
  `memdio-rs`, `memdio_rs`, `memdio-cli` are all free per s52 §5).
- Static musl target (`x86_64-unknown-linux-musl`, bundled SQLite, no glibc,
  no libpython) — s52 §5 calls this "the most attractive no-Python deployment."
- Homebrew formula for macOS distribution (s52 notes macOS wheels unbuilt).

### 4c. maturin wheel on PyPI
- Existing maturin wheel path proven (s52 §5: `memdio_rs-0.1.0-*.whl` manylinux
  x86_64). Extend the matrix to Linux aarch64 + macOS + Windows (s52 §5 notes
  these are unbuilt today).
- This is the wheel that 4a consumes: `pip install memdio[search]` pulls the
  pure-Python package; `pip install memdio_rs` pulls the native codec wheel.

## 5. MSRV decision

**Decision: raise the MSRV pin to 1.92.0, now, in a single step** (s60 decision 2,
D-026 item 2).

Reasoning (from s52 §2, §5 and s54 §crate-picks):
- Current pin is 1.85.0 (`rust-toolchain.toml`, s52 §2).
- `rusqlite` 0.44 needs **1.89**; `rmcp` needs **1.88**; `ort` needs **1.92**
  (s52 §2). All exceed the 1.85 pin — **so a phased pin (1.85 for P1, 1.92 for
  P2/P3) does not work**: even the read path (`memdio-core`, which opens the
  store through `rusqlite 0.44`) already needs 1.89. The raise is therefore a
  single step to 1.92.0 taken before the port starts, not a phased one.
- s54 found `ort 2.0.0-rc.10` (MSRV 1.81) is the newest non-yanked version
  fitting the 1.85 pin, but it pulls prebuilt ONNX Runtime 1.22.0 (vs Python
  onnxruntime 1.32.0) — a cross-runtime delta. Raising to 1.92 lets the port
  use `ort` 2.0.0-rc.15 (latest) and avoids pinning to an older rc.
- Host toolchain here is 1.100.1; s52 §2 confirms everything builds. The
  project guide permits raising the pin after an MSRV check (s52 §5).
- `flate2` (1.67), `pyo3` (1.83), `clap` (1.85), `axum` (1.80), `rusty_flac`
  (1.85) all fit under 1.92. `flacenc` declares no MSRV (treat as unknown,
  verify in CI — s52 §2).
- s59's core prototype confirms this choice: it built on default rustc
  **1.100.1** (not the 1.85 pin) precisely because `rusqlite 0.44` needs 1.89,
  so a 1.85-only P1 build was never attempted.

## 6. Dependency licenses

Project license: **MIT** (`LICENSE`). All proposed crates are MIT, Apache-2.0,
or MPL-2.0 — link-compatible with MIT. No GPL/AGPL anywhere (s52 §0). Table
compiled from s52 §2 and s54 (crate picks, re-verified on crates.io):

| Crate | Version | License | Compatible w/ MIT? | Source |
|---|---|---|---|---|
| `flate2` | 1.1.11 | MIT OR Apache-2.0 | yes | s52 §2 (already used by memdio-rs) |
| `symphonia` | 0.6.1 | MPL-2.0 | yes (file-level copyleft, link-compatible) | s52 §2, §4 decode proven |
| `flacenc` | 0.5.1 | Apache-2.0 | yes | s54 (round-trip proven, 200/200) |
| `rusty_flac` | 0.7.1 | Apache-2.0 | yes | s54 (round-trip proven, 200/200) |
| `rusqlite` (bundled) | 0.44.0 | MIT | yes | s52 §2 |
| `clap` | 4.6.10 | MIT OR Apache-2.0 | yes | s52 §2 |
| `rmcp` | 3.17.0 | Apache-2.0 | yes | s52 §2 |
| `axum` | 0.8.9 | MIT | yes | s52 §2 |
| `ort` | 2.0.0-rc.10/15 | MIT OR Apache-2.0 | yes | s54, s52 §2 |
| `tokenizers` | 0.23.2 | Apache-2.0 | yes | s54 |
| `serde_json` | 1.0.145 | MIT OR Apache-2.0 | yes | s54 |
| `hound` | 3.5.1 | Apache-2.0 | yes | s52 §2 (WAV fixtures) |
| `sqliteai-vector` (vendor ext) | 1.2.0 | Apache-2.0 | yes (bypassable with in-tree cosine) | s52 §0, §2 |
| in-tree `memdio-rs` | — | repo MIT | yes | s52 §1 |

OSV notes (s54): `flacenc` transitive `heapless` advisories predate the 0.7.x
rewrite (resolved 0.8.0, verify before pin); `ort` transitive `smallvec`
resolved to a non-affected version; `tokenizers` `paste` is an unmaintained
notice, not a vulnerability; `rusty_flac` clean.

## 7. Milestones and exit criteria

Phased after s52 §6 (P0 already shipped in 0.3.2):

| Milestone | Scope | Exit criteria | Evidence basis |
|---|---|---|---|
| **P0 — SQL fix** | materialize ANN scan as subquery + `ORDER BY v.distance` | 63.67 s → 0.0524 s, result set identical | **DONE** (shipped in 0.3.2, s52 §3, §6) |
| **P1 — Rust read path** | `memdio-core`: rusqlite open store, FTS5 search, brute-force cosine, symphonia FLAC→signal, memdio-rs decode. Ships read-only `memdio search/list/get`. | (a) decode byte-equal to Python on full golden corpus; (b) search returns same id set as Python; (c) single binary runs with no Python installed; (d) CI parity cell green. | s52 §4(a),(d): decode proven 5/5 and 3196/3196 byte-equal. Cosine over 3196×384 f32 = 54 ms (s52 §3). |
| **P2 — Rust write path** | FLAC encode with **exactly-pinned `rusty_flac` =0.7.1** (PROVISIONAL, D-026 item 3) behind a small FLAC-interface boundary so the encoder can be swapped without touching storage/codec layers. Ships `memdio encode`. Embedding generation (`ort` ONNX) is deferred to P3 (D-026 item 4). | (a) FLAC round-trip lossless through `StorageManager.retrieve` (s54: 200/200 for `rusty_flac` 0.7.1); (b) `rusty_flac` 0.7.1 source reviewed before the pin is final; (c) cross-format store readable by Python; (d) encoder_version stays 3, schema unchanged. | s54 §(i): `rusty_flac` 0.7.1 smaller than Python, 200/200 read-back. Source-review gate not yet closed (provisional). |
| **P2a — pip hybrid wiring** | s55 Option A: wire `MEMDIO_USE_RUST=1` into MC3M codec path. | s55 T1–T7 all pass: loader self-check, CLI subprocess byte parity on golden vectors, cross-decode, regression, docs corrected. | s55 §5 design + test plan. Native MC3M `encode_to_signal_py` byte-identical to Python (s55 §5). **Requires the native wheel (s60 §4c) to be published — a user-only step (new PyPI project name + token); the agent does not publish it.** |
| **P3 — standalone binary + ort embeddings** | No-Python `memdio-cli` bin, brew formula, wheel matrix; **`ort` ONNX embeddings using rc.15 with re-measurement** (PROVISIONAL, D-026 item 4). MCP (`rmcp`) and HTTP (`axum`) **stay in Python** (PROVISIONAL, D-026 item 7) — this milestone does not supply those surfaces. | (a) `cargo install memdio-cli` produces a working binary with no Python installed; (b) wheels for linux-x86_64, linux-aarch64, macOS, Windows; (c) embedding recall gate: identical top-5 on ~100 real queries vs Python before the no-Python binary ships (D-026 item 8) — cosine similarity alone is not acceptance. | s52 §5 (binary proven 5.6 MB); ort rc.15 re-measurement + recall gate pending (provisional). |

**Distribution order (s60 decision 5, D-026 item 5): pip-hybrid (P2a) first, standalone binary (P3) later.** `memdio-py` ships the Rust codec to existing Python users via the native wheel with no migration; the no-Python standalone binary follows in P3. P2a depends on P1+P2 (the codec must exist), so the order is P0 → P1 → P2 → P2a → P3.

## 8. Risks

1. **FLAC encoder stability** — both candidates are young (`flacenc` 2025-12-18,
   `rusty_flac` 2026-12-23, low download count per s54). Long-term maintenance
   unassessed; a stability/battery check is required before P2 pin (s52 §6,
   s54 "What was NOT proven").
2. **ort ONNX parity drift** — s54 measured min cosine 0.99999933 across 50
   short English texts on one ONNX Runtime version pair (Rust ORT 1.22.0 vs
   Python onnxruntime 1.32.0). No long-sequence truncation, no batch>1 padding,
   no CUDA, no non-English test (s54). Raising to `ort` rc.15 changes the
   runtime again — re-measure.
3. **MSRV churn** — raising to 1.92 may exclude Debian-stable / older distro
   users. The musl-static binary mitigates this for the CLI; the wheel users
   get a prebuilt native extension so MSRV only affects from-source builds.
4. **ANN at scale** — brute-force cosine is 54 ms at 3,196 rows (s52 §3) but
   unmeasured at 10k/100k. s52 §"NOT proven": nobody has measured the
   `sqliteai-vector` virtual table's own recall or the brute-force path beyond
   3,196 rows. P1 stays fine (~150 ms / 1.5 s projected) but must be measured.
5. **MC3M wiring is not a one-line import** — s55 §5, §7: production uses MC3M
   v3 (`memdio/core/multichannel.py`), while `_loader.py` only exposes legacy
   MEM3. P2a requires exposing/self-checking native MC3M callables, fallback
   adapters, and the full golden-vector parity suite.
6. **Windows/macOS untested** — s52 §"NOT proven": no build, no wheel, no CI
   matrix on those targets. P3 must establish them.
7. **Concurrency** — s52 §"NOT proven": all measurements single-process
   sequential. No load/concurrency testing on either path.
8. **Cross-runtime embedding delta** — semantic-search ranking could shift if
   Rust `ort` embeddings differ enough to change top-k order. s54's 0.99999933
   floor is tight but must be validated against recall, not just cosine.

## 9. Decisions the user must make

Resolved in D-026 (2026-12-24). Items (1), (2), (5) are the user's **final**
decisions; (3), (4), (6), (7), (8) are **provisional**, from the assistant's
recommendation, awaiting the user's confirmation.

1. **Proceed with the port at all? — FINAL: GO.** Port approved to start
   (D-026 item 1); closes s52 §6's conditional GO for the read+write paths.
2. **MSRV — FINAL: raise to 1.92 now, single step.** Raise the pin to **1.92.0**
   now (not phased); `rusqlite 0.44` needs 1.89 so a 1.85 P1 pin is not viable.
   See §5 (D-026 item 2).
3. **FLAC encoder — PROVISIONAL: `rusty_flac` 0.7.1 pinned exactly.** s54: both
   pass 200/200 round-trip; `rusty_flac` 78% of Python size. Pin exactly, behind
   a small FLAC-interface so the encoder can be swapped; review its source before
   the final pin (D-026 item 3).
4. **ort version — PROVISIONAL: defer to the binary phase, then rc.15 with
   re-measurement.** Choose `ort` 2.0.0-rc.15 in P3, re-measuring the
   cross-runtime embedding delta first (D-026 item 4).
5. **Distribution priority — FINAL: pip-hybrid (4a) first, standalone binary
   (4b) later.** Pip-hybrid (s55 Option A, milestone P2a) ships before the
   standalone binary (P3) (D-026 item 5).
6. **Keep `sqliteai-vector` or in-tree cosine — PROVISIONAL: in-tree cosine.**
   Keep the brute-force in-tree cosine, bypassing the Apache-2.0 vendor
   extension; revisit an ANN index near 20k rows (D-026 item 6).
7. **Port MCP/HTTP (P3) or leave them Python — PROVISIONAL: leave them Python.**
   `rmcp`/`axum` stay in Python (D-026 item 7).
8. **Accept the cross-runtime embedding delta? — PROVISIONAL: only after a
   recall test.** Accept the `ort`/Python delta only after identical top-5 on
   ~100 real queries, before the no-Python binary ships (D-026 item 8).

## 10. Source-note citations

All measurements and claims above cite only:
- **s52** (`plans/work-rust-port-feasibility-s52.md`): inventory, crate map,
  cold-start/production-size measurements, compatibility proof, packaging,
  estimate/order/go-no-go, what was NOT proven.
- **s53** (`plans/work-storage-format-spec-s53.md`): on-disk SQLite schema,
  pragmas, FTS5, memory_relations, memdio_meta, FLAC blob format, embeddings.
- **s54** (`plans/work-rust-write-path-gating-s54.md`): FLAC encode round-trip
  (flacenc/rusty_flac 200/200), ort ONNX embedding parity (min cosine
  0.99999933), crate picks/OSV, what was NOT proven.
- **s55** (`plans/work-rust-optin-wiring-s55.md`): opt-in is not wired (never
  was), Option A design + T1–T7 test plan, Option B docs correction, recommendation.
- **s59** (`plans/work-rust-core-proto-s59.md`, Task W): core codec end-to-end —
  decode 3244/3244 byte-identical to Python, encode 214/214 PCM_16 identical
  (49,391,040 samples), encode ~12 ms vs ~0.93 s per text, decode 54.3 s vs
  66.3 s on 3,244 rows (codec-only, not the full CLI); selected `rusty_flac`
  0.7.1, built on rustc 1.100.1.

No measurements were invented by this plan. The Task W / s59 core-prototype
results (folded in at the top of this document) come from
`/home/node/tmp/opencode/rust-core-proto`, which is outside the repo; the repo
source was not changed.
