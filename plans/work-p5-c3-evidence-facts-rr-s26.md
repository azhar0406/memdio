# P5 C3 — native-required byte-parity evidence facts, third dedicated pass (rr, s26)

**Task:** verify live that `phase5-results/c3-native-python-byte-parity-final-s24.txt` is 5,516 B / 73
lines with SHA-256 prefix `7dbc44e7`; write `plans/work-p5-c3-evidence-facts-rr-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded pytest
command was **not** re-run.
**Capture:** 2026-12-18T04:24–04:31Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c3 :N` = `phase5-results/c3-native-python-byte-parity-final-s24.txt`;
`c12/` = `phase5-results/c12-raw-final-s24-toolchain-fix/`.

---

## 0. Verdict

**The record is exactly as stated: 5,516 bytes, 73 lines, SHA-256 `7dbc44e7…`.** Every block it carries
— snapshot identity, native provenance, eight build-input hashes, versions, run block and the
`output_bytes=793` arithmetic — reproduces against live data and against the archived build artefacts.

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Bytes | **5,516** (`stat -c %s`, `wc -c`, `git cat-file -s` — all agree) |
| Lines | **73** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** (prefix `7dbc44e7`) |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 07:52:14 |
| Snapshot copies | **none** — written 62 s after the final-snapshot capture (07:51:12Z) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 5,516 B | **VERIFIED** | Three independent readings return 5,516 |
| K2 73 lines | **VERIFIED** | `wc -l` 73, `awk END{NR}` 73, `grep -c ""` 73; LF-terminated |
| K3 SHA-256 starts `7dbc44e7` | **VERIFIED** | Full digest `7dbc44e7dc1d…b046ce75` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `c26f0384…` from `dfdef82`; porcelain empty; mtime 2026-12-17 07:52:14.896Z |
| K5 No snapshot copy | **VERIFIED** | Absent from `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree`; the final tree's c3 entries are only the 4,562 B and 2,919 B predecessors |
| K6 Command and environment are criterion 3's proof (`c3 :51–52,:56,:58`) | **VERIFIED** | `plans/phase5-exit-criteria.md:7` requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` to exit 0; `c3 :56` is that command under `.venv/bin/python -m`, and `:58` records `env_extra: MEMDIO_PARITY_REQUIRE=1` |
| K7 `HEAD 64fae9b` (`c3 :4`) is doubly pinned (new check) | **VERIFIED** | The cited snapshot's manifest records `repo.base_commit_HEAD = 64fae9be…`, **and** `git rev-parse dfdef82^1` → `64fae9be…`, so no other commit could have been HEAD when the record was written. Current HEAD `e1b9066` is post-capture drift |
| K8 Snapshot identity block (`c3 :8–14`) | **VERIFIED, verifier included** | `manifest.json` sha256 `b3944c7e104e…dc435808` and `manifest.sha256` agrees; `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest faa149c6…`; entries `1542` (`527` tracked, `1014` untracked, `1` native `.so`); `total_bytes 30602759`. Read-only `verify_snapshot.py` → `RESULT: PASS`, `1542/1542 files` — exactly `c3 :14` |
| K9 Native provenance block (`c3 :15–32`) | **VERIFIED** | `.so` **9,188,200 B**, sha256 **`d70bd1e9…bfd6a5`**, mtime **07:47:33Z**; ELF 64-bit LSB shared object x86-64; Build ID **`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`**; **81** undefined CPython symbols; NEEDED = `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`; build window files read `07:47:29Z` / `07:47:33Z`; maturin 1.16.0, rustc/cargo 1.85.0, pyo3 **0.29.3**, pin 1.85.0 — and `c12/native-provenance.txt` records the same sha/size/mtime/ELF line |
| K10 Eight `build_inputs_sha256` (`c3 :33–41`) (new cross-check) | **VERIFIED** | Recomputed: **8/8 identical**. All eight also appear, with the same digests, in `c12/input-hashes-post.txt`, whose 14 entries are byte-identical to `input-hashes-pre.txt` — the crate inputs did not change across the build |
| K11 Versions block (`c3 :42–49`) | **VERIFIED** | `.venv/bin/python -VV` → `Python 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` (the same string `c3 :43` carries), `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0 (d73d2caf9 2024-12-31)`, `maturin 1.16.0`, `pytest 9.2.0` — and `c12/versions.txt` agrees |
| K12 Run block (`c3 :55–68`) | **VERIFIED** | `cwd` is the repo root; window 07:52:13Z→07:52:14Z ends 0.9 s before the file's 07:52:14.896 mtime; `exit code: 0` is criterion 3's pass condition; output is the pytest-asyncio warning plus 11 dots and `11 passed in 1.29s` |
| K13 `11 passed`, 11 dots, no skips (`c3 :67–68`) | **VERIFIED arithmetically** | `tests/test_native_python_byte_parity.py` defines exactly **11** test functions at `64fae9b`, at HEAD and in the worktree (no `parametrize`), so 11 collected is the only possible count; line 67 has exactly 11 dots; the module contains **no** `pytest.skip` and gates on `require_native()` (`:48`, `:130–131`), which raises rather than skips under `MEMDIO_PARITY_REQUIRE` |
| K14 `output_bytes=793` (`c3 :72`) | **VERIFIED exactly** | The verbatim output block (lines 63–68: warning header, blank, warning line, dots line, summary) totals **793 bytes** under LF counting, recomputed byte for byte |
| K15 The 793-byte figure is corroborated by the archived sibling log (`c12/pytest_native.log`) | **VERIFIED with a timing caveat (D2)** | That log is also **793 bytes** with the same six-line shape, but it is a **different run**: it ends `11 passed in 1.32s` and `c12/results.tsv` dates it 07:47:46–48Z, whereas the record's run is 07:52:13–14Z and 1.29 s. Same suite, same byte count, different execution |
| K16 `C3-VERDICT=PASS` follows (`c3 :73`) | **VERIFIED** | Criterion 3 requires exit 0 under `MEMDIO_PARITY_REQUIRE=1`; the recorded run exits 0 with 11 passed and no skips |

