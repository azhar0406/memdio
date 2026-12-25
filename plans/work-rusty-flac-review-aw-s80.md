# TASK AW (s80) — rusty_flac 0.7.1 supply-chain and source review

Date: 2026-12-25. Note only. Condition of Rust decision D-026 item 3 (USER
CONFIRMED 2026-12-25): "rusty_flac 0.7.1 pinned exactly, behind a small
FLAC-interface, with source review before pinning." This is that source review.

All cargo work was done OUTSIDE the repo in a throwaway dir
`/home/node/tmp/aw-s80-rustyflac/`, using the shared toolchain
(cargo 1.100.1 / rustc 1.100.1; existing `CARGO_HOME`, no fresh mktemp HOME or
.rustup). The crate was pinned `=0.7.1` exactly. No repo source changed; no
push/tag/upload/publish. Local commit only. Temp dirs deleted at the end.

Codec expectations were READ (not edited) from `memdio/core/` (Python reference)
and `memdio-rs/src/` (Rust port).

## 1. Crate identity (registry)

Throwaway manifest:
```toml
[dependencies]
rusty_flac = "=0.7.1"
```
Resolved `Cargo.lock`:
- `rusty_flac` 0.7.1, `registry+https://github.com/rust-lang/crates.io-index`,
  checksum `d83eb674332b321e109048407b00a207c43006db618974cd2243ff59e0fdfe1d`.

.crate file: `~/.cargo/registry/cache/index.crates.io-1949cf8c6b5b557f/rusty_flac-0.7.1.crate`,
165,145 B (≈161 KiB; registry `crate_size` = 165145).
`sha256sum` = `d83eb674332b321e109048407b00a207c43006db618974cd2243ff59e0fdfe1d`
— matches the Cargo.lock/registry checksum exactly.

- Publish date: `created_at` = **2026-12-23T00:02:22.385322Z** (only ~2 days old
  at review time; yanked = false).
- Owners: **one single user** — crates.io login `Ttimmahlax`, name
  `farmer_timmm`, id 427321, GitHub `Ttimmahlax` (github_username_matches =
  true); published by the same user. No team/org owner.
- Repository: **https://github.com/Remade-With-Rust/rusty_flac** (homepage same).
- License: **Apache-2.0** (crate manifest `license = "Apache-2.0"`, LICENSE is
  the Apache 2.0 text). **MIT-compatible?** Apache-2.0 is a permissive license
  and can be used inside this MIT-licensed crate provided the Apache-2.0 license
  text and attribution are preserved (`LICENSE` + third-party notice); the
  repo's own `deny.toml` already allows `Apache-2.0` alongside `MIT`. No NOTICE
  file is shipped, only LICENSE. It is not "MIT" itself; cargo-deny license check
  passed with the repo allow-list.
- MSRV: crate `rust-version = "1.85"`; repo pin is now 1.92 (D-026 item 2), so
  compatible.
- VCS: `.cargo_vcs_info.json` pin `07ecc19722baf8cf9e16e2756966d78f7404bdb7`;
  GitHub commit exists (2026-12-23T00:01:28Z, "chore(release): 0.7.1 notes").
- Scope: ~7,650 Rust code lines (9 src files, 9,605 total incl. blanks/comments).

## 2. Dependency tree (versions and licenses)

Throwaway project `cargo tree -e normal,build --format '{p} {l}'`:

```
rusty-flac-review v0.0.0 (/home/node/tmp/aw-s80-rustyflac/review)
└── rusty_flac v0.7.1 Apache-2.0
```

No required dependencies at all. Optional feature graph
(`--features rusty_flac/libm`):

```
rusty_flac v0.7.1 Apache-2.0
└── libm v0.2.16 MIT
```

Dev-dependencies of the crate itself (not shipped, only its own test build):
`claxon 0.4.3`, `rusty_alloc-api 2.7.1` (resolved from `^2.6.0`), whose
transitive dev graph is `libc 0.2.192`, `libm 0.2.16`, `portable-atomic 1.15.0`,
`rusty_alloc 2.7.1`, `windows-link 0.2.1`, `windows-sys 0.60.2`,
`windows-targets` etc. All are dev-only/`#[cfg(test)]` scope.

