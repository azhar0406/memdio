# P5-C12-L1-50-CT-S26 — Lines 1–50 (verbatim) of `c12-rust-verification-loop.txt`

**Task:** Quote lines 1–50 of `phase5-results/c12-rust-verification-loop.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **107 lines / 6,875 bytes**, SHA-256 `743c2444…fe79`, tracked and clean (HEAD blob
`4bc8a784…`). Lines 1–50 (50 lines) form the **header and provenance block** of the criterion-12 Rust
verification-loop evidence record — every line begins with `#`. They cover: the refreshed title and
session/toolchain-fix banner (line 1, carrying an em dash); the repo, branch, and full HEAD SHA plus a
dirty-worktree note (lines 2–3); the cargo working directory (line 4); a blank line (line 5); the
**toolchain contract** section — the approved MSRV exception (channel pin `1.85.0`, component list,
`rust-version` pins, workflow edits to `rust.yml`/`parity.yml`, the pyo3 0.29 rationale, the vote id
`v1797491336`, and the two-line `rustup toolchain install` command, whose line 16 ends with a
continuation backslash) (lines 6–17); a blank line (line 18); the **dependency snapshot** (pyo3 0.29.3,
serde bumps, and the Cargo.lock SHA-256) (lines 19–23); a blank line (line 24); the **input hashes**
section (lines 25–37: a header plus eleven file SHA-256 entries — `Cargo.toml`, `Cargo.lock`, `build.rs`,
`rust-toolchain.toml`, `src/lib.rs`, `src/dsp.rs`, `src/multichannel.rs`, `tests/byte_parity.rs`,
`tests/dsp_parity_and_ecc.rs`, `deny.toml`, `.github/workflows/rust.yml`, and `.github/workflows/parity.yml`);
a blank line (line 38); the **VERSIONS** section (lines 39–46: rustc, cargo, rustfmt, clippy,
cargo-machete, cargo-deny, maturin); and the start of the **HOST** section (lines 47–50: a blank line,
the `HOST` header, the `uname` line, and the `PRETTY_NAME` line). The window **is not pure ASCII**: line
1 carries a single em dash (—, U+2014, shown `M-bM-^@M-^T` under `cat -A`).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| Size (bytes) | 6,875 |
| Lines (`wc -l`) | 107 |
| SHA-256 | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| Git blob | `4bc8a7848e1deeb4cfcd0bd2844f841de187ffee` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c12-rust-verification-loop.txt` | 107 |
| Bytes | `wc -c c12-rust-verification-loop.txt` | 6,875 |
| SHA-256 | `sha256sum c12-rust-verification-loop.txt` | `743c2444…fe79` |

## Lines 1–50 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` |
| 2 | `# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 3 | `#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)` |
| 4 | `# Working directory for cargo steps: /home/node/work/memdio/memdio-rs` |
| 5 | `#` |
| 6 | `# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)` |
| 7 | `#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),` |
| 8 | `#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].` |
| 9 | `#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).` |
| 10 | `#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".` |
| 11 | `#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".` |
| 12 | `#   No other workflow content touched (red-leg / junit / logging edits preserved).` |
| 13 | `#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;` |
| 14 | `#   decisions.md records "Decision: A" for v1797491336.` |
| 15 | `#   No RUSTC_WRAPPER set/unset; kache left configured as-is.` |
| 16 | `#   Local toolchain installed with: rustup toolchain install 1.85.0 \` |
| 17 | `#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)` |
| 18 | `#` |
| 19 | `# DEPENDENCY SNAPSHOT (resolved this run)` |
| 20 | `#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3` |
| 21 | `#   serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)` |
| 22 | `#   serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)` |
| 23 | `#   Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` |
| 24 | `#` |
| 25 | `# INPUT HASHES (sha256, taken immediately before the checks; re-checked unchanged after)` |
| 26 | `#   326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml` |
| 27 | `#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock` |
| 28 | `#   deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs` |
| 29 | `#   c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml` |
| 30 | `#   d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs` |
| 31 | `#   114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs` |
| 32 | `#   bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs` |
| 33 | `#   9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs` |
| 34 | `#   36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs` |
| 35 | `#   65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml` |
| 36 | `#   0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c  .github/workflows/rust.yml` |
| 37 | `#   1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb  .github/workflows/parity.yml` |
| 38 | `#` |
| 39 | `# VERSIONS` |
| 40 | `#   rustc 1.85.0 (4d91de4e4 2025-02-17)` |
| 41 | `#   cargo 1.85.0 (d73d2caf9 2024-12-31)` |
| 42 | `#   rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)` |
| 43 | `#   clippy 0.1.85 (4d91de4e48 2025-02-17)` |
| 44 | `#   cargo-machete 0.10.1` |
| 45 | `#   cargo-deny 0.22.3` |
| 46 | `#   maturin 1.16.0` |
| 47 | `#` |
| 48 | `# HOST` |
| 49 | `#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux` |
| 50 | `#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` |

Raw verbatim (no prefix):

