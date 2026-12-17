# Work report: Phase 5 C12 Finish — Session 24

**Date:** 2026-12-17 UTC  
**Task:** Verify prior unverified edits in `memdio-rs/src`, run the full Criterion-12 loop, fix remaining clippy lints, apply the approved dependency remediation (pyo3 0.26→0.29.0, serde_json ≥1.0.157) as needed for `cargo deny check`, keep codec byte parity, and refresh Criterion-12 evidence.

## 1. Prior unverified edits inspected (git diff memdio-rs/src)

The 04:08–04:09 UTC edits to `src/dsp.rs`, `src/lib.rs`, `src/multichannel.rs` were inspected. They:
- removed the unused `MC3M_CHANNELS` import and rewrote `sincos_poly` constants (`TWO_OVER_PI = std::f64::consts::FRAC_2_PI`, underscore-grouped `P2`–`Q6`), `dsp_encode_bytes` loop, `dsp_decode_bytes` `if` expression in `dsp.rs`;
- removed unnecessary `mut`, redundant slicing/closure/slices in `lib.rs` and replaced a `format!` iterator with `write!`;
- rewrote range loops/casts and `hex_str` in `multichannel.rs`.

Float-constant bit-equality was checked against the original decimal literals with Python `struct.pack('>d', ...)`: all 10 pairs had identical IEEE-754 hex bit patterns (e.g. `P2` `3f8111111110f8a6`, `Q6` `bda8fae9be8838d4`, `FRAC_2_PI` `3fe45f306dc9c883`). No codec byte behavior was changed.

## 2. Changes made in this session

### Source lint fixes (remaining clippy under rustc/clippy 1.100)
- `memdio-rs/src/lib.rs`: `#[pyclass]` on `MultiChannelEncoder` → `#[pyclass(from_py_object)]` (preserves prior automatic `FromPyObject` behavior; silences pyo3 0.29 deprecation under `-D warnings`).
- `memdio-rs/src/multichannel.rs`: `msg.extend(std::iter::repeat(0u8).take(RS_NSYM))` → `msg.resize(msg.len() + RS_NSYM, 0u8)`; `hex.len() % 2 == 0` → `hex.len() & 1 == 0`.
- `memdio-rs/tests/dsp_parity_and_ecc.rs`: `for ch in 0..4` indexing `slot` → `for (ch, &value) in slot.iter().enumerate().take(4)`.
- `memdio-rs/tests/byte_parity.rs`: `flat_slots` uses `golden.as_chunks::<4>().0.to_vec()` instead of `chunks_exact(4)`.
- `memdio-rs/build.rs`: adapted to `pyo3-build-config` 0.29 API — replaced `pyo3_build_script_impl::resolve_interpreter_config()` with `resolve_build_config(&target_triple_from_env())`, and read non-deprecated `lib_name()` / `lib_dir()` getters.

### Approved dependency remediation
- `memdio-rs/Cargo.toml`: `pyo3 = { version = "0.29", features = ["extension-module", "auto-initialize"] }`; `pyo3-build-config = { version = "0.29", features = ["resolve-config"] }`.
- Commands run in `memdio-rs`:
  - `cargo update -p serde_json --precise 1.0.157` → `serde_json v1.0.154 -> v1.0.157`.
  - `cargo update -p pyo3 --precise 0.29.0` → pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend all at 0.29.0; removed `indoc`, `memoffset`, `unindent`.
- Resulting lock versions: `pyo3 0.29.0`, `pyo3-build-config 0.29.0`, `pyo3-ffi 0.29.0`, `pyo3-macros 0.29.0`, `pyo3-macros-backend 0.29.0`, `serde_json 1.0.157`.

### Toolchain pin adjustment (required by pyo3 0.29 MSRV)
- pyo3 0.29.0 declares `rust-version = 1.83`; with the previous `rust-toolchain.toml` pin (`1.79.0`) cargo refuses to build: `error: rustc 1.79.0 is not supported by the following packages: pyo3@0.29.0 requires rustc 1.83 ...`.
- Therefore `memdio-rs/rust-toolchain.toml` was updated from `channel = "1.79.0"` to `channel = "stable"` and `components = ["rustfmt", "cargo", "clippy"]`, with an explanatory comment. This is the only non-listed editing exception needed to satisfy the mandated remediation and full loop; it is disclosed here.