## 3. build.rs and proc-macro presence

- `build.rs`: **none**. The .crate listing has no build.rs; Cargo.toml sets
  `build = false`.
- `proc-macro`: **none**. Normal lib (`[lib] path = "src/lib.rs"`, no
  `proc-macro = true`, no `proc_macro` references).
- `[[bin]]` targets: **none** (`autobins = false`; no installed executable).
- Package contents: `src/`, `tests/` (+ `tests/data/`), `examples/`, docs.
  Cargo.toml declares two **`[[example]]` targets**, `corpus_size` and
  `flacbench` (`required-features = ["std"]`); these are example-only, not
  installed binaries.
- `include_bytes!`: **one hit, test-only**, `tests/decode32_stereo.rs:68`
  `include_bytes!("data/flac150_s32_stereo_modes.flac")` (the fixture is
  shipped in `tests/data/`). No `include_bytes!`/`include_str!` in `src/`; no
  `include_str!` anywhere.

## 4. `unsafe` audit

9 src files, 9,605 lines. `unsafe` is mostly in-crate SIMD / initialized-word
helpers, but **not all of it is SIMD**: `src/encode.rs` has three non-SIMD
`unsafe` trait/impl declarations — `1299-1304` `unsafe trait SumWord`, `1307`
`unsafe impl SumWord for u32`, `1319` `unsafe impl SumWord for u64` — for the
initialized-word-buffer helpers (`zeroed`/`wide`, whose safety contract is that
`SumWord` is implemented only for integers). Counts (`rg -c '\bunsafe\b'`):
bitio.rs 7, crc.rs 5, decode.rs 14, encode.rs 41. lib.rs, math.rs, md5.rs,
prof.rs, window_table.rs: none.

Every occurrence (line: enclosing fn; T = test-only):
- `crc.rs`: 88 `crc16` (runtime dispatch); 127/139/174 `crc16_clmul`
  (`#[target_feature(enable = "avx,pclmulqdq,ssse3")]` intrinsics); 305 T
  `crc16_clmul_matches_bytewise`.
- `bitio.rs`: 85/90 `write_rice_run` (dispatch); 100 `write_rice_run_bmi2`;
  113 `write_rice_run_avx2`; 511 `read_rice_signed_run` (dispatch); 523
  `rice_run_avx2`; 589 `rice_run_fast` (`get_unchecked_mut`, bounds checked).
- `decode.rs`: 655/663 `write_interleaved` (dispatch + `set_len` after writes);
  672 `fill_interleaved_avx2`; 1129 `restore_fixed` (dispatch); 1155
  `restore_fixed_avx2`; 1252/1265 `restore_lpc`; 1286 `restore_lpc_short`;
  1340 `restore_lpc_ahead`; 1449/1470 `restore_lpc_avx2`; 1525/1542
  `restore_lpc_o8`; 1993 T `restore_lpc_ahead_inverts_prediction`.
- `encode.rs`: 343 `push_interleaved` (`set_len` after spare-capacity writes,
  SAFETY comment); 1299-1304 `unsafe trait SumWord`; 1307 `unsafe impl SumWord
  for u32`; 1319 `unsafe impl SumWord for u64` (non-SIMD unsafe trait/impl
  declarations for initialized-word-buffer helpers); 1349 `rice_sums_into`;
  1497 `rice_sums_planes`; 1555 `rice_sums_planes_wide`; 1729
  `plan_partitions`; 1740 `plan_partitions_avx2`; 1764 `plan_rows16_avx2`;
  2031 `zeroed`; 2040 `room`; 2089 `autocorrelation`; 2102
  `autocorrelation_avx2`; 2193 `autocorrelation_shared`; 2201
  `autocorrelation_shared_avx2`; 2276 `edge_lags`; 2303 `edge_lags_avx2`;
  2363 `autocorr_int`; 2417 `autocorr_int_avx2`; 2442 `lag_group`; 2611/2615
  `lpc_residual`; 2637 `tap_pairs`; 2655 `lpc_residual_pairs`; 2668 `run`;
  2732 `lpc_residual_split`; 2745 `run`; 3089 `fixed_order_estimate`; 3184
  `fixed_sums_avx2`; 3197 `widen`; 3203 `hsum`; 4253 `decide_stereo`; and
  test-only: 5084 `autocorr_int_avx2_matches_scalar`, 5176
  `plan_rows16_matches_generic`, 5213/5236/5240
  `rice_sums_avx2_matches_scalar`, 5277 `fixed_sums_avx2_matches_scalar`,
  5329/5334 `lpc_residual_avx2_matches_scalar`.

