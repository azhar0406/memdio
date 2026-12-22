# WORK — Phase 5 final freeze report (session 24)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY documentation
**Inputs:** `plans/work-p5-final-freeze-audit-s24.md`, `phase5-results/source-snapshot-final-s24/` (`manifest.sha256`, `git-info.txt`, `native/`), `phase5-results/c1-goldens-check-final-s24.txt`, `phase5-results/c2-byte-parity-final-s24.txt`, `phase5-results/c3-native-python-byte-parity-final-s24.txt`. No cargo/maturin, no source edits, no Git mutations.

## 1. Snapshot identity

| Field | Value |
|---|---|
| Snapshot ID | `p5-final-s24-20261217T075112Z-faa149c6` |
| Captured (UTC) | 2026-12-17T07:51:12Z |
| Branch / HEAD | `phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`) |
| Identity digest | `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |
| `manifest.json` sha256 | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| `manifest.sha256` content | `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808  manifest.json` (matches an independent `sha256sum`) |
| Entries | **1542** = 527 tracked (24 modified from HEAD) + 1014 untracked + 1 venv-binary |
| Total content bytes | 30,602,759 |
| `verify_snapshot.py` (default) | **RESULT: PASS, exit 0** — 1542/1542 files, 30,602,759 bytes |

All three final C-evidence files cite manifest sha256 `b3944c7e…` in their headers, tying them to this snapshot. As the snapshot README notes, that proves content identity, not test outcome.

## 2. `verify_snapshot.py` fail-closed caveat

The in-snapshot verifier passes in default mode and fails closed on content corruption (missing, extra, or tampered files; size or sha256 mismatch; identity-digest mismatch; a present-but-wrong `manifest.sha256`). **It is not tamper-proof:**

- **F1 (primary):** if `manifest.sha256` is **absent**, the script prints a warning and returns **PASS / exit 0**. The manifest checksum is optional, not a gate (demonstrated on a temp copy in the audit).
- **F2:** the checksum anchor lives inside the same directory it checks, so an adversary with write access could edit `manifest.json`, recompute the checksum and identity digest, and still PASS. Integrity is against accidental corruption, not adversarial tampering.
- **F3:** top-level support files (`README.md`, `git-info.txt`, `git-status-porcelain.txt`, `verify_snapshot.py`, `manifest.sha256`) are not hashed and are invisible to the verifier.
- **F4–F5:** the verifier does not assert the manifest's `contents` counters nor cross-check `native.sha256` against the `files[]` venv-binary entry (they were verified independently and match).
- **F6:** malformed `manifest.json` crashes with a traceback (nonzero exit, but no clean FAIL message).
- **F7:** `--repo` drift is advisory `WARN` only; a `--repo` PASS must not be read as "the live tree still matches".
- **F8:** the hardened companion verifier `phase5-results/source-snapshot-s24-verify-v2.py` targets the **earlier** snapshot, not this final one; no v2-style verifier with an external trusted digest of `b3944c7e…` exists for the final snapshot.

**Caveat in one line:** 1542/1542 PASS means the preserved bytes are internally consistent with the preserved manifest; it does not prove the manifest itself is authentic.

## 3. Native `.so` identity and build provenance

| Field | Value |
|---|---|
| Snapshot copy | `phase5-results/source-snapshot-final-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` |
| sha256 | `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` |
| Size | 9,188,200 B · mtime 2026-12-17T07:47:33Z |
| Live `.venv` copy sha256 | `d70bd1e9…` — **identical to the snapshot copy** (verified with `sha256sum`) |
| ELF BuildID | `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| ABI | `cpython-311-x86_64-linux-gnu` (CPython 3.11.2) |
| Exact build command | `cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |
| Build window | 2026-12-17T07:47:29Z .. 07:47:33Z |
| Build task | `P5-C12-TOOLCHAIN-FIX` (s24) |
| Toolchain | maturin 1.16.0; rustc 1.85.0; cargo 1.85.0; pyo3 0.29.3; pin 1.85.0 |

Per the audit, the 8 recorded build-input hashes match both the snapshot's `tree/` copies and the live C12 `input-hashes-pre.txt`, and pre/post input hashes are identical (no drift during the build). Caveats: the cited raw build log (`phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log`) is gitignored (`*.log`) and **not preserved in the snapshot**; only the self-reported `native-provenance.txt` summary is. The provenance is a contemporaneous record, not an independently reproduced build (no rebuild was performed in this task).

## 4. Final C-evidence: exact commands and results

All three files carry the same header facts: HEAD `64fae9b`, host Debian 12 on Linux `a7yr9xquq7` x86_64, snapshot `p5-final-s24-…faa149c6` with manifest `b3944c7e…` and self-verification PASS, native `.so` `d70bd1e9…`.

| Criterion | Exact command | Run(s) | Result |
|---|---|---|---|
| C1 | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` | 2 runs, each exit 0, 21 output bytes | each prints `--check OK: no drift` → **C1-VERDICT=PASS** |
| C2 | `cd memdio-rs && cargo test --locked --test byte_parity` | 1 run, exit 0, 3010 output bytes | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out` → **C2-VERDICT=PASS** |
| C3 | `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` | 1 run, exit 0, 793 output bytes | `11 passed in 1.29s` → **C3-VERDICT=PASS** |

C3's only other output is a `pytest_asyncio` deprecation warning (unset `asyncio_default_fixture_loop_scope`); it is not a failure. No test was skipped in any of the three runs.

## 5. Caveats

1. **Content identity, not test outcome.** The three evidence files prove they ran against the preserved contents; they do not independently prove the manifest is authentic (§2).
2. **Verifier is fail-open without `manifest.sha256`.** For a real integrity gate, check `b3944c7e…` against an out-of-band trusted copy and hash the top-level support files.
3. **Build provenance is contemporaneous, not reproduced.** The raw maturin log is not in the snapshot; the `.so` was not rebuilt in this task (no cargo/maturin run).
4. **Counts drift.** The snapshot is a census at 07:51:12Z; other agents continue writing to the shared worktree (the live tree already differs from it in a small set of paths).
5. **All three C runs executed in the live worktree** (the evidence headers record `Repo: /home/node/work/memdio`), not inside the preserved `tree/`; they are tied to the snapshot by the cited manifest digest in the header, not by executing from the snapshot copy.
6. **Environment.** Debian 12 userland on an x86_64 host; no macOS or CI evidence is included here.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-final-freeze-s24.md` | This report (new) |
| `plans/work-p5-final-freeze-audit-s24.md` | Read only |
| `phase5-results/source-snapshot-final-s24/` | Read only (default verify run) |
| `phase5-results/c1-goldens-check-final-s24.txt`, `c2-byte-parity-final-s24.txt`, `c3-native-python-byte-parity-final-s24.txt` | Read only |

Read-only documentation. No cargo/maturin, no source edits, no Git-mutating commands.
