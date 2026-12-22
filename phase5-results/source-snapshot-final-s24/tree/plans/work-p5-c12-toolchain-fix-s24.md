# P5 C12 toolchain/MSRV fix — s24 (work record)

**Verdict: implemented and locally verified. `C12-VERDICT=PASS` for the five required checks plus the native parity pytest on the pinned 1.85.0 toolchain.**
Read-only with respect to Git: no `commit`, `push`, `tag`, or index mutation was performed. All changes are working-tree edits.

- Repo: `/home/node/work/memdio`, branch `phase5-parity`, HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (dirty worktree).
- Host: Debian GNU/Linux 12 (bookworm), x86_64, CPython 3.11.2.
- Inputs read first: `rust-ai-tooling.md`, `plans/review-p5-c12-finish-fix-s24.md`, `plans/review-p5-c12-finish-s24.md`, `decisions.md` (vote `v1797491336`, closed option **A**).

## 1. Review items → what was done

| Review requirement (`review-p5-c12-finish-fix-s24.md` / `-finish-s24.md`) | Resolution |
|---|---|
| Toolchain must be reproducible and ≥ 1.83, not floating `stable` | `rust-toolchain.toml` pins `channel = "1.85.0"` (exact), keeps `profile = "minimal"` and components; local 1.85.0 installed via rustup |
| CI must select the same compiler | `rust.yml` ×2 and `parity.yml` ×1 changed `toolchain: "1.79.0"` → `"1.85.0"`; no other workflow content touched |
| Build contract must state the MSRV | `memdio-rs/Cargo.toml` gains `rust-version = "1.85"` (matches pin and workflows) |
| MSRV change must be recorded as an approved exception | `decisions.md` carries `## v1797491336` with `Decision: A` and gains a matching `## Phase 5 C12 MSRV exception` record; `rust-toolchain.toml` / `Cargo.toml` comments point at it. `rust-ai-tooling.md` updated to the pinned 1.85.0 contract (former 1.79 references at lines 5, 26, 62) |
| Lock/advisory drift must be resolved, not excepted | `cargo update -p serde_json` (1.0.154 → 1.0.157, fixes RUSTSEC-2026-0649/-0650/-0659) and `cargo update -p serde` (1.0.229 yanked → 1.0.230); pyo3 stack 0.29.3 retained |
| Native binding must be rebuilt with recorded hash/ABI/provenance | `maturin develop --locked` on 1.85.0; `.so` sha256, size, Build ID and versions recorded (§5) |
| Five checks must be rerun with versioned, no-clobber evidence | all five exit 0 in `phase5-results/c12-raw-final-s24-fix2/`; canonical `phase5-results/c12-rust-verification-loop.txt` refreshed; previous file preserved |
| `MEMDIO_PARITY_REQUIRE=1` pytest rerun | 11 passed, exit 0, same rebuilt binding |
| Only you edit Cargo.toml/Cargo.lock/build.rs/rust-toolchain.toml/rust.yml/parity.yml | Done; the only workflow delta in this session is the three toolchain values |

## 2. Exact changes

| File | Change | sha256 after |
|---|---|---|
| `memdio-rs/rust-toolchain.toml` | `channel = "stable"` → `"1.85.0"`; history/exception comment rewritten | `c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` |
| `memdio-rs/Cargo.toml` | added `rust-version = "1.85"` (pyo3 stays `0.29`) | `326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` |
| `memdio-rs/Cargo.lock` | serde_json 1.0.157, serde/serde_core/serde_derive 1.0.230, pyo3 stack 0.29.3 | `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` |
| `.github/workflows/rust.yml` | 2 × `toolchain: "1.79.0"` → `"1.85.0"` (lines 42, 103) | `0653bce5ef991a7baefacc7f1971fd3b42aa8bc9e1e32c6abcdb18deaf8c975c` |
| `.github/workflows/parity.yml` | 1 × `toolchain: "1.79.0"` → `"1.85.0"` (line 50); all other edits preserved | `1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb` |
| `memdio-rs/tests/byte_parity.rs` | `flat_slots()`: unstable `as_chunks::<4>()` → `chunks_exact(4)` (required to compile on 1.85.0; not stable until later) | `9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e` |
| `memdio-rs/build.rs` | pyo3 0.29 API (`resolve_build_config(&target_triple_from_env())`, `lib_name()`), already present; verified by build | `deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` |
| `decisions.md` | appended `## Phase 5 C12 MSRV exception (approved 2026-12-17; vote v1797491336 Decision A)` recording the 1.85.0 pin and rejecting the 0.26 revert | `e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42` |
| `rust-ai-tooling.md` | updated the project/toolchain contract references (former 1.79 → pinned 1.85.0 with approved exception) at lines 5, 26, 62 | `960900d711de000c6e09d50ccf4d91201f58bb6f792f563db6370c5bbcf09f94` |

### 2.1 `rust-toolchain.toml` (final)