The x86 SIMD entry points sit behind `std::arch::is_x86_feature_detected!`
(avx2/avx/bmi2/bmi1/lzcnt/pclmulqdq/ssse3) and `#[target_feature(...)]`; the
crate has scalar fallbacks. The crate's own tests compare SIMD kernels against
the scalar ones. The three `SumWord` items are non-SIMD marker declarations
(integers only, SAFETY comments present). `unsafe` is not used for I/O,
parsing untrusted lengths without checks, or FFI. Risk: medium (intrinsics,
unchecked writes, 3 unsafe trait/impl markers), bounded and tested.

## 5. `std::net`, `std::fs`, `std::process` (whole shipped package)

Audited every packaged source file: `src/`, `tests/`, `examples/`.
**`std::net`: no use found anywhere in the packaged source** (no TcpStream,
UdpSocket, TcpListener or socket imports) — default library, tests and
examples are all clean.

**(a) Default library** (`src/`, default `std` feature):
- `std::process`: **none**. `std::net`: **none**.
- `std::fs`: **no filesystem I/O in normal library code**. The only hit is
  `src/encode.rs:4882`, inside `#[test] fn window_table_is_runtime_tukey`,
  gated behind `#[cfg(feature = "libm")]` + `RUSTY_FLAC_REGEN_WINDOWS`; it
  regenerates `src/window_table.rs` only when a developer runs that test.
  Test-only, not in the shipped library path.
- `std::env`: `src/encode.rs:697` reads `RUSTY_FLAC_TIMING` only under
  `#[cfg(feature = "profile")]` (default off); 4854 (test) reads
  `RUSTY_FLAC_REGEN_WINDOWS`.
- No `unsafe` FFI, no `libc`, no `build.rs`, no network, no filesystem writes,
  no subprocesses in a default (`std`) library build.

**(b) Tests** (`tests/`; only compiled by `cargo test`, never in the library
dependency build):
- `tests/block_size.rs:3,7-13`: imports `std::process::{Command, Stdio}` and
  optionally launches **`flac -t -s -`** when a `flac` binary is on PATH; if it
  cannot spawn, the check is skipped with the message "flac not on PATH:
  skipped the flac -t checks". Optional external tool only.
- `tests/decode32_stereo.rs:60-66`: environment-gated filesystem write — when
  `WRITE_STEREO_MODES_S32` is set, writes raw s32 stereo bytes to that path;
  line 68 `include_bytes!("data/flac150_s32_stereo_modes.flac")` reads a shipped
  test fixture.
- `tests/wide32.rs:85,126,133`: environment-gated filesystem writes — when
  `WIDE_DIR` is set, writes `.flac` and `.s32` files into that directory.
- `std::net`: none. `std::process`: only the optional `flac` invocation above.

**(c) Examples** (`examples/`; two `[[example]]` targets, not installed bins):
- `examples/flacbench.rs`: `std::process::exit(2)` on bad usage (line 21) and
  `std::fs::read(&args[1])` reading the caller-supplied raw PCM input file
  (line 23); uses `RustyAlloc` global allocator. No network.
- `examples/corpus_size.rs:75`: `std::fs::read(path)` filesystem input. No
  network.
- `std::net`: none; `std::process`: only `exit(2)` in flacbench.
- Examples are opt-in `[[example]]` targets (`required-features = ["std"]`);
  they are not built as part of the normal library dependency.

## 6. Yanked / unmaintained dependencies

