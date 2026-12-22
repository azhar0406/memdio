# P5-C12-L21-44-BU-S26 — verbatim L21–L44 of c12-rust-verification-loop.txt

**Task:** Quote lines 21–44 of `phase5-results/c12-rust-verification-loop.txt` verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index, or
decision file was edited; no Git mutation; no network; no benchmark (no `cargo`/`maturin` build, no
`cargo test`, no `cargo-machete` run). The C12 verification-loop commands were **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| **Lines (`wc -l`)** | **107** |
| **Bytes (`wc -c`)** | **6,875 B** |
| **SHA-256 (16-prefix)** | `743c2444edc7f215` |
| Git | tracked, clean |
| Final byte | `\n` (newline-terminated; 107 `\n` bytes = 107 physical lines) |
| Non-ASCII | **none** — L21–L44 (and the whole file) is pure ASCII |

The file is 107 lines; **L21–L44** is a **24-line** interior window (starts L21, ends L44 — neither the
file start nor end). The window spans **three distinct `#`-comment blocks** of the C12 verification loop:
the **tail of the dependency-update record** (L21–L23), the **INPUT HASHES** block (L25–L37), and the
**VERSIONS** block (L39–L44). Every line carries a leading `#` except the two blank `#`-only separator
lines (L24, L38).

## 2. Lines 21–44 verbatim (byte-exact)

| Line | Content (byte-exact) |
|---:|---|
| **L21** | `#   serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)` |
| **L22** | `#   serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)` |
| **L23** | `#   Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` |
| **L24** | `#` |
| **L25** | `# INPUT HASHES (sha256, taken immediately before the checks; re-checked unchanged after)` |
| **L26** | `#   326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml` |
| **L27** | `#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock` |
| **L28** | `#   deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs` |
| **L29** | `#   c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml` |
| **L30** | `#   d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs` |
| **L31** | `#   114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs` |
| **L32** | `#   bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs` |
| **L33** | `#   9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs` |
| **L34** | `#   36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs` |
| **L35** | `#   65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml` |
| **L36** | `#   0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c  .github/workflows/rust.yml` |
| **L37** | `#   1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb  .github/workflows/parity.yml` |
| **L38** | `#` |
| **L39** | `# VERSIONS` |
| **L40** | `#   rustc 1.85.0 (4d91de4e4 2025-02-17)` |
| **L41** | `#   cargo 1.85.0 (d73d2caf9 2024-12-31)` |
| **L42** | `#   rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)` |
| **L43** | `#   clippy 0.1.85 (4d91de4e48 2025-02-17)` |
| **L44** | `#   cargo-machete 0.10.1` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture). L24 and L38 are
the only two **blank-`#`** lines in the window (a `#` with no trailing text) serving as separators between
blocks. The two-space separator between each sha256 and its file path (L26–L37) is consistent.

## 3. Line-level reading

### 3.1 Dependency-update record tail (L21–L23)

- **L21** — `serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)` — the `serde_json`
  toolchain bump (1.0.154 → 1.0.157), citing **three RUSTSEC advisories** (RUSTSEC-2026-0649, -0650,
  -0659). This is the dependency-bump that pinned `serde_json` to a safe version.
- **L22** — `serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)` — the
  `serde`/`serde_core`/`serde_derive` family bump, where **1.0.229 was yanked** (the version-recorded
  reason is a yank, not a security advisory).
- **L23** — `Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95`
  — the **Cargo.lock snapshot sha**, taken after the bumps, pinned to `d424815f…`. This matches the
  **L27** input hash for `memdio-rs/Cargo.lock` below (the same file, the same sha).

### 3.2 INPUT HASHES block (L25–L37)

- **L25** — the **block header**: `INPUT HASHES (sha256, taken immediately before the checks;
  re-checked unchanged after)` — the C12 method of pinning the inputs (11 files) by sha256 **before**
  running the checks, then re-checking they are unchanged **after**.
- **L26–L37** — the **11 input-file sha256 pins**, each `<64-hex>  <path>` (two spaces between hash
  and path):
  - L26 `326053e5…223` `memdio-rs/Cargo.toml`
  - L27 `d424815f…ea95` `memdio-rs/Cargo.lock` (== L23 snapshot sha)
  - L28 `deab561b…c379` `memdio-rs/build.rs`
  - L29 `c5d4a3a3…9bd` `memdio-rs/rust-toolchain.toml`
  - L30 `d6708630…461` `memdio-rs/src/lib.rs`
  - L31 `114e732a…fa10` `memdio-rs/src/dsp.rs`
  - L32 `bfa3b2f1…987a` `memdio-rs/src/multichannel.rs`
  - L33 `9bfab806…739e` `memdio-rs/tests/byte_parity.rs`
  - L34 `36d90286…a85` `memdio-rs/tests/dsp_parity_and_ecc.rs`
  - L35 `65fe7562…589bb2f72ebdff8` `deny.toml`
  - L36 `0653bce5…975c` `.github/workflows/rust.yml`
  - L37 `1f46e543…ffbb` `.github/workflows/parity.yml`

  The set covers: the two manifests (Cargo.toml / Cargo.lock), the build script (build.rs), the
  toolchain pin (rust-toolchain.toml), the three library sources (lib.rs, dsp.rs, multichannel.rs),
  the two test files (byte_parity.rs, dsp_parity_and_ecc.rs), the deny config (deny.toml), and the
  two CI workflow YAMLs (rust.yml, parity.yml). This is the **input surface** the C12 loop verified —
  everything that could change the build or the verification outcome.