```toml
[toolchain]
channel = "1.85.0"
profile = "minimal"
components = ["rustfmt", "cargo", "clippy"]
```

### 2.2 Workflow delta (only this)

```diff
--- a/.github/workflows/rust.yml
+++ b/.github/workflows/rust.yml
@@ line 42 (rust-test) and line 103 (rust-wheel)
-          toolchain: "1.79.0"
+          toolchain: "1.85.0"
--- a/.github/workflows/parity.yml
+++ b/.github/workflows/parity.yml
@@ line 50 (parity)
-          toolchain: "1.79.0"
+          toolchain: "1.85.0"
```

The large `parity.yml` diff visible in `git diff` (red-leg hardening, `--junitxml`, `pytest-logs`, `set -euo pipefail`) predates this task and was **not** modified; only the single toolchain line was touched. Both files parse cleanly (`yaml.safe_load`) and the only `with: toolchain:` values are `1.85.0`:

```
.github/workflows/rust.yml   YAML_OK jobs=['rust-test','rust-wheel']; toolchain=1.85.0 (both)
.github/workflows/parity.yml YAML_OK jobs=['parity'];                  toolchain=1.85.0
```

### 2.3 Toolchain installation (reproducible)

```
$ rustup toolchain install 1.85.0 --profile minimal --component rustfmt,clippy
info: syncing channel updates for 1.85.0-x86_64-unknown-linux-gnu
info: latest update on 2025-02-20 for version 1.85.0 (4d91de4e4 2025-02-17)
info: downloading 5 components
  1.85.0-x86_64-unknown-linux-gnu installed - rustc 1.85.0 (4d91de4e4 2025-02-17)

$ rustup component list --toolchain 1.85.0 --installed
cargo-x86_64-unknown-linux-gnu
clippy-x86_64-unknown-linux-gnu
rust-std-x86_64-unknown-linux-gnu
rustc-x86_64-unknown-linux-gnu
rustfmt-x86_64-unknown-linux-gnu

$ cd memdio-rs && rustup show
active toolchain: 1.85.0-x86_64-unknown-linux-gnu
rustc 1.85.0 (4d91de4e4 2025-02-17)
cargo 1.85.0 (d73d2caf9 2024-12-31)
rustfmt 1.8.0-stable (4d91de4e48 2025-02-17)
clippy 0.1.85 (4d91de4e48 2025-02-17)
```

`1.79.0` remains installed but is no longer selected. No `RUSTC_WRAPPER` was set/unset and kache was not modified.

### 2.4 Lock/advisory resolution

```
$ cd memdio-rs
$ cargo update -p serde_json
    Updating crates.io index
     Locking 1 package to latest compatible version
    Updating serde_json v1.0.154 -> v1.0.157
$ cargo update -p serde
    Updating crates.io index
     Locking 3 packages to latest compatible versions
    Updating serde v1.0.229 -> v1.0.230
    Updating serde_core v1.0.229 -> v1.0.230
    Updating serde_derive v1.0.229 -> v1.0.230
```

Resulting versions: `pyo3`/`pyo3-build-config`/`pyo3-ffi`/`pyo3-macros`/`pyo3-macros-backend` 0.29.3; `serde_json` 1.0.157; `serde*` 1.0.230. `cargo deny check` → `advisories ok, bans ok, licenses ok, sources ok`.

Non-fatal only: three `license-not-encountered` **warnings** for the `0BSD`, `Unlicense` and `Zlib` allowances in `deny.toml` (unused allowances, exit 0). Not suppressed.

### 2.5 Source compatibility fix

`memdio-rs/tests/byte_parity.rs` used `golden.as_chunks::<4>()` (unstable at 1.85.0, `error[E0658]`). Replaced with the stable equivalent, semantics unchanged:

```rust
fn flat_slots(golden: &[u8]) -> Vec<[u8; 4]> {
    golden
        .chunks_exact(4)
        .map(|chunk| [chunk[0], chunk[1], chunk[2], chunk[3]])
        .collect()
}
```

## 3. Five required checks — exact commands and results

Run sequentially from `memdio-rs/` with the pinned toolchain; raw logs in `phase5-results/c12-raw-final-s24-fix2/`.

| # | Command | UTC window | Exit |
|---|---|---|---|
| 1 | `cargo fmt --check` | 07:46:04–07:46:05Z | 0 (no output) |
| 2 | `cargo clippy --all-targets -- -D warnings` | 07:46:05–07:46:07Z | 0 (0 warnings) |
| 3 | `cargo test --locked` | 07:46:07–07:46:08Z | 0 (115 tests) |
| 4 | `cargo machete` | 07:46:08Z | 0 |
| 5 | `cargo deny check` | 07:46:08–07:46:09Z | 0 |

