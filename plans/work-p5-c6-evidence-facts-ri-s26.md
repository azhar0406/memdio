# P5 C6 — loader pipeline parity evidence facts (ri, s26)

**Task:** verify live that `phase5-results/c6-loader-pipeline-parity-s24.txt` is 1,895 B / 24 lines
with SHA-256 prefix `f157e654`; write `plans/work-p5-c6-evidence-facts-ri-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
pytest command was **not** re-run.
**Capture:** 2026-12-18T03:56–03:59Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

**Citation.** `c6 :N` = `phase5-results/c6-loader-pipeline-parity-s24.txt`.

---

## 0. Verdict

**The record is exactly as stated: 1,895 bytes, 24 lines, SHA-256 `f157e654…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Bytes | **1,895** (`stat -c %s`, `wc -c`, `git cat-file -s`, snapshot copy — all agree) |
| Lines | **24** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** (prefix `f157e654`) |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 07:15:00 |
| Final-snapshot copy | present, 1,895 B, identical SHA-256 |
| Earlier s24 snapshot | absent (captured 04:34Z, before this 07:15Z file) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,895 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s` and the snapshot copy all return 1,895 |
| K2 24 lines | **VERIFIED** | `wc -l` 24, `awk END{NR}` 24, `grep -c ""` 24; LF-terminated |
| K3 SHA-256 starts `f157e654` | **VERIFIED** | Full digest `f157e6541ede…800c08c0`; the final-snapshot copy carries the same digest |
| K4 Tracked, committed, clean | **VERIFIED** | Blob `cbcc1814…` from `dfdef82`; porcelain empty |
| K5 Command is criterion 6's proof command (`c6 :4`) | **VERIFIED** | `plans/phase5-exit-criteria.md:10` requires `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` to exit 0; `c6 :4` is that command with `.venv/bin/python -m` in front |
| K6 `cwd=/home/node/work/memdio` (`c6 :5`) | **VERIFIED** | Repository root; the warning path in the output block is the repo `.venv` |
| K7 Run window `07:14:38Z`–`07:14:50Z` vs mtime `07:15:00Z` (`c6 :6–7`) | **VERIFIED** | 10 s between the recorded end and the file write |
| K8 `HEAD 64fae9be…` (`c6 :8`) | **VERIFIED as capture baseline** | `64fae9b` is the s24 snapshot base commit; current HEAD is `e1b9066` (post-capture drift) |
| K9 `Snapshot manifest sha256: dbaf5a1d…` (`c6 :9`) | **VERIFIED** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` → `dbaf5a1d4f64…6db1a5cd91`, exact match |
| K10 Host and versions: Python 3.11.2, pytest 9.2.0, `Debian GNU/Linux 12 (bookworm)`, `Linux a7yr9xquq7 7.0.0-38-generic …` (`c6 :10–13`) | **VERIFIED** | `.venv/bin/python --version` → 3.11.2; `import pytest` → 9.2.0; `uname -n` → `a7yr9xquq7`; OS/platform strings match |
| K11 `12 passed in 11.59s`, 12 dots, `Exit code: 0`, `0 skipped, 0 failed` (`c6 :19–24`) | **VERIFIED arithmetically** | The test file the run exercised defines exactly **12** `def test_*` and uses no `parametrize` (12 dots = 12 collected tests); the only skip statement (`tests/test_loader_pipeline_parity.py:378`) fires only when the native module is unimportable, and `MEMDIO_PARITY_REQUIRE=1` makes that a hard error through `tests/_parity_native.py`, so `0 skipped` is consistent with exit 0 |
| K12 The only warning is the pytest-asyncio loop-scope deprecation (`c6 :16–18`) | **VERIFIED** | The text is the `asyncio_default_fixture_loop_scope` `PytestDeprecationWarning` from `pytest_asyncio/plugin.py`; it cannot affect the exit code |
| K13 The 12-test version is the worktree version, not the committed `64fae9b` version | **VERIFIED, with a revision caveat (D1)** | `tests/test_loader_pipeline_parity.py` has **11** `def test_*` at `64fae9b` (blob `063284d4`) and **12** at HEAD/worktree (blob `de8c8cfc`, +111 lines incl. `test_native_present_opt_in_selects_rust_and_frames_match` at `:323`). The worktree file's mtime is 2026-12-17 03:27:39, i.e. the 12-test version already existed when the 07:14Z run happened |

**Count:** 13 of 13 claims verified (K11/K13 arithmetically and by revision comparison), 0 partial,
0 wrong. Three notes (D1–D3).

## 1. The record (all 24 lines)

| Lines | Content |
|---|---|
| 1–3 | Banner, `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| 4–13 | Command, working directory, UTC start/end, HEAD, snapshot-manifest sha256, Python, pytest, host OS, uname |
| 15–21 | `FULL TEST OUTPUT`: three-line pytest-asyncio warning, `............  [100%]`, `12 passed in 11.59s`, end marker |
| 23–24 | `Exit code: 0`, `Skip/failure check : 0 skipped, 0 failed` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Method caveat** | The record pairs `HEAD: 64fae9be…` with a run of the **dirty worktree** test file. At that commit `tests/test_loader_pipeline_parity.py` has 11 tests (blob `063284d4`); the run shows 12 passed, which matches the uncommitted 12-test version (blob `de8c8cfc`, mtime 03:27:39Z, committed only in `dfdef82`). The record has no dirty-state paragraph, so on its face it reads as a clean-`64fae9b` proof, which it is not. The same dirty file is named in `c1a`'s capture-time dirty list at 03:27Z, corroborating the sequencing |
| D2 | Minor | Line 9 cites the **s24** snapshot manifest (`dbaf5a1d…`) as its baseline, yet the file itself exists only in the **final** snapshot (mtime 07:15Z vs the s24 capture at 04:34Z). So the record names a baseline snapshot that does not contain it, and no snapshot identifies the worktree state it actually ran |
| D3 | Minor | `phase5-results/INDEX.md:16` still specifies a sixteen-file matrix (`c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`) as **PENDING**, the "Entirely missing (5)" line at `:50` still names `c6`, and `:55`/`:79` still list c6 under "PENDING rerun", although this tracked 24-line local record exists and reproduces |

Nothing in the identity set depends on a snapshot copy or the index: the file is tracked and clean, so
size, line count, digest and blob resolve live, and the output block is self-consistent (12 test
functions, 12 dots, `12 passed`, no skip, exit 0).

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was not re-executed. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git hash-object`, `git diff`,
`git log`, `git status`, `ls`, `uname -n`, `grep`, `awk`, `od`, `.venv/bin/python --version` and a
read-only `import pytest` version print. Caveats: (a) the worktree is shared and volatile, so HEAD and
index states are point-in-time; (b) the file is tracked and clean, so any later edit would appear in
`git status`; (c) `12 passed` is checked against the test functions and parametrisation in the file
versions at `64fae9b` and HEAD, not by executing them.