```
# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)
# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e
#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)
# Working directory for cargo steps: /home/node/work/memdio/memdio-rs
#
# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)
#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),
#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].
#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).
#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".
#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".
#   No other workflow content touched (red-leg / junit / logging edits preserved).
#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;
#   decisions.md records "Decision: A" for v1797491336.
#   No RUSTC_WRAPPER set/unset; kache left configured as-is.
#   Local toolchain installed with: rustup toolchain install 1.85.0 \
#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)
#
# DEPENDENCY SNAPSHOT (resolved this run)
#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3
#   serde_json 1.0.154 -> 1.0.157 (RUSTSEC-2026-0649, -0650, -0659)
#   serde, serde_core, serde_derive 1.0.229 -> 1.0.230 (1.0.229 was yanked)
#   Cargo.lock sha256 (this snapshot): d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
#
# INPUT HASHES (sha256, taken immediately before the checks; re-checked unchanged after)
#   326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223  memdio-rs/Cargo.toml
#   d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95  memdio-rs/Cargo.lock
#   deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379  memdio-rs/build.rs
#   c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd  memdio-rs/rust-toolchain.toml
#   d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461  memdio-rs/src/lib.rs
#   114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10  memdio-rs/src/dsp.rs
#   bfa3b2f15f1a8747f38f91d0cf0abdbe43ca69c790ea1fbf96db2b6efa5f987a  memdio-rs/src/multichannel.rs
#   9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e  memdio-rs/tests/byte_parity.rs
#   36d90286b1e9896e099e638aadec81ad48af957213e54b5b3480b69b1f6c6a85  memdio-rs/tests/dsp_parity_and_ecc.rs
#   65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8  deny.toml
#   0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c  .github/workflows/rust.yml
#   1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb  .github/workflows/parity.yml
#
# VERSIONS
#   rustc 1.85.0 (4d91de4e4 2025-02-17)
#   cargo 1.85.0 (d73d2caf9 2024-12-31)
#   rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)
#   clippy 0.1.85 (4d91de4e48 2025-02-17)
#   cargo-machete 0.10.1
#   cargo-deny 0.22.3
#   maturin 1.16.0
#
# HOST
#   Linux a7yr9xquq7 7.0.0-38-generic x86_64 GNU/Linux
#   PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"
```

## Notes on the window

- **Line 1** — the refreshed title: `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17
  (session 24, toolchain fix)`. The dash between `LOOP` and `REFRESHED` is an em dash (U+2014, shown
  `M-bM-^@M-^T` under `cat -A`); it is the sole non-ASCII character in the window.
- **Line 2** — repo, branch, and full HEAD SHA `64fae9be3e4e729893fcbe87dc66d3e42e71062e`.
- **Line 3** — the dirty-worktree parenthetical (MSRV pin, lock, test-source edits; no
  commit/push/tag), indented eight spaces to align under the `Repo:` label.
- **Line 4** — cargo working directory `/home/node/work/memdio/memdio-rs`.
- **Line 5** — blank.
- **Lines 6–17** — the **toolchain contract** section. Line 6 is the section header citing the
  approved MSRV exception (supervisor vote `v1797491336 = A`). Lines 7–17 are indented sub-notes:
  the `rust-toolchain.toml` channel pin (`"1.85.0"`), component list, the `Cargo.toml` `rust-version`
  pin, the two workflow edits (`rust.yml` lines 42/103, `parity.yml` line 50), the pyo3 0.29
  rationale (RUSTSEC-2026-0176/0177), the `decisions.md` "Decision: A" record, the `RUSTC_WRAPPER`
  note, and the two-line `rustup toolchain install` command. **Line 16 ends with a continuation
  backslash** (`…install 1.85.0 \`), which joins it to line 17 (`#     --profile minimal
  --component rustfmt,clippy   (rustup 1.29.3)`).
- **Line 18** — blank.
- **Lines 19–23** — the **dependency snapshot**: the pyo3 0.29.3 crate set, the serde_json and serde
  bumps (with RUSTSEC advisories and the yanked 1.0.229 note), and the Cargo.lock SHA-256.
- **Line 24** — blank.
- **Lines 25–37** — the **input hashes** section header (line 25) and eleven file SHA-256 entries
  (`Cargo.toml`, `Cargo.lock`, `build.rs`, `rust-toolchain.toml`, `src/lib.rs`, `src/dsp.rs`,
  `src/multichannel.rs`, `tests/byte_parity.rs`, `tests/dsp_parity_and_ecc.rs`, `deny.toml`,
  `.github/workflows/rust.yml`, and `.github/workflows/parity.yml`), each
  formatted as `<sha256>  <path>` with two spaces between the hash and path.
- **Line 38** — blank.
- **Lines 39–46** — the **VERSIONS** section: `rustc`, `cargo`, `rustfmt`, `clippy`, `cargo-machete`,
  `cargo-deny`, and `maturin`.
- **Lines 47–50** — the start of the **HOST** section: a blank line (47), the `HOST` header (48), the
  `uname` line (49), and the `PRETTY_NAME` line (50).

## Non-ASCII inventory (window L1–50)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 1 |

Under `cat -A` the em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 1–50 of `c12-rust-verification-loop.txt` (6,875 B / 107 L, tracked and clean, blob
`4bc8a784…`) are quoted verbatim above. This 50-line window is the record's header and provenance
block: the refreshed criterion-12 title (with an em dash), repo/branch/HEAD and dirty-worktree note,
the cargo working directory, the toolchain-contract section (approved MSRV exception `v1797491336 =
A`, including the line-16 continuation backslash on the `rustup toolchain install` command), the
dependency snapshot, the input-hashes section (eleven files, two-space hash/path separator), the
VERSIONS section, and the start of the HOST section. The only non-ASCII character is an em dash (U+2014)
on line 1.
