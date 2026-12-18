# P5 C2 EVIDENCE SIZE (s26, read-only)

**Date:** 2026-12-17 (UTC 14:00) · **Branch:** `phase5-parity` @ HEAD `e1b9066`
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** Record size and sha256 of `c2-byte-parity-final-s24.txt`.

---

## 1. Criterion 2

From `plans/phase5-exit-criteria.md` line 6:

> **2. Rust byte parity passes.** Proof: `(cd memdio-rs && cargo test --locked --test byte_parity)` exits 0. **Local-only.**

## 2. Verified facts (2026-12-17, read-only)

| Check | Result |
|---|---|
| File | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size | **7,551 bytes** (`ls -l` shows 7551) |
| Line count | **148 lines** (`wc -l`) |
| sha256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| mtime | 2026-12-17 07:52 |
| git log (last commit) | `dfdef82` (`wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`) |
| git status | clean (tracked, no modifications) |

## 3. Content summary

Header/command (verbatim): `cargo test --locked --test byte_parity` from `/home/node/work/memdio/memdio-rs`, UTC 2026-12-17T07:52:11Z → 07:52:13Z, exit code 0.

- Repo / branch: `/home/node/work/memdio`, `phase5-parity` @ HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) — the s24 record; the live tree is currently `e1b9066`.
- Host: `Linux a7yr9xquq7 7.0.0-38-generic`, Debian 12 (bookworm).
- Snapshot: `phase5-results/source-snapshot-final-s24` (snapshot_id `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha256 `b3944c7e…`, identity_digest `faa149c6…`, 1542 entries, snapshot self-verification PASS).
- Native extension provenance: `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, sha256 `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, 9,188,200 B, mtime 2026-12-17T07:47:33Z.
- Toolchain: maturin 1.16.0, rustc 1.85.0, cargo 1.85.0, pyo3 0.29.3 (pin 1.85.0), rustup overridden by `memdio-rs/rust-toolchain.toml`; pytest 9.2.0.
- Test result (verbatim tail): `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`
- Verification block: `VERIFY SUMMARY: run 1: exit code 0; output_bytes=3010` and `C2-VERDICT=PASS`.

## 4. Bottom line

`phase5-results/c2-byte-parity-final-s24.txt` is **7,551 bytes / 148 lines**, sha256 `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`, tracked and clean at `dfdef82`. Criterion 2 evidence (72 passed, exit 0), captured s24 freeze at HEAD `64fae9b`.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c2-evidence-size-s26.md` (this file).*
