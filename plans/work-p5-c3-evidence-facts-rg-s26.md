# P5 C3 — native-required byte-parity evidence facts (rg, s26)

**Task:** verify live that `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 B /
73 lines with SHA-256 prefix `7dbc44e7`; write `plans/work-p5-c3-evidence-facts-rg-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
pytest command was **not** re-run.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**The record is exactly as stated: 5,516 bytes, 73 lines, SHA-256 `7dbc44e7…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Bytes | **5,516** (`stat -c %s`, `wc -c`, `git cat-file -s` — all agree) |
| Lines | **73** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (prefix `7dbc44e7`) |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 07:52:14 |
| Snapshot copies | none — written one minute after the final capture (07:51:12Z) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 5,516 B | **VERIFIED** | Three independent readings return 5,516 |
| K2 73 lines | **VERIFIED** | `wc -l` 73, `awk END{NR}` 73, `grep -c ""` 73; LF-terminated |
| K3 SHA-256 starts `7dbc44e7` | **VERIFIED** | Full digest `7dbc44e7dc1d…b046ce75` |
| K4 Tracked, committed, clean | **VERIFIED** | Blob `c26f0384…` from `dfdef82`; porcelain empty |
| K5 No snapshot copy | **VERIFIED** | Absent from both `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree`; mtime 07:52:14 is after the 07:51:12Z capture, so this is expected |
| K6 `Commands to run`/`RUN 1` is criterion 3's proof command (`c3 :50–51,:56`) | **VERIFIED** | `plans/phase5-exit-criteria.md:7` requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` to exit 0; the record runs exactly that with `.venv/bin/python -m` and `env_extra: MEMDIO_PARITY_REQUIRE=1` |
| K7 The native-required gate is recorded as a hard-fail condition (`c3 :52,:58`) | **VERIFIED as recorded** | Line 52 reads "native-required gate; missing .so fails hard" and line 58 records `MEMDIO_PARITY_REQUIRE=1` as the only extra environment; the run's exit 0 therefore also proves the extension was importable in that interpreter |
| K8 Frozen-snapshot identity: id `p5-final-s24-20261217T075112Z-faa149c6`, manifest sha256 `b3944c7e…`, `manifest.sha256 matches: True`, `identity_digest faa149c6…`, `entries: 1542 (527 tracked, 1014 untracked, 1 native .so), total_bytes=30602759`, self-verification PASS (`c3 :8–14`) | **VERIFIED** | `sha256sum manifest.json` → `b3944c7e104e…dc435808`; `manifest.sha256` holds the same; the manifest has 1,542 entries totalling 30,602,759 B with 527 tracked and 1,014 untracked and exactly one `.so`; this session's read-only `verify_snapshot.py` run printed `RESULT: PASS` |
| K9 Native extension path / sha256 `d70bd1e9…` / size 9,188,200 (`c3 :16–19`) | **VERIFIED** | The named `.so` exists at 9,188,200 B with sha256 `d70bd1e9227e…8bfd6a5`, matching the snapshot's `native/` copy |
| K10 Eight `build_inputs_sha256` entries (`c3 :33–41`) | **VERIFIED** | All eight live hashes recomputed: **8/8 identical** |
| K11 Versions block: Python 3.11.2, rustc/cargo 1.85.0, rustup active 1.85.0, maturin 1.16.0, pytest 9.2.0 (`c3 :42–49`) | **VERIFIED with one nuance** | `.venv/bin/python --version` → 3.11.2; `rustc --version` → 1.85.0; `cargo --version` → 1.85.0; `maturin --version` → 1.16.0; pytest 9.2.0. The nuance is D1 |
| K12 `11 passed in 1.29s`, 11 dots, `exit code: 0` (`c3 :67–68,:61`) | **VERIFIED arithmetically** | `tests/test_native_python_byte_parity.py` defines exactly **11** `def test_*` functions and uses no `parametrize`, so 11 collected tests is the only possible count; the output block shows exactly 11 dots, `11 passed`, and `grep -ci skipped` → 0 |
| K13 `output_bytes=793` (`c3 :72`) | **VERIFIED arithmetically** | The verbatim output block (lines 63–68, warning through `11 passed in 1.29s`) is exactly **793 bytes** under LF counting |
| K14 HEAD `64fae9be3e4e…` (`c3 :4`) | **VERIFIED as capture baseline** | `64fae9b` is the snapshot manifest's `base_commit_HEAD`; current HEAD `e1b9066` is post-capture drift |

**Count:** 14 of 14 claims verified (K7 as recorded, K11 with a documented nuance, K12/K13
arithmetically), 0 partial, 0 wrong. Two minor notes (D1–D2).

## 1. Structure of the record (73 lines)

| Lines | Content |
|---|---|
| 1–7 | Title, repo, branch, HEAD, host, OS, `UTC evidence header captured: 2026-12-17T07:52:14Z` |
| 8–41 | Frozen-snapshot identity and native build provenance (path, sha, size, ELF/ABI, build command, toolchain, eight build-input hashes) |
| 42–49 | Versions (Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0) |
| 50–53 | Commands to run and the `MEMDIO_PARITY_REQUIRE=1` gate note |
| 54–69 | `RUN 1`: command, cwd, env, window 07:52:13Z–07:52:14Z, exit 0, verbatim output (asyncio warning + 11 dots + `11 passed in 1.29s`) |
| 70–73 | `VERIFY SUMMARY`: `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The header pairs `HEAD: 64fae9be…` with `pin=1.85.0` / `rustup_active_toolchain: 1.85.0`. At `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0**; the 1.85.0 pin was an uncommitted worktree change at capture and entered Git only in `dfdef82` (`git log -S'1.85.0'`). The record is accurate about the worktree it describes but does not say the pin was uncommitted at that HEAD |
| D2 | Minor | `phase5-results/INDEX.md:13` names only the older `c3-native-python-byte-parity.txt` (and requires a paired `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log`), so the s24 final-freeze record checked here is not indexed and the required CI pairing is still outstanding. The two earlier c3 files (`…-s24.txt` 2,919 B / 30 lines, `…parity.txt` 4,562 B / 71 lines) remain in the tree without a pointer saying which is current |

Nothing in the identity set depends on a snapshot copy or on the index: the file is tracked and clean,
so size, line count, digest and blob resolve directly in the live worktree, and the run block's own
arithmetic (`11` tests, `11` dots, `793` output bytes, exit 0) is self-consistent.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was not re-executed. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git log`, `git status`, `ls`, `find`, `grep`, `awk`, `od`,
`python3` (manifest parsing and byte arithmetic only), `rustc --version`, `cargo --version`,
`.venv/bin/maturin --version`, `.venv/bin/python --version` and a read-only `import pytest` version
print. Caveats: (a) the worktree is shared and volatile, so HEAD and index states are point-in-time;
(b) the file is tracked and clean, so any later change would appear in `git status`; (c) `11 passed`
is checked against the test functions and parametrisation in the named file, not by executing it.