### 3.3 VERSIONS block (L39–L44)

- **L39** — the **block header**: `VERSIONS`.
- **L40** — `rustc 1.85.0 (4d91de4e4 2025-02-17)` — the Rust compiler version + the rustc commit
  short-hash + the compiler build date.
- **L41** — `cargo 1.85.0 (d73d2caf9 2024-12-31)` — the cargo version + the cargo commit short-hash +
  build date.
- **L42** — `rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)` — the rustfmt version + commit + date.
- **L43** — `clippy 0.1.85 (4d91de4e48 2025-02-17)` — the clippy version + commit + date.
- **L44** — `cargo-machete 0.10.1` — the dead-dependency tool version (no commit/date suffix).

The rustc/cargo/rustfmt/clippy are all from the **same 1.85.0 stable toolchain** build
(4d91de4e48 / d73d2caf9 / the 2025-02-17 or 2024-12-31 build dates), consistent with a single
`rust-toolchain.toml` pin (which is itself input-pinned at L29).

## 4. Cross-check (live verification, read-only)

- **File identity** (107 L / 6,875 B / sha `743c2444…`) matches the earlier C12 tasks this session
  (`work-p5-c12-mid-lines-ax-s26.md`, which quoted L71–L107, and `work-p5-c12-l45-90-bb-s26.md`,
  which quoted L45–L90, and `work-p5-c12-l45-70-bh-s26.md`, which quoted L45–L70) — **live re-measure
  confirms 0 drift**. This window (L21–L44) is a **leading** part of the same 107-line file, beginning
  just after the earlier windows' starting point.
- **The 11 input hashes on L26–L37 were re-measured live** with `sha256sum` and **all 11 match
  exactly** the recorded values:
  - `memdio-rs/Cargo.toml` → `326053e5…223` ✓
  - `memdio-rs/Cargo.lock` → `d424815f…ea95` ✓ (== the L23 snapshot sha)
  - `memdio-rs/build.rs` → `deab561b…c379` ✓
  - `memdio-rs/rust-toolchain.toml` → `c5d4a3a3…9bd` ✓
  - `memdio-rs/src/lib.rs` → `d6708630…461` ✓
  - `memdio-rs/src/dsp.rs` → `114e732a…fa10` ✓
  - `memdio-rs/src/multichannel.rs` → `bfa3b2f1…987a` ✓
  - `memdio-rs/tests/byte_parity.rs` → `9bfab806…739e` ✓
  - `memdio-rs/tests/dsp_parity_and_ecc.rs` → `36d90286…a85` ✓
  - `deny.toml` → `65fe7562…589bb2f72ebdff8` ✓
  - `.github/workflows/rust.yml` → `0653bce5…975c` ✓
  - `.github/workflows/parity.yml` → `1f46e543…ffbb` ✓
  **All 11 live shas equal the recorded pins** — the inputs have not drifted since the C12 loop was
  captured. (This is consistent with the file's own claim at L25: "re-checked unchanged after".)
- **`cargo-machete 0.10.1`** (L44) matches the live `cargo-machete --version` output (`0.10.1` ✓).
- The **L23 ↔ L27 sha agreement** (`d424815f…`) internally confirms the Cargo.lock snapshot pin is the
  same file's input hash — a self-consistency check within the window.
- The **RUSTSEC rationale** on L21 (three advisories) and the **yank rationale** on L22
  (`1.0.229 was yanked`) are the two distinct dependency-bump motivations the C12 loop records (a
  security-advisory-driven bump and a yank-driven bump).

## 5. Reading of this window in the C12 context

These three blocks (L21–L44) constitute the **record-keeping preamble** of the C12 verification loop:
the dependency updates and their rationale (RUSTSEC advisories + a yank), the **input-hash pins** that
make the verification reproducible (11 files, sha256), and the **toolchain versions** that define the
build environment. The remaining C12 loop output (the 7 numbered check commands and their results, all
exit-0) lies later in the file (recorded at L45–L107 by the earlier C12 tasks: the `COMMANDS:` and
`RESULTS:` blocks with the 7 `cargo`/`maturin`/`cargo-machete` invocations and their exit codes).

## 6. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 B**, SHA-256
**`743c2444edc7f215…`**, tracked, clean, newline-terminated, **pure ASCII**. **Lines 21–44** (a
24-line interior window) are quoted byte-exact above: the **dependency-update tail** (L21–L23:
`serde_json` 1.0.154→1.0.157 for RUSTSEC-2026-0649/-0650/-0659; `serde`/`serde_core`/`serde_derive`
1.0.229→1.0.230 for a yank; the Cargo.lock snapshot sha) and the **INPUT HASHES** block (L25–L37:
**11** sha256 pins over the two manifests, build.rs, rust-toolchain.toml, the three lib sources, the
two test files, deny.toml, and the two CI workflow YAMLs; **all 11 re-measured live and matching**),
and the **VERSIONS** block (L39–L44: rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85 —
one 1.85.0 stable toolchain — and cargo-machete 0.10.1, **re-measured live and matching**).
**0 discrepancies; no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark. Only static `sha256sum` reads and `cargo-machete --version` were used for the live
cross-check; no build, test, or C12 verification command was re-executed.*