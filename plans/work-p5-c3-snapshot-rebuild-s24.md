# P5 C3 snapshot rebuild — session 24

**Requested:** rebuild the native extension from the exact content-addressed snapshot, then rerun
Criterion 3 against that extension. **Outcome: BLOCKED.** The snapshot source was built only in a fresh
temporary copy, and both build attempts failed before producing an extension. No live `memdio-rs` source
was edited; no Git-mutating command or benchmark was run. The prior C3 evidence file was not overwritten
or refreshed because it would otherwise imply a snapshot/source pairing that the build did not establish.

## Snapshot and source identity

- Snapshot: `phase5-results/source-snapshot-s24/`, ID
  `p5-stable-s24-20261217T043400Z-07a76158`.
- Manifest SHA-256:
  `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
- `python3 phase5-results/source-snapshot-s24/verify_snapshot.py` returned `RESULT: PASS`, 691/691
  files verified.
- The exact `tree/memdio-rs/` directory (31 files) was copied to the unique temporary build directory
  `/tmp/opencode/p5-c3-snapshot-rebuild.ZClf4o/memdio-rs`; all 31 copied file hashes matched the
  snapshot. Build attempts used that copy as the current working directory, not the live `memdio-rs/`.
- Relevant live-vs-snapshot drift is confirmed: `Cargo.lock`, `build.rs`, `src/lib.rs`,
  `src/multichannel.rs`, and `rust-toolchain.toml` differ. The test module, `_parity_native.py`,
  `Cargo.toml`, `src/dsp.rs`, Python ECC/reference sources match. Therefore the live tree is **not** an
  equivalent substitute for the captured snapshot.

## Build attempts and blocking errors

The snapshot requests `maturin develop --locked`. First attempt, from the temporary snapshot crate:

```text
VIRTUAL_ENV=/home/node/work/memdio/.venv /home/node/work/memdio/.venv/bin/maturin develop --locked
```

It selected the snapshot's pinned Rust 1.79.0 and failed before compilation because the locked
`pyo3 0.29.0` / `pyo3-build-config 0.29.0` dependency graph requires Rust 1.83. Exact diagnostic:

```text
error: rustc 1.79.0 is not supported by the following packages:
  pyo3@0.29.0 requires rustc 1.83
  pyo3-build-config@0.29.0 requires rustc 1.83
Either upgrade rustc or select compatible dependency versions with
`cargo update <name>@<current-ver> --precise <compatible-ver>`
```

Because Cargo updates would violate `--locked` and change the dependency graph, no update was attempted.
The locally available stable toolchain is rustc/cargo 1.100.1. A second attempt used it without changing
snapshot files:

```text
RUSTUP_TOOLCHAIN=stable VIRTUAL_ENV=/home/node/work/memdio/.venv /home/node/work/memdio/.venv/bin/maturin develop --locked
```

Compilation stopped in the snapshot's `build.rs` at line 80:

```text
error[E0432]: unresolved import `pyo3_build_config::pyo3_build_script_impl::resolve_interpreter_config`
  --> build.rs:80:5
   |
80 | use pyo3_build_config::pyo3_build_script_impl::resolve_interpreter_config;
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^--------------------------
   |                                                no `resolve_interpreter_config` in `pyo3_build_script_impl`
```

The existing locked `pyo3-build-config 0.29.0` does not export the API used by the captured `build.rs`.
Resolving this requires a source/dependency/toolchain change, which would no longer be an exact build of
the preserved snapshot. No such change was made in the temporary copy or the repository.

## Native binary and test status

- Neither build produced/installed a new extension. The existing venv extension remains unchanged at
  `/home/node/work/memdio/.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`,
  SHA-256 `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3`, mtime
  `2026-12-17 03:38:16.843074459 +0000`. This is the stale binary identified by the review; it is **not**
  reported as a rebuild or evidence for snapshot-source parity.
- The requested pytest command was **not rerun**, because the only installed extension is the known
  mismatched binary. Running it would not resolve the review and could produce misleading evidence.
- `phase5-results/c3-native-python-byte-parity-s24.txt` is unchanged and remains historical/observational;
  do not treat its previous 11-pass result as acceptance against the snapshot source.

## Exact commands and environment notes

Snapshot verification:

```text
python3 phase5-results/source-snapshot-s24/verify_snapshot.py
OK   manifest.json sha256 dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
OK   identity_digest 07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55
OK   snapshot p5-stable-s24-20261217T043400Z-07a76158: 691/691 files, 18850739 bytes
RESULT: PASS
exit=0
```

Build attempt 1: exit 1, UTC `2026-12-17T06:59:29Z`–`06:59:29Z`.
Build attempt 2: exit 1, UTC `2026-12-17T06:59:34Z`–`06:59:35Z`.
Tools: maturin 1.16.0; stable rustc 1.100.1; cargo 1.100.1; CPython 3.11.2. No other cargo/rustc/maturin
build was active when checked before starting. Both full command diagnostics and failure causes are
captured above; no successful build output or new binary hash exists.

The repository `.venv` initially had no `pip` module, so `python -m ensurepip --default-pip` was run to
prepare maturin's install path. This changed only the local virtual environment; it changed no repository
source or Git state. Both failed builds stopped before extension installation, and the existing extension
hash/mtime above were rechecked unchanged.

## Required next step

The snapshot requires an authorized repair decision for its build provenance/source pairing (for example,
regenerate a new content-addressed snapshot from a buildable source/dependency state, with approved Rust
build configuration and lockfile). Then build with the recorded exact `maturin develop --locked` command
from that approved snapshot in an isolated environment, record its new binary hash/build provenance, and
rerun the required `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_native_python_byte_parity.py`, requiring exit 0 and zero skips/failures. Until this occurs,
Criterion 3 acceptance against snapshot s24 remains open.
