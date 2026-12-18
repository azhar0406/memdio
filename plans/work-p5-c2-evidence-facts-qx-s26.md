# P5 C2 — byte-parity final evidence facts (qx, s26)

**Task:** verify live that the C2 tail record `phase5-results/c2-byte-parity-final-s24.txt` is 148 lines,
7,551 B, SHA-256 prefix `b3edf050`; write `plans/work-p5-c2-evidence-facts-qx-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
`cargo test` was **not** re-run.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**All three requested facts hold exactly, and the record is internally consistent.**

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Bytes | **7,551** (`stat -c %s`, `wc -c`, `git cat-file -s`, snapshot-independent re-read — all agree) |
| Lines | **148** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`, no CR) |
| SHA-256 | **`b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757`** (prefix `b3edf050`) |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 07:52:13 |
| Snapshot copies | none — the file postdates both snapshot captures (04:34Z and 07:51:12Z) by construction |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 7,551 B | **VERIFIED** | `stat -c %s` 7,551; `wc -c` 7,551; `git cat-file -s` of the blob 7,551 |
| K2 148 lines | **VERIFIED** | `wc -l` 148, `awk END{NR}` 148, `grep -c ""` 148; fully LF-terminated |
| K3 SHA-256 starts `b3edf050` | **VERIFIED** | Full digest `b3edf050087cb…2a47d757`; first eight hex digits are `b3edf050` |
| K4 Tracked, committed, clean | **VERIFIED** | Blob `bf78e7d4…` at `dfdef82`; porcelain empty for the path |
| K5 It is the C2 "final freeze" record, not the earlier s24/ubuntu captures (`c2f :1`) | **VERIFIED** | Three c2 files exist: `c2-byte-parity-final-s24.txt` 7,551 B / 148 L (this one), `c2-byte-parity-s24.txt` 4,249 B / 102 L, `c2-byte_parity-ubuntu.txt` 4,538 B / 92 L |
| K6 Header provenance block: snapshot `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha256 `b3944c7e…`, `manifest.sha256 matches: True`, `identity_digest faa149c6…`, `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, self-verification PASS (`c2f :8–14`) | **VERIFIED** | `sha256sum manifest.json` → `b3944c7e104e…dc435808`; `manifest.sha256` carries the same; `manifest.json` `files` = 1,542 entries, 30,602,759 B, `tracked_count` 527, `untracked_in_snapshot` 1,014, one `.so`; this session's read-only `verify_snapshot.py` run printed `RESULT: PASS` |
| K7 Native extension: path, sha256 `d70bd1e9…`, size 9,188,200, mtime 07:47:33Z (`c2f :15–19`) | **VERIFIED** | The named `.so` exists, 9,188,200 B, sha256 `d70bd1e9227e…8bfd6a5` (identical to the snapshot's `native/` copy) |
| K8 Eight `build_inputs_sha256` entries (`c2f :33–41`) | **VERIFIED** | Recomputed all eight live hashes — 8 of 8 identical |
| K9 Toolchain block: pin 1.85.0, rustc 1.85.0, cargo 1.85.0, maturin 1.16.0, pyo3 0.29.3, pytest 9.2.0 (`c2f :30,:42–49`) | **VERIFIED with one nuance** | `rustc --version` → `1.85.0 (4d91de4e4 2025-02-17)`; `cargo --version` → `1.85.0 (d73d2caf9 2024-12-31)`; `rustup show active-toolchain` → `1.85.0-x86_64-unknown-linux-gnu (overridden by …/memdio-rs/rust-toolchain.toml)`; maturin 1.16.0; `Cargo.lock` `pyo3` 0.29.3; pytest 9.2.0. Nuance in D1 |
| K10 The run is criterion 2's proof command in the right cwd (`c2f :51,:55–56`) | **VERIFIED** | `plans/phase5-exit-criteria.md:6` requires `(cd memdio-rs && cargo test --locked --test byte_parity)`; the record runs `cargo test --locked --test byte_parity` with `cwd: /home/node/work/memdio/memdio-rs` and empty `env_extra` |
| K11 Run 1 exit 0, 72 tests, all ok (`c2f :58–60,:68,:142`) | **VERIFIED as recorded** | The output block lists 72 distinct `test … ok` lines and `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`; the tests come from the `s1_tests!` / `s8_tests!` macros over the golden vector tables, so 72 expanded tests is the expected shape |
| K12 `output_bytes=3010` and `C2-VERDICT=PASS` (`c2f :146–148`) | **VERIFIED arithmetically** | The verbatim output block (lines 62–143, `Compiling …` through the `test result:` line plus its trailing blank line) is exactly **3,010 bytes** under LF counting, matching the recorded figure |
| K13 HEAD `64fae9be…` (`c2f :4`) | **VERIFIED as capture baseline** | `64fae9b` is the s24 base commit in the snapshot manifest; HEAD is now `e1b9066` (post-capture drift, not an error) |

**Count:** 13 of 13 claims verified (K9 with a documented nuance, K11/K12 as recorded and re-derived
arithmetic), 0 partial, 0 wrong. Two minor notes (D1–D2).

## 1. Structure of the record (148 lines)

| Lines | Content |
|---|---|
| 1–7 | Title, repo, branch, HEAD, host, OS, `UTC evidence header captured: 2026-12-17T07:52:13Z` |
| 8–41 | Frozen-snapshot identity (id, manifest sha256, identity_digest, 1,542 entries / 30,602,759 B, self-verification PASS) and native build provenance (path, sha, size, ELF/ABI, build command, toolchain, eight build-input hashes) |
| 42–49 | Versions (Python 3.11.2, rustc/cargo 1.85.0, rustup active 1.85.0, maturin 1.16.0, pytest 9.2.0) |
| 50–52 | Commands to run: `cd memdio-rs && cargo test --locked --test byte_parity` |
| 53–143 | `RUN 1` block: command, cwd `memdio-rs`, `env_extra: <none>`, run window 07:52:11Z–07:52:13Z, exit 0, verbatim output (3 compile lines, 72 `test … ok` lines, `test result: ok. 72 passed …`) |
| 145–148 | `VERIFY SUMMARY`: `run 1: exit code 0; output_bytes=3010`, `C2-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The header pairs `HEAD: 64fae9be…` with `pin=1.85.0` / `rustup_active_toolchain: 1.85.0`. At `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0**; the 1.85.0 pin was an uncommitted worktree change at capture and entered Git only in `dfdef82` (`git log -S'1.85.0' -- memdio-rs/rust-toolchain.toml`). The record is accurate about the worktree it describes but does not say the pin was uncommitted at that HEAD |
| D2 | Minor | Neither snapshot contains the file (written 07:52:13Z, one minute after the final capture), and `phase5-results/INDEX.md:12` still describes C2 as the older `c2-byte_parity-{ubuntu,macos}.txt` pair with macOS **PENDING**; the final-freeze single-cell record is not indexed, so the index understates C2's current evidence |

Nothing in the record depends on the index or on a snapshot copy: the size, line count, hash, blob and
commit all resolve in the live tree, and the run block's own arithmetic (`72` test lines, `3,010` output
bytes, exit 0) is self-consistent.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and no `cargo test` re-run. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`,
`git ls-files -s`, `git log`, `git status`, `git show`, `ls`, `grep`, `awk`, `od`, `python3` (manifest
parsing and byte arithmetic only), `rustc --version`, `cargo --version`, `rustup show active-toolchain`,
`.venv/bin/maturin --version`, `.venv/bin/python --version` and a read-only `import pytest` version
print. Caveats: (a) the worktree is shared and volatile, so HEAD and index state are point-in-time;
(b) the file is tracked and clean, so any later change would appear in `git status`; (c) `72 passed`
is checked against the record's own output block and the macro-generated test structure, not by
re-executing the suite.
