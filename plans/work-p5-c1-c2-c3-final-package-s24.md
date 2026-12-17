# WORK — P5 criteria 1–3 final evidence package (session 24)

**Task:** compile a unified summary of criterion 1–3 final evidence (identity, hashes, commands, exits, host/versions, caveats) from the three final evidence files, the final snapshot manifest and the rebuilt `.so` provenance.
**Mode:** READ-ONLY documentation. No cargo/maturin, no source edits, no Git mutations.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Host:** Debian GNU/Linux 12 (bookworm), Linux `a7yr9xquq7` 7.0.0-38-generic, x86_64.

## 1. Package identity

| Field | Value |
|---|---|
| Snapshot | `p5-final-s24-20261217T075112Z-faa149c6` (captured 2026-12-17T07:51:12Z) |
| Identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| `manifest.json` sha256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` (matches `manifest.sha256`) |
| Entries / bytes | 1542 (527 tracked, 24 modified; 1014 untracked; 1 venv-binary) / 30,602,759 |
| Native `.so` sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` (9,188,200 B, mtime 2026-12-17T07:47:33Z) |
| `.so` build | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked`, window 07:47:29–07:47:33Z, task `P5-C12-TOOLCHAIN-FIX` (s24) |
| ELF BuildID | `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` · ABI `cpython-311-x86_64-linux-gnu` |
| HEAD | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |

All three evidence files cite manifest `b3944c7e…` in their headers, tying them to this snapshot.

## 2. Toolchain / versions (common to the three files)

- Python 3.11.2 (`/home/node/work/memdio/.venv/bin/python`), pytest 9.2.0.
- rustc 1.85.0 (4d91de4e4 2025-02-17), cargo 1.85.0 (d73d2caf9 2024-12-31), maturin 1.16.0, pyo3 0.29.3, target `x86_64-unknown-linux-gnu`.
- Pin `1.85.0` in `memdio-rs/rust-toolchain.toml` (approved MSRV exception, vote `v1797491336` A).

## 3. Per-criterion results

### Criterion 1 — Golden vectors stable

| Item | Value |
|---|---|
| Command | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` |
| Runs | 2 (2026-12-17T07:52:10–11Z) |
| Exits | 0 / 0 |
| Output | `--check OK: no drift` (21 bytes each) |
| Verdict | **C1-VERDICT=PASS** |

### Criterion 2 — Rust byte parity

| Item | Value |
|---|---|
| Command | `cd memdio-rs && cargo test --locked --test byte_parity` |
| Runs | 1 (07:52:11–13Z) |
| Exit | 0 |
| Output | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| Verdict | **C2-VERDICT=PASS** |

### Criterion 3 — Native Python/Rust byte parity

| Item | Value |
|---|---|
| Command | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` |
| Runs | 1 (07:52:13–14Z) |
| Exit | 0 |
| Output | `11 passed in 1.29s` (plus a non-failing `pytest_asyncio` deprecation warning) |
| Verdict | **C3-VERDICT=PASS** |

No test was skipped in any run.

## 4. Remaining caveats

1. **Content identity, not test outcome.** The evidence headers cite the manifest digest; that ties the runs to the preserved contents but is a cross-reference, not a cryptographic attestation of the runtime environment.
2. **Runs executed in the live worktree**, not from inside the snapshot's `tree/`; the tie is the header-cited manifest digest.
3. **Verifier fail-open:** the in-snapshot `verify_snapshot.py` returns PASS if `manifest.sha256` is absent, and the checksum anchor is inside the trust boundary. For a real gate, compare `b3944c7e…` to an out-of-band trusted copy (the v2 verifier, given that digest, reports PASS with 1542/1542 checked).
4. **Build provenance not reproduced:** the raw maturin log is gitignored and not in the snapshot; only the summary is preserved. The 8 recorded build-input hashes match the snapshot copies and the live pre/post records, but this is bounded evidence, not an independent rebuild.
5. **Local only:** Debian 12 on x86_64; no macOS or CI evidence is included (criterion 2's macOS cell and criterion 13's CI matrix are separate).

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-c2-c3-final-package-s24.md` | This package (new) |
| `phase5-results/c1-goldens-check-final-s24.txt`, `c2-byte-parity-final-s24.txt`, `c3-native-python-byte-parity-final-s24.txt` | Read only |
| `phase5-results/source-snapshot-final-s24/` | Read only |

Read-only package. No cargo/maturin, no source edits, no Git-mutating commands.