- Required deps: **none**.
- Optional `libm 0.2.16`: yanked = false; MIT; widely used (~720M downloads),
  last update 2026-03-17. Not unmaintained.
- Dev-only `claxon 0.4.3`: yanked = false; last release 2020-08-09 (low
  activity, but dev/test only, never compiled into memdio-rs).
- Dev-only `rusty_alloc-api 2.7.1` (declared ^2.6.0): yanked = false;
  last update 2026-12-24. Dev/test only.
- `cargo deny check` on the default and libm feature graphs: bans ok
  (no duplicates / yanked / wildcard issues).

## 7. Advisories (RustSec / cargo-audit)

- `cargo-audit` CLI is **not installed** on this host (`cargo audit` -> "no such
  command"), so no `cargo audit` run.
- RustSec advisories were checked with the installed `cargo-deny` + local
  `~/.cargo/advisory-dbs/advisory-db-*` clone:
  - default graph (rusty_flac only): `advisories ok, bans ok, licenses ok`.
  - with `rusty_flac/libm` (adds libm 0.2.16): `advisories ok, bans ok,
    licenses ok`.
  - crate's own lock including dev deps (claxon, rusty_alloc-api, libc,
    portable-atomic, windows-*): `advisories ok, bans ok, licenses ok`.
- Caution: this was a local advisory DB snapshot; re-run before release.
  No known advisory against rusty_flac 0.7.1 at review time.

## 8. Crate's own tests

Extracted .crate to a temp dir and ran the crate's own suite with the shared
toolchain, default features, in `--release`:

```
cargo test --release   # in extracted rusty_flac-0.7.1
```

Result: **all green** — 15 test binaries reported `test result: ok`; summed
**92 passed, 0 failed** (doc-tests: 0). No ignored tests reported. The suite
includes roundtrip/bit-depth/channel/level tests, SIMD-vs-scalar equivalence,
frame/stream checks, hardening and claxon cross-checks. Full log was in the
temp dir and is deleted; exit code 0.

## 9. API fit for the MC3M codec

What memdio's codec expects (read from `memdio/core/` and golden fixtures):
- `_signal_to_flac_blob` writes the float64 signal via `soundfile.write(buf,
  signal, sample_rate, format="FLAC")`; `_flac_blob_to_signal` reads it back
  with `sf.read`. Golden blobs' STREAMINFO: **48000 Hz, 1 channel (mono),
  16-bit PCM (bps=16), block size 4096**.
- `MultiChannelEncoder` default `sample_rate=48000`; `_encode_python` returns a
  **1-D float64** signal normalised to peak 1.0 (4 frequency channels are
  in-band tones, not audio channels). `segment_length` 960 samples at 48 kHz.
- Python reference parity for encode: the signal must be quantised to PCM_16
  identically to libsndfile/soundfile 0.14.0. s59 already verified the required
  rule sample-by-sample on 49,391,040 samples: `round_ties_even(x * 32768)
  .clamp(-32768, 32767)` as i16, little-endian mono 48 kHz
  (`plans/work-rust-core-proto-s59.md`). Note that the crate's convenience
  `push_f32le_bytes` uses f32 scaling + round-half-away, which is **not** that
  rule; use `push_planar`/`push_interleaved` with our own i16->i32 quantisation
  instead.
- The Python-written FLAC bytes are **not** byte-identical to a rusty_flac
  stream: s59 measured Rust FLAC blobs 26,897,565 B vs Python 34,837,648 B
  (77.21%, −22.79%) while decoded PCM_16 samples were equal 214/214 and default
  roundtrip text parity held. So "parity" must be defined at PCM_16 sample /
  decoded-text level, not FLAC container byte level (record this explicitly in
  the FLAC interface).
- `rusty_flac` encoder supports exactly what we need: `Encoder::new(sample_rate,
  channels, bits_per_sample)` accepts 8/16/24/32-bit, 1–8 channels, sample rate
  1..2^20; **16-bit mono 48 kHz** is supported. `set_compression_level(0..=8)`
  (default 8), block size 16..=65535 (defaults to 4096 for <=48 kHz, matching
  the golden block size if desired); `push_planar`/`push_interleaved` take i32
  within bit depth; `finish()` returns `Vec<u8>` complete with STREAMINFO MD5.
