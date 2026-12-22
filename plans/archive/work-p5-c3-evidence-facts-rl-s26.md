# P5 C3 — native-required byte-parity evidence facts, second dedicated pass (rl, s26)

**Task:** verify live that `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 B / 73
lines with SHA-256 prefix `7dbc44e7`; write `plans/work-p5-c3-evidence-facts-rl-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
pytest command was **not** re-run.
**Capture:** 2026-12-18T04:06–04:09Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c3 :N` = `phase5-results/c3-native-python-byte-parity-final-s24.txt`.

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
| Snapshot copies | none — written 62 s after the final-snapshot capture (07:51:12Z) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 5,516 B | **VERIFIED** | Three independent readings return 5,516 |
| K2 73 lines | **VERIFIED** | `wc -l` 73, `awk END{NR}` 73, `grep -c ""` 73; LF-terminated |
| K3 SHA-256 starts `7dbc44e7` | **VERIFIED** | Full digest `7dbc44e7dc1d…b046ce75` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `c26f0384…` from `dfdef82`; porcelain empty; mtime 07:52:14Z |
| K5 No snapshot copy | **VERIFIED** | Absent from `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree`; the final tree's c3 entries are only the earlier 4,562 B and 2,919 B records |
| K6 The command is criterion 3's proof command (`c3 :50–52,:56`) | **VERIFIED** | `plans/phase5-exit-criteria.md:7` requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` to exit 0; `c3 :51` and `:56` run exactly that with `.venv/bin/python -m`, and `:58` records `env_extra: MEMDIO_PARITY_REQUIRE=1` |
| K7 Run block: cwd, UTC window, exit code (`c3 :57–61`) | **VERIFIED** | `cwd: /home/node/work/memdio` is the repo root; window `07:52:13Z`–`07:52:14Z` ends 0 s before the file mtime; `exit code: 0` is criterion 3's pass condition |
| K8 `11 passed in 1.29s`, 11 dots, 0 skips (`c3 :67–68`) | **VERIFIED arithmetically** | `tests/test_native_python_byte_parity.py` defines exactly **11** `def test_*` with no `parametrize` at `64fae9b`, at HEAD and in the worktree, so 11 collected tests is the only possible count; line 67 contains exactly 11 dots; `grep -ci skipped` over the record returns only the `0 skipped` self-check |
| K9 `output_bytes=793` (`c3 :72`) | **VERIFIED exactly** | The verbatim output block (lines 63–68: warning through `11 passed in 1.29s`) totals **793 bytes** under LF counting, recomputed byte for byte |
| K10 Snapshot identity block (`c3 :8–14`) | **VERIFIED** | `sha256sum manifest.json` → `b3944c7e…dc435808`; `contents.entry_count=1542`, `tracked_count=527`, `untracked_count=1014`, `venv_binary_count=1`, `total_bytes=30602759`; `snapshot_id=p5-final-s24-20261217T075112Z-faa149c6`, `identity_digest=faa149c6…` |
| K11 The snapshot's own native copy matches the recorded `.so` | **VERIFIED** | `source-snapshot-final-s24/native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` hashes to `d70bd1e9…bfd6a5`, identical to the live installed `.so` named at `c3 :16–17` and to the recorded sha |
| K12 Native build provenance (`c3 :16–19`) | **VERIFIED** | Live `.so` is 9,188,200 B, sha256 `d70bd1e9…bfd6a5`, mtime 2026-12-17 07:47:33Z at the recorded path |
| K13 Eight `build_inputs_sha256` entries (`c3 :33–41`) | **VERIFIED** | Recomputed all eight: **8/8 identical** |
| K14 Versions block (`c3 :42–49`) | **VERIFIED with a wording nuance (D1)** | Python 3.11.2, maturin 1.16.0, pytest 9.2.0 as recorded; rustc/cargo 1.85.0 as recorded **from `memdio-rs/`**, where the toolchain file overrides the default |
| K15 HEAD `64fae9b` is the capture baseline (`c3 :4`) | **VERIFIED against the cited snapshot** | The frozen snapshot's manifest carries `repo.base_commit_HEAD = 64fae9be3e4e729893fcbe87dc66d3e42e71062e`; current HEAD `e1b9066` is post-capture drift |
| K16 The record is self-consistent about its own absence from the snapshot | **VERIFIED** | It names `source-snapshot-final-s24` as the frozen base (`c3 :8`) and was written at 07:52:14Z, 62 s after that snapshot's 07:51:12Z capture, which is exactly why it appears in neither tree (K5). Nothing in the file claims to be inside it |

**Count:** 16 of 16 claims verified (K8/K9 arithmetically, K14 with a documented nuance), 0 partial,
0 wrong. Three notes (D1–D3).

## 1. Shape of the record (73 lines)

| Lines | Content |
|---|---|
| 1–7 | Title (FINAL FREEZE s24), repo, branch, HEAD, host, OS, UTC header capture |
| 8–41 | Frozen-snapshot identity (id, manifest sha, identity digest, 1542 entries, PASS) and native build provenance (path, sha, size, ELF/ABI, build command, toolchain, 8 input hashes) |
| 42–49 | Versions (Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0) |
| 50–53 | Commands to run and the `MEMDIO_PARITY_REQUIRE=1` hard-fail note |
| 54–69 | `RUN 1`: command, cwd, env, window 07:52:13Z–07:52:14Z, exit 0, verbatim output (asyncio warning + 11 dots + `11 passed in 1.29s`) |
| 70–73 | `VERIFY SUMMARY`: `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Toolchain wording. The header pairs `HEAD: 64fae9be…` with `pin=1.85.0` / `rustup_active_toolchain: 1.85.0…` (`c3 :30–31,:46–47`). At `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0**; the 1.85.0 pin was an uncommitted worktree change at capture and entered Git only in `dfdef82`. The record is accurate about the worktree it describes but does not say the pin was uncommitted. Related: from the repo root `rustc --version` now reports the default `stable` 1.100.1; the recorded 1.85.0 is the `memdio-rs/` override |
| D2 | Minor | Three C3 records coexist and `phase5-results/INDEX.md:13` names only the oldest (`c3-native-python-byte-parity.txt`, 4,562 B) while also requiring a paired `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log`. The 2,919 B `…-s24.txt` and this 5,516 B final record are unindexed, so the index gives no pointer to the current one and the CI pairing is still outstanding |
| D3 | Minor | "Final freeze" evidence that is not itself frozen: the record was written after the snapshot it cites and exists in neither tree (K5/K16). It is preserved in Git (`dfdef82`), so nothing is lost, but a reader who only has the snapshot trees will not see the final C3 proof |

Nothing in the identity set depends on a snapshot copy or on the index: the file is tracked and clean,
so size, line count, digest and blob resolve live, and the run block's own arithmetic (11 tests, 11
dots, 793 output bytes, exit 0) reproduces exactly.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was not re-executed. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git log`, `git status`, `ls`,
`find`, `grep`, `awk`, `od`, `python3` (manifest parsing and byte arithmetic only),
`.venv/bin/python --version`, `rustc --version` and `cargo --version` (both from `memdio-rs/`),
`.venv/bin/maturin --version` and a read-only `import pytest` version print. Caveats: (a) the worktree
is shared and volatile — a third tracked modification (`decisions.md`) exists from another agent, so
every count is capture-time; (b) the record is tracked and clean, so any later edit would appear in
`git status`; (c) `11 passed` is checked against the test functions and parametrisation in the file at
`64fae9b`, HEAD and in the worktree — not by executing it.
