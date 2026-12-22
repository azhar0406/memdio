# Golden Cross-Platform Analysis — H1a parity goldens (read-only)

**Date:** 2026-12-16 · **Branch:** `phase5-parity` @ `64fae9b`
**Subjects:** `memdio-rs/tests/gen_parity_goldens.py`, `tests/parity_vectors/codec_vectors.json`,
`tests/parity_vectors/signals.bin`, `memdio-rs/tests/parity_goldens.rs` (real path; its
`include_bytes!("../../tests/parity_vectors/signals.bin")` resolves to the root fixtures).
**Constraint honored:** no committed file was overwritten — the regen driver calls only
`build_goldens()` / `build_document()` / `render_rust()` / `rustfmt_text()` in memory and the
official `--check` path; `git status` for `tests/parity_vectors/` and `parity_goldens.rs`
is clean. Scratch environments live under `/tmp/opencode/gx/` (uv venvs `v311`, `v312`,
`v314` with `numpy` + `reedsolo`; driver `/tmp/opencode/gx/regen_check.py`).

## 1. Provenance of the committed fixtures (from their own metadata)

| Field | Committed value |
|---|---|
| `python_version` | `3.14.6 (main, Jun 10 2026 …) [Clang …]` |
| `zlib_version` | `1.2.12` (Apple system libz as reported at compile time) |
| `platform` | `macOS-27.2.1-arm64-arm-64bit-Mach-O` |

So the goldens were **cut on Apple-silicon macOS**, and every claim below is a
macOS-arm64 → Linux-x86_64 cross-OS/cross-CPU test.

## 2. Observed regeneration on local Linux (the experiment)

Environments: system CPython **3.11.2** (Debian libz **1.2.13**, glibc 2.36, numpy 2.4.6);
uv-standalone CPython **3.12.15** (upstream zlib **1.3.2**, numpy 2.5.5); uv-standalone
CPython **3.14.9** (zlib **1.3.2**, numpy 2.5.5).

| Regenerated value | Result on all three Linux envs |
|---|---|
| `codec_vectors.json` stable document (all C0–C6 surfaces incl. `ZLIB`, `RS`, `HEADER`, `FRAMED`, MC3M frames/slots, C4 corruption/malformed probes, C6 1 MiB, `signal_refs`, `bench` block, `signals_sha256`) | **0 field diffs** (`stable_diff_count=0`) |
| `signals.bin` (829,440 B raw f64 LE) | **bit-identical** |
| `parity_goldens.rs` | token stream identical; `rustfmt 1.11.0-stable (2026-11-25)` output **byte-identical** to the committed 324,893 B file (pre-rustfmt render is 311,723 B by design; the no-rustfmt fallback is 331,731 B — different bytes, identical tokens) |
| `bench_seed` / `bench_order` / `codec_order` | `749717997`, `['local','agent37','mac']`, parity flip — identical |
| `random.Random(30064).randbytes(64)` / `.randbytes(222)` fingerprints | `8ca5b1a50c3e3ae2…` / `b699df6f4a477d5e…` — identical across 3.11 → 3.12 → 3.14 |
| `metadata` (`zlib_version`, `python_version`, `platform`) | **DIFF — by design** (only three fields, excluded from `stable_document()`) |
| Official `gen_parity_goldens.py --check` | `--check OK: no drift`, exit 0, on **all three** interpreters |

**Net observed diff on local Linux: metadata lines only.** A full `generate()` run on any
non-macOS host would therefore rewrite exactly the three provenance fields in the committed
JSON and leave every other byte of all three fixtures unchanged.

## 3. Which regenerated values *can* differ across hosts — verdicts per class

1. **Metadata fields** (`zlib_version`, `python_version`, `platform`): *always* differ.
   `stable_document()` already excludes them, so they are not drift. They are, however, the
   **only** committed-file churn any regeneration causes on a foreign host (§2).
2. **zlib level-6 compressed bytes** (the `ZLIB` surface and everything downstream):
   deflate bitstreams are implementation-defined, so this is the *structurally* fragile class.
   Empirically it survived the worst realistic gap tested — Apple libz 1.2.12 (arm64 macOS) →
   upstream 1.2.13 → 1.3.2 (x86_64 Linux) — bit-identical on all goldens payloads. Real-world
   divergence requires a **fork/alternate backend**, not a version bump: Fedora/Alpine
   `zlib-ng`, Homebrew `zlib-ng`, or Rust's `flate2` **miniz_oxide** default backend.
   If the emitter does diverge, drift ripples far: `ZLIB` → `RS` → `HEADER` (len+crc32 over RS)
   → `FRAMED` → `C4_CORRUPT_*` (`RS_CLEAN`/`RS_CORRUPTED`/`CORRECTED_EXPECTED`) →
   `C4_MALFORMED_*` blobs → `MC3M_FRAMED`/`MC3M_SLOTS` (via `MultiChannelEncoder._prepare_data`,
   same `zlib.compress(level=6)`) → C6 — **and even `signals.bin`**, because signals are
   synthesized from `framed`. Only the payload hexes, CRC struct, and slot math stay stable.
   The Rust side pins `flate2 = { default-features = false, features = ["zlib"] }`
   (`memdio-rs/Cargo.toml` L30–41) precisely because `byte_parity.rs` asserts
   `assert_eq!(&compressed, vector.zlib)` on the encode direction; **cargo feature
   unification is the live hazard** (another flate2 user pulling defaults silently switches
   Rust to miniz_oxide → byte mismatch on machines that pass locally).