```
# 3) cargo test --locked
running 29 tests  → test result: ok. 29 passed; 0 failed
running 72 tests  → test result: ok. 72 passed; 0 failed
running 5 tests   → test result: ok. 5 passed; 0 failed
running 8 tests   → test result: ok. 8 passed; 0 failed
running 1 test    → test result: ok. 1 passed; 0 failed
running 0 tests   → doctests, ok

# 4) cargo machete
cargo-machete didn't find any unused dependencies in this directory. Good job!

# 5) cargo deny check
advisories ok, bans ok, licenses ok, sources ok
```

## 4. Native parity pytest

```
$ MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q ../tests/test_native_python_byte_parity.py
...........                                                              [100%]
11 passed in 1.38s        # exit 0, 2026-12-17T07:46:10–07:46:11Z
```

## 5. Native binding provenance

```
$ cd memdio-rs && ../.venv/bin/maturin develop --locked      # exit 0
🐍 Found CPython 3.11 at /home/node/work/memdio/.venv/bin/python
📦 Built wheel for CPython 3.11 .../memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl
🛠 Installed memdio-rs-0.1.0
```

| Field | Value |
|---|---|
| Path | `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| Size | 9,188,200 B |
| ELF Build ID | `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| ABI | `cpython-311-x86_64-linux-gnu` (CPython 3.11.2), non-abi3 cdylib |
| Toolchain | rustc/cargo 1.85.0, maturin 1.16.0, pyo3 0.29.3 |

Build inputs (sha256, unchanged before/after the run): `Cargo.toml 326053e5…`, `Cargo.lock d424815f…`, `build.rs deab561b…`, `rust-toolchain.toml c5d4a3a3…`, `src/lib.rs d6708630…`, `src/dsp.rs 114e732a…`, `src/multichannel.rs bfa3b2f1…`, `tests/byte_parity.rs 9bfab806…`, `tests/dsp_parity_and_ecc.rs 36d90286…`, `deny.toml 65fe7562…`, `rust.yml 0653bce5…`, `parity.yml 1f46e543…`.

## 6. Evidence layout (no-clobber)

```
phase5-results/
  c12-rust-verification-loop.txt                        # canonical, refreshed; C12-VERDICT=PASS
  c12-rust-verification-loop-pre-toolchain-fix-s24.txt  # previous canonical (23,812 B, 04:36Z, stable=1.100.1)
  c12-raw-final-s24-fix2/                               # authoritative run for this fix
    fmt.log clippy.log test.log machete.log deny.log maturin-develop.log pytest-native-parity.log
    results.tsv versions.txt input-hashes.txt native-provenance.txt start_utc.txt end_utc.txt
  c12-raw-final-s24-toolchain-fix/                      # post-doc-edit confirmation run (all 5 checks + pytest exit 0;
                                                        #   pre/post hashes incl. rust-ai-tooling.md + decisions.md identical)
  c12-raw-final-s24-fix/                                # intermediate run (before rust-version added); kept
  c12-raw-final-s24/                                    # run that produced the superseded canonical file; kept
  c12-raw-final-s23*/ c12-raw-*.txt                     # older sessions; untouched
```

Canonical file sha256: `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (6,875 B).

A confirmation run after the `rust-ai-tooling.md` / `decisions.md` documentation updates (07:47:44–07:47:48Z) reran all five checks and the `MEMDIO_PARITY_REQUIRE=1` pytest on the same rebuilt binding: exit 0 for every step (`fmt`, `clippy`, `test --locked`, `machete`, `deny`, pytest 11 passed). Its pre/post hashes include the two documentation files and are identical; raw logs are in `phase5-results/c12-raw-final-s24-toolchain-fix/`.

Reproduce end-to-end:

```bash
cd memdio-rs
cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked \
  && cargo machete && cargo deny check \
  && ../.venv/bin/maturin develop --locked \
  && MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q ../tests/test_native_python_byte_parity.py
```

## 7. Limits, risks, follow-ups

- **Not CI evidence.** These are local Debian 12 runs; hosted matrix cells remain criterion 13 (`gh` unavailable here). The workflow pins are ready for CI but have not been executed remotely.
- **`deny.toml` warnings** are unused-allowance notices, not failures; left visible rather than suppressed.
- **`parity.yml`** carries unrelated pre-existing edits; this task changed only the toolchain value. A reviewer should confirm those edits remain intended.
- **Staging plans** that hash these files (`plans/work-p5-commit-staging-plan-fix-s24.md`) now hold stale hashes for `Cargo.toml` (`rust-version` added), `Cargo.lock`, `rust-toolchain.toml`, both workflows, `byte_parity.rs`, and `c12-rust-verification-loop.txt`, plus new `c12-raw-final-s24-fix*` / pre-fix files. Re-run that plan's capture/preflight before staging (it is designed to stop on exactly this drift).
- **`status.md` / `plans/phase5-test-mapping.md`** were not edited by this task; C12's status change to PASS should be reflected there by whoever owns the status roll-up.
- No `git commit`/`push`/`tag`; worktree left dirty by design.