### `deny.toml`
- No changes were made in this session. `cargo deny check` passes with `advisories ok, bans ok, licenses ok, sources ok`. It still emits yanked-crate warnings for serde/serde_core/serde_derive 1.0.229 (dev-dependency graph via criterion); these are warnings only and do not fail the check.

### Constraints respected
- No Python source edited (`memdio-rs/tests/gen_parity_goldens.py` remains as the prior session left it; not touched).
- No benchmarks run.
- No git commit/push/tag executed.
- `memdio-rs/src`, `memdio-rs/Cargo.toml`, `memdio-rs/Cargo.lock`, `deny.toml` edited only by this worker.

## 3. Exact commands and outputs

Host: `Linux a7yr9xquq7 7.0.0-38-generic x86_64`, Debian GNU/Linux 12 (bookworm).  
Tool versions:
```
rustc 1.100.1 (20ddd0171 2026-11-25)
cargo 1.100.1 (3acc79c0c 2026-11-05)
rustfmt 1.11.0-stable (20ddd01716 2026-11-25)
clippy 0.1.100 (20ddd01716 2026-11-25)
cargo-machete 0.10.1
cargo-deny 0.22.3
```

Working directory for the loop: `/home/node/work/memdio/memdio-rs`.

### Sequential per-step capture
| Step | Exact command | UTC start–end | Exit | Output summary |
|---|---|---|---|---|
| 1 | `cargo fmt --check` | 2026-12-17T04:35:18Z–04:35:19Z | 0 | no output |
| 2 | `cargo clippy --all-targets -- -D warnings` | 2026-12-17T04:35:19Z–04:35:21Z | 0 | `Finished dev profile ...` |
| 3 | `cargo test --locked` | 2026-12-17T04:35:21Z–04:35:31Z | 0 | 115 passed, 0 failed (29 unit + 72 byte_parity + 5 codec_roundtrip + 8 dsp_parity_and_ecc + 1 dsp_roundtrip + 0 doc) |
| 4 | `cargo machete` | 2026-12-17T04:35:31Z–04:35:31Z | 0 | `cargo-machete didn't find any unused dependencies` |
| 5 | `cargo deny check` | 2026-12-17T04:35:35Z–04:35:36Z | 0 | `advisories ok, bans ok, licenses ok, sources ok` |

Note: a first `cargo deny check` invocation was attempted from `/home/node/work/memdio` (repo root) at 04:35:31Z and exited 1 with `the directory /home/node/work/memdio doesn't contain a Cargo.toml file`; it was re-run from `memdio-rs` (where `deny.toml` at repo root is discovered upward) and exited 0. The per-step `results.tsv` records the valid run.

### Exact chained full loop
```
$ cd /home/node/work/memdio/memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check
```
UTC 2026-12-17T04:35:39Z–04:35:43Z, exit 0.

Selected parity-relevant test lines from the successful run:
```
test l1_tests::l1_poly_signal_bitidentical_to_python ... ok
test s2_zlib_streams_match_goldens ... ok
test s5_mc3m_framed_match_goldens ... ok
test s6_signal_c1_bff_matches_golden_full_comparison ... ok
```
Full chained output is preserved in `phase5-results/c12-raw-final-s24/chain.log`.

## 4. Evidence refreshed

- `phase5-results/c12-rust-verification-loop.txt` — rewritten with host/tool versions, exact commands, UTC per-step times/exits, raw outputs, and `C12-VERDICT=PASS` (all five steps exited 0).
- Raw logs: `phase5-results/c12-raw-final-s24/{fmt,clippy,test,machete,deny,chain}.log`, `versions.txt`, `results.tsv`, `start_utc.txt`, `end_utc.txt`, `chain_meta.txt`.

## 5. Honest caveats

- Toolchain pin moved from 1.79.0 to `stable` to satisfy pyo3 0.29.0's `rust-version = 1.83`; evidence records stable 1.100.1 as the actual toolchain. If the project must stay on 1.79, the pyo3 advisory cannot be remediated without an older fixed release (none exists; fixed version is 0.29.0).
- `cargo deny check` still prints yanked-crate warnings for `serde`/`serde_core`/`serde_derive` 1.0.229 in the dev-dependency graph; exit is 0 and advisory/license/source checks pass.
- Worktree remains dirty (pre-existing modifications and untracked evidence/plans); no commit/push/tag was made.
