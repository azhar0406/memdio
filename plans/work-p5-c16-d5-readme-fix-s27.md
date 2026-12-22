# work-p5-c16-d5-readme-fix-s27 — D5 documentation over-claim fix (`memdio-rs/README.md`)

**Date:** 2026-12-18 · **Task:** Phase 5 C16 D5 — narrow the stale PyO3 module/API/wheel
claims in `memdio-rs/README.md` only. No commit, no push, no source/test edits, no benchmark.

## Scope compliance

- Edited **only** `memdio-rs/README.md`.
- `memdio_rs/__init__.py` untouched this task (concurrent ECC-fix edit by another dev;
  still shows ` M` from that work, not this one).
- Evidence basis: `plans/work-p5-c16-d5-export-scope-s27.md` §5–§7 (documentation
  over-claim is the only genuine D5 defect; recommendation §7 option (a) = narrow
  `README.md:12-13,18,33` to name `memdio_rs_native` and state the fallback mirrors only
  the loader codec subset).

## Hashes

| State | sha256 (`memdio-rs/README.md`) |
|---|---|
| before (HEAD, 77 lines) | `fbf6e9ee8eac2390bfd0f226dd2892fc83473f70eb5df6ad831d1d9014449896` |
| after (fix1, 77 lines) | `f5c67967dc6ef31e83bdeecaa4d47cebb0ec026962e5ceadb4cadd215d77dea2` |
| **corrected live (fix2, 79 lines)** | **`2f99c7adf722d2f0b97b7f249490cfe73948ded58b11a87873b2c6e218d284c8`** |

## Authority checked before editing (live, read-only)

- `memdio-rs/Cargo.toml:1-3` — `[package] name = "memdio-rs"` drives the maturin
  **wheel/distribution name** → `memdio_rs-*.whl` (dashes → underscores). `[lib] name =
  "memdio_rs_native"` (`:13-15`) controls only the **import module**, never the wheel name.
  (The prior line claiming `[lib] name` derives the wheel name was an error; corrected at s29.)
- `memdio-rs/src/lib.rs:686-687` — `#[pymodule] fn memdio_rs_native(...)`; the `m.add_*`
  body at `lib.rs:688-733` is the strict superset (`mc3m_*`, `dsp_*`,
  `encode_to_signal_py`/`decode_from_signal_py`, `MultiChannelEncoder`, `MC3M_*`/`DSP_*`,
  `*_py` aliases).
- `memdio_rs/_loader.py:56-70` — the loader contract binds exactly
  `HEADER_MAGIC, HEADER_SIZE, SEGMENT_LENGTH, SAMPLE_RATE, crc32, decode, ecc_decode,
  ecc_encode, extension_version, header_magic, encode, zlib_compress, zlib_decompress`.
- Root `pyproject.toml:63-64` — wheel ships `packages = ["memdio", "memdio_rs"]`; the
  native module is distributed as `memdio_rs-*.whl` (from `[package] name`), whose payload is
  the `memdio_rs_native/` package (`[lib] name`). (The earlier `memdio_rs_native-*.whl`
  distribution name was an error, corrected at s29.)

## Exact diff (git diff -- memdio-rs/README.md, captured 2026-12-18)

