# P5-C3-L1-40-DP-S26 — L1-40 of `c3-native-python-byte-parity-final-s24.txt`

**Task:** quote lines 1-40 verbatim of `phase5-results/c3-native-python-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size / lines | 5,516 B / 73 lines |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |

## L1-40 (verbatim)

```
# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST (FINAL FREEZE s24)
# Repo: /home/node/work/memdio
# Branch: phase5-parity
# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)
# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
# OS: Debian GNU/Linux 12 (bookworm)
# UTC evidence header captured: 2026-12-17T07:52:14Z
# Frozen snapshot: phase5-results/source-snapshot-final-s24
#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6
#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808
#   manifest.sha256 matches: True
#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88
#   entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759
#   snapshot self-verification: RESULT: PASS
# Native extension / build provenance:
#   path: .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5
#   size: 9188200
#   mtime_utc: 2026-12-17T07:47:33Z
#   abi: cpython-311-x86_64-linux-gnu (Python 3.11.2, EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so; CPython 3.11 extension module (cdylib); CPython symbols left undefined and resolved at dlopen)
#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped
#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]
#   undefined_cpython_symbols: 81
#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked
#   working_directory: memdio-rs (repo root /home/node/work/memdio)
#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z
#   build_task: P5-C12-TOOLCHAIN-FIX (s24)
#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log
#   toolchain: maturin=maturin 1.16.0; rustc=rustc 1.85.0 (4d91de4e4 2025-02-17); cargo=cargo 1.85.0 (d73d2caf9 2024-12-31); target=x86_64-unknown-linux-gnu; pyo3=0.29.3; pin=1.85.0
#   rustup_active_toolchain: 1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')
#   source_matches_build_inputs: True
#   build_inputs_sha256:
#     deny.toml: 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8
#     memdio-rs/Cargo.lock: d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95
#     memdio-rs/Cargo.toml: 326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223
#     memdio-rs/build.rs: deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379
#     memdio-rs/rust-toolchain.toml: c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd
#     memdio-rs/src/dsp.rs: 114e732ac35fb6b56a4c5fd5d33a2f4229a35f1838e6b995af4a41dc76e2fa10
#     memdio-rs/src/lib.rs: d670863078920ff04a90e936cf7b0a71212e26fd5959f2921ce3b1f714b12461
```

No line in L1-40 is empty. All lines end with a single LF.

## Result

L1-40 quoted above: the criterion-3 header and metadata (repo/branch/HEAD, command, cwd, env, UTC window, snapshot manifest and its sha256, Python/pytest, platform, host), the native-extension provenance (build window/task/log, toolchain, rustup active toolchain, `source_matches_build_inputs: True`, build-input hashes), and the first RUN lines. Whole file: 5,516 B, 73 lines, SHA-256 `7dbc44e7…6ce75`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-l1-40-dp-s26.md` | created (this report) |