**Count:** 16 of 16 claims verified (K10/K14/K15 by hash and byte recomputation, K8 by running the
snapshot verifier), 0 partial, 0 wrong. Four notes (D1–D4).

## 1. Shape of the record (73 lines)

| Lines | Content |
|---|---|
| 1–7 | Title (FINAL FREEZE s24), repo, branch, HEAD, host, OS, UTC header capture |
| 8–14 | Frozen-snapshot identity: id, manifest sha, `manifest.sha256` match, identity digest, entry counts, self-verification PASS |
| 15–32 | Native provenance: path, sha, size, mtime, ABI, ELF line, Build ID, `dt_needed`, 81 undefined CPython symbols, exact build command, build window, build task, raw log path, toolchain, and `source_matches_build_inputs: True` |
| 33–41 | Eight `build_inputs_sha256` entries |
| 42–49 | Versions: Python (full string), executable, rustc, cargo, rustup toolchain, maturin, pytest |
| 50–52 | Commands to run and the `MEMDIO_PARITY_REQUIRE=1` hard-fail note |
| 54–68 | `RUN 1`: command, cwd, env, window 07:52:13Z–07:52:14Z, exit 0, verbatim output |
| 70–73 | `VERIFY SUMMARY`: `run 1: exit code 0; output_bytes=793`, `C3-VERDICT=PASS` |

Three C3 generations coexist under `phase5-results/`: `c3-native-python-byte-parity.txt` (4,562 B / 71
lines, sha `e4b223e6…`), `c3-native-python-byte-parity-s24.txt` (2,919 B / 30 lines, sha `30b24587…`)
and this 5,516 B / 73-line final record.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Toolchain wording. The header pairs `HEAD: 64fae9be…` with `pin=1.85.0` / `rustup_active_toolchain: 1.85.0…` (`c3 :30–31,:46–47`). At `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0** (sha `ef01535a…`); the 1.85.0 pin was an uncommitted worktree edit at capture (the archived `input-hashes-post.txt` records it as `c5d4a3a3…`, i.e. already the 1.85.0 file at build time) and entered Git only in `dfdef82`. The record is accurate about the tree it describes but does not say the pin was uncommitted. From the repo root `rustc --version` now reports the default `stable` 1.100.1; the recorded 1.85.0 is the `memdio-rs/` override |
| D2 | Informational | The record's 793-byte output block is **not** `c12/pytest_native.log`, although both are exactly 793 bytes with the same six-line shape. The archived log says `11 passed in 1.32s` and `results.tsv` dates that run 07:47:46–48Z; the record's run is 07:52:13–14Z and says `1.29s`. The recorded block therefore exists only inline in this file — nothing is lost, but a checker who equates the two would mis-date the evidence |
| D3 | Minor | `phase5-results/INDEX.md:13` names only the oldest artefact (`c3-native-python-byte-parity.txt`, 4,562 B) and still requires a paired `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log`, which is CI-only and absent; the 2,919 B middle record and this 5,516 B final record are unindexed, so the index points at superseded evidence |
| D4 | Minor | "Final freeze" evidence that is not itself frozen: the record was written 62 s after the snapshot it cites and exists in neither tree (K5). It is preserved in Git (`dfdef82`), so nothing is lost, but a reader who only has the snapshot trees will not see the final C3 proof |

None of the notes changes the fact set: size, line count and hash are exact, the snapshot and native
blocks verify against live data and against the archived build artefacts, the eight input hashes match
both today's files and the build-time `input-hashes-post.txt`, and the run block's arithmetic (11 tests,
11 dots, 793 output bytes, exit 0) reproduces exactly.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was not re-executed. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git diff`, `git log`,
`git status`, `ls`, `grep`, `awk`, `od`, `sed`, `file`, `readelf`, `nm`, `uname`, `python3` (byte and
hash arithmetic, `difflib` on the output block), `.venv/bin/python -VV`, `.venv/bin/maturin --version`,
`rustc --version`, `cargo --version`, a read-only `import pytest` version print, and one read-only run
of `source-snapshot-final-s24/verify_snapshot.py` (output in `/tmp/opencode/rr3_snap.out`, outside the
repository). Caveats: (a) the worktree is shared and volatile, so HEAD and status are point-in-time;
(b) the record is tracked and clean, so any later edit would appear in `git status`; (c) `11 passed` is
checked against the test functions, the absence of parametrisation and the absence of a skip path —
not by executing the suite.