```diff
diff --git a/memdio-rs/README.md b/memdio-rs/README.md
index bdb86eb..5102cbd 100644
--- a/memdio-rs/README.md
+++ b/memdio-rs/README.md
@@ -9,13 +9,21 @@ with a safe pure-Python fallback.
 
 - `memdio-rs/src/lib.rs` — Rust crate source. Pure Rust reimplementation of the
   memdio codecs (no external audio stack; uses `flate2` for zlib and
-  `reed-solomon-erasure` for RS(255, 223) ECC). Exposes a PyO3 module
-  `memdio_rs` with the same function names as the pure-Python fallback.
+  `reed-solomon-erasure` for RS(255, 223) ECC). Exposes a PyO3 module named
+  `memdio_rs_native` (the `[lib] name` in `memdio-rs/Cargo.toml`; renamed from
+  `memdio_rs` so the extension can never shadow the Python package below).
 - `memdio-rs/bench/benchmark.rs` — Criterion benchmarks (encode/decode/roundtrip
   latency, throughput, zlib/ECC/crc32 microbenchmarks).
 - `memdio_rs/` (Python package, at repo root) — dependency-light pure-Python
   reference implementation used when the compiled extension is unavailable or
-  `MEMDIO_USE_RUST` is unset. Same public API as the Rust extension.
+  `MEMDIO_USE_RUST` is unset. Not the same public API: the native module is a
+  strict superset (adds `mc3m_*`, `dsp_*`, `encode_to_signal_py` /
+  `decode_from_signal_py`, `MultiChannelEncoder`, `MC3M_*` / `DSP_*` constants
+  and `*_py` aliases — see the `#[pymodule]` body in `memdio-rs/src/lib.rs`),
+  while this fallback mirrors only the codec subset that `memdio_rs/_loader.py`
+  binds (`zlib_compress`/`zlib_decompress`, `ecc_encode`/`ecc_decode`, `crc32`,
+  `encode`/`decode`, `extension_version`, `header_magic`, `HEADER_MAGIC`,
+  `HEADER_SIZE`, `SAMPLE_RATE`, `SEGMENT_LENGTH`).
 - `memdio_rs/_loader.py` — single import point: picks the compiled extension
   under the `MEMDIO_USE_RUST=1` opt-in, otherwise the pure-Python fallback.
 - `memdio_rs/benchmark.py` — codec round-trip benchmark (latency/throughput/peak
@@ -30,7 +38,7 @@ Requires Rust (rustc/cargo) and maturin.
 
 ```bash
 cd memdio-rs
-maturin build --release        # produces target/wheels/memdio_rs-*.whl
+maturin build --release        # produces target/wheels/memdio_rs_native-*.whl
 maturin develop --release      # install into the active venv (editable)
 ```
```

(Verbatim `git diff` output; the `index` line and context are as produced by git.)

> **CORRECTION (s29):** The `-memdio_rs-*.whl` / `+memdio_rs_native-*.whl` hunk above
> (`README:41`) was **introduced in error**. `maturin` names the wheel from
> `[package] name = "memdio-rs"` (`memdio-rs/Cargo.toml:2`), never from
> `[lib] name = "memdio_rs_native"` (`:13-15`), so the correct build comment stays
> `target/wheels/memdio_rs-*.whl`. The fix2 task (`plans/work-p5-c16-d5-export-scope-fix-s27.md`)
> restored `memdio_rs-*.whl` (README:41, byte-identical to HEAD) and added the rationale at :42-43.

## Commands and outputs

```
$ git diff --check -- memdio-rs/README.md      # actual: git diff --check
(no output; exit 0 — no whitespace errors)

$ git diff --check -- memdio-rs/README.md; echo exit=$?
exit=0

$ git status --short memdio-rs/README.md
 M memdio-rs/README.md

$ sha256sum memdio-rs/README.md
f5c67967dc6ef31e83bdeecaa4d47cebb0ec026962e5ceadb4cadd215d77dea2  memdio-rs/README.md
```

## Notes / observations (non-blocking, left unchanged per task scope)

1. **Residual staleness in the same bullet, out of scope:** "uses `flate2` for zlib and
   `reed-solomon-erasure` for RS(255, 223) ECC" — `reed-solomon-erasure` was **removed**
   (`memdio-rs/Cargo.toml:56` comment: the reedsolo-identical `Gf` port in
   `multichannel.rs` replaced it). The task said to keep all other README content
   unchanged, so this was not touched; recommend a follow-up docs fix.
2. **Sibling over-claim not touchable here:** `memdio_rs/__init__.py:8` still says the
   fallback "exposes the same function names and constants" (D5 evidence §5 flags it);
   that file is being edited concurrently by another dev (ECC fix) and was excluded by
   this task's scope.
3. `maturin develop --release` line kept as-is (still valid). The wheel **name** in the
   build comment was **left as `memdio_rs-*.whl`** (the erroneous `memdio_rs_native-*.whl`
   rename was a mistake, corrected at s29 — see the CORRECTION note above); only the module
   name and API-equality wording was the real fix1 change.

*Read the guide at `/home/node/work/memdio/rust-ai-tooling.md` this session; no Rust code was
built or edited (docs-only change), so the rust verify loop does not apply. No git mutations,
no benchmarks, no network.*