3. **Signal float bytes** (`signals.bin`, `SIGNAL_REF` offsets/lens/sha, `signals_sha256`):
   **cannot differ across OS/Python/numpy versions.** The synthesis path
   (`memdio_rs._encode_bytes`) is libm-free (`_sincos_poly`: range reduction + Horner, no
   `math.sin/cos`, no numpy; `math.pi` is a compile-time constant) and all ops are IEEE-754
   correctly-rounded doubles — multiplication, addition, `floor`, one peak-division. Observed
   bit-identical across arm64-macOS→x86_64-Linux, 3.11→3.14, numpy 2.4.6→2.5.5 (numpy only
   touches the *decode*/FFT path, which is not golden-at-rest).
4. **Bench seed/order goldens** (`bench_gate_hex`, `bench_seed`, `bench_order`, `codec_order`):
   pure sha256 + `int(…,16)` + `random.Random(seed).randint` Fisher–Yates + parity arithmetic —
   deterministic across OS/CPU/CPython (3.11/3.12/3.14 fingerprints identical; MT stream is a
   documented CPython compatibility surface). Cross-check of the three mirrors
   (`gen_parity_goldens.py` ↔ `memdio-rs/bench/run_repeats.py` ↔ `tests/test_codec_determinism.py`
   `DEFAULT_GATE_BYTES`) shows them identical; the only drift vector is **mirror code drift**,
   not platform drift. Non-CPython interpreters (PyPy) are the only realistic RNG risk.
5. **rustfmt mangling**: cosmetic only. The committed `parity_goldens.rs` bytes are a rustfmt
   function (edition 2021), and `rustfmt 1.11.0` (2026 stable) reproduces the mac toolchain's
   output byte-for-byte today; older/newer rustfmts can re-wrap `&[u8]` literals and produce
   committed-file churn, and the documented **no-rustfmt fallback** (12 items/line) yields a
   different-byte/same-token file. `check()` compares **token streams**, so style drift can
   never fail it — by design, correctly.
6. **reedsolo** (`RSCodec(32)`): pure-Python GF(2^8) tables — OS-independent; drift only on a
   version bump (declared `>=1.7.0`; lock-pinned). Same for the CRC32 (specified polynomial).

## 4. Recommended deterministic-check design

The current design (stable-document comparison + Rust token-stream comparison + raw
`signals.bin` bytes) is the right skeleton. Hardening, in priority order:

1. **Split contract from provenance.** Have `generate()` write
   `tests/parity_vectors/codec_vectors.json` from `stable_document()` only, and put host
   fields in `tests/parity_vectors/codec_vectors.provenance.json` (or a gitignored block).
   Then regeneration on any host is a no-op diff instead of metadata churn. `--check` should
   additionally distinguish and *report* the three classes explicitly:
   `CONTRACT DRIFT (fail)` / `provenance-only diff (pass+note)` / `rustfmt-style-only (pass)`.
2. **Name the deflate emitter contract.** Document: "goldens are valid against **upstream
   zlib ≥ 1.2.12, non-ng, CPython**". CI runs `--check` on exactly two upstream-libz runners
   (Debian x86_64, macOS arm64). A Fedora/zlib-ng runner may run **decode-side only** parity
   (golden zlib blobs must still decompress and correct — format-defined direction) but never
   encode-byte assertions.
3. **Guard the flate2 backend mechanically.** Add a CI step `cargo tree -e features -i flate2`
   and fail if the resolved feature set loses `zlib`/gains `rust_backend-miniz` — feature
   unification is otherwise a silent, machine-dependent break of `byte_parity.rs` (L502
   `assert_eq!(&compressed, vector.zlib)`).
4. **RNG fingerprint canary.** Add a constant-hex test for `Random(seed).randbytes`/`randint`
   sequences (fingerprints in §2) so a hypothetical CPython RNG-stream change fails loudly and
   locally instead of silently re-cutting every fixed-seed vector.
5. **Provenance completeness.** Record `zlib.ZLIB_RUNTIME_VERSION`, zlib implementation
   fingerprint (first bytes/len of a reference compress at level 6), `numpy.__version__`
   (not load-bearing; forensic), and `rustfmt --version` into the provenance sidecar so future
   drift is attributable without archaeology.
6. **Keep signals libm-free.** Any future move of window/tone synthesis toward `math.sin`/
   numpy FFT on the *encode* path would re-open OS/libm/numpy drift on `signals.bin` (ULP-level,
   non-reproducible across glibc/musl/Apple libSystem); the `_sincos_poly`/`dsp.rs` mirror is
   the property that makes the f64 sidecar portable — keep the `poly_sincos_matches_libm_within_poly_floor`
   test framing and add a cross-arch CI leg (aarch64 Linux) to prove the property permanently.

## 5. Reproduction

```
uv venv /tmp/opencode/gx/v312 --python 3.12
uv pip install --python /tmp/opencode/gx/v312/bin/python numpy reedsolo
/tmp/opencode/gx/v312/bin/python /tmp/opencode/gx/regen_check.py --rustfmt --out /tmp/opencode/gx/rs
/tmp/opencode/gx/v312/bin/python memdio-rs/tests/gen_parity_goldens.py --check   # OK: no drift
```

**Bottom line:** on local Linux Python 3.11 (and 3.12/3.14, zlib 1.2.13/1.3.2, numpy
2.4.6/2.5.5, rustfmt 1.11.0) the *only* regenerable values that differ from the committed
macOS-cut fixtures are the three host metadata fields. The zlib level-6 bytes, signal f64
bytes, and bench seed/order goldens are bit-stable across everything testable here; residual
cross-platform risk is confined to non-upstream deflate forks (zlib-ng/miniz_oxide),
non-CPython interpreters, and cosmetic rustfmt re-wraps.