- Determinism: the crate documents and tests that runtime AVX2 dispatch writes
  the same bytes; cross-platform byte-identical output requires the `libm`
  feature (`default-features = false, features = ["libm"]`, adds libm 0.2.16,
  MIT). Default `std` uses platform libm, so output is stable on a given
  platform/build but cross-platform equality is only guaranteed with `libm`.
  For the MC3M PCM sample parity above, either feature set is fine; pick one
  and pin the lockfile.
- API is pure in-memory `Vec`/slices (no I/O, no globals); it maps cleanly to a
  small `flac-interface` boundary that hides the encoder type.

## 10. Verdict

**USE AS IS** (no vendor/fork/write-own), behind the planned small
FLAC-interface, with these **explicit conditions**:

1. Pin `rusty_flac = "=0.7.1"` and keep the `Cargo.lock` checksum
   `d83eb674332b321e109048407b00a207c43006db618974cd2243ff59e0fdfe1d`.
   Re-run the checksum comparison and advisory check at release time.
2. Keep it behind the FLAC-interface; do not let `rusty_flac` types leak into
   codec/storage layers (per D-026 item 3). Use `push_planar`/`push_interleaved`
   with our own libsndfile-compatible PCM_16 quantization (round-ties-even ×
   32768, clamp [-32768, 32767]); do NOT rely on `push_f32le_bytes` for parity.
3. Preserve Apache-2.0 attribution/license for the dependency in distribution
   (repo `deny.toml` already allows Apache-2.0). If a third-party notices file
   exists, add rusty_flac 0.7.1 there.
4. Accept that FLAC container bytes differ from Python libsndfile output; gate
   parity on golden PCM_16 sample equality and decoded text (s59 data), and
   keep the Python codec the default until that parity gate passes.
5. Keep the default feature set pinned (`std` is default; enable `libm` if
   cross-platform byte-identical streams are required) and don't enable the
   `profile` feature in shipped builds (it reads an env var and prints).
6. Re-evaluate if the crate goes unmaintained or any advisory appears; the
   owner is a single user and 0.7.1 is very new (2 days), so treat the pin as
   frozen and review upgrades separately.

## 11. Evidence, commands, disk, cleanup

Commands (all in throwaway dir `/home/node/tmp/aw-s80-rustyflac/`):
- `cargo fetch` with `rusty_flac = "=0.7.1"` -> Cargo.lock checksum above.
- `sha256sum ~/.cargo/registry/cache/.../rusty_flac-0.7.1.crate` -> matches.
- `cargo tree -e normal,build --format '{p} {l}'` (and `--features
  rusty_flac/libm`, `-e all`).
- `cargo deny check advisories licenses bans` (default, libm, and own-test
  lock) -> all ok.
- `cargo test --release` in extracted crate -> 92 passed / 0 failed / 15 ok.
- crates.io API queries (`/api/v1/crates/rusty_flac`, `/0.7.1`,
  `/dependencies`, `/owners`, `/versions`) and GitHub commit check of
  07ecc19722baf8cf9e16e2756966d78f7404bdb7.
- Toolchain: cargo 1.100.1 / rustc 1.100.1 (shared `CARGO_HOME=/root/.cargo`,
  `CARGO_TARGET_DIR` pointed inside the temp dir).

Disk `/home/node`:
- before: `df -h /home/node` -> `/dev/vdc 49G 29G 20G 60% /home/node`
  (20G available).
- after cleanup: `/dev/vdc 49G 32G 18G 64% /home/node` (18G available; the
  difference is build artifacts built and then deleted inside the temp dir;
  no files left in /home/node/tmp/aw-*).
- Temp dirs deleted: `/home/node/tmp/aw-s80-rustyflac`,
  `/home/node/tmp/aw-s80-memdio-home` (memdio search used a throwaway HOME with
  a COPY of the production backup, never the live store; copy deleted).

No live memdio store was opened; no repo source besides this note changed.
