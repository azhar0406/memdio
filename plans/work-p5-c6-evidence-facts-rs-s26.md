# P5 C6 — loader pipeline parity evidence facts (rs, s26)

**Task:** verify live that `phase5-results/c6-loader-pipeline-parity-s24.txt` is 1,895 B / 24 lines with
SHA-256 prefix `f157e654`; write `plans/work-p5-c6-evidence-facts-rs-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded pytest
command was **not** re-executed (the pytest command is the evidence under test, and running it would
write `__pycache__` inside the repo); its arithmetic was checked structurally instead.
**Capture:** 2026-12-18T04:30–04:40Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c6 :N` = `phase5-results/c6-loader-pipeline-parity-s24.txt`;
`suite` = `tests/test_loader_pipeline_parity.py`.

---

## 0. Verdict

**The record is exactly as stated — 1,895 bytes, 24 lines, SHA-256 `f157e654…` — and its content is
internally consistent and corroborated by both snapshots. One substantive discrepancy: the record cites
`HEAD 64fae9b`, but the suite it ran is the 12-test worktree version (18,049 B), not the 11-test version
committed at `64fae9b` (13,639 B).**

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Bytes | **1,895** (`stat -c %s`, `wc -c`, `git cat-file -s HEAD:…` and the snapshot copy all agree) |
| Lines | **24** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** (prefix `f157e654`) |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z (the path's only commit) |
| mtime (UTC) | 2026-12-17 07:15:00.089 |
| Snapshot copies | **final tree only** (1,895 B, identical digest, 1 manifest entry); absent from the s24 tree, which was captured at 04:34:00Z — 2 h 41 m before this file existed |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,895 B | **VERIFIED** | Four independent readings return 1,895 |
| K2 24 lines | **VERIFIED** | `wc -l` 24, `awk END{NR}` 24, `grep -c ""` 24; LF-terminated |
| K3 SHA-256 starts `f157e654` | **VERIFIED** | Full digest `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `cbcc1814…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 07:15:00.089Z |
| K5 Present in the final snapshot, absent from the s24 one | **VERIFIED** | `source-snapshot-final-s24/tree/…` holds a 24-line / 1,895 B copy, `cmp` identical, sha `f157e654…`; final manifest has exactly **1** matching entry (1,895 B); the s24 tree and its 691-entry manifest have **0** |
| K6 Command matches criterion 6 (`c6 :4`; `plans/phase5-exit-criteria.md:10`) | **VERIFIED, one spelling difference (D3)** | Criterion: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py`; record: same prefix plus `.venv/bin/python -m`. Same interpreter, same flags, same target |
| K7 `HEAD 64fae9b` (`c6 :8`) is structurally pinned | **VERIFIED** | `git rev-parse dfdef82^1` → `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, and the s24 manifest's `repo.base_commit_HEAD` is the same SHA; current HEAD `e1b9066` is post-capture drift |
| K8 Snapshot SHA cited at `c6 :9` is the s24 manifest | **VERIFIED** | `dbaf5a1d4f64…5cd91` = `source-snapshot-s24/manifest.json` (`snapshot_id p5-stable-s24-20261217T043400Z-07a76158`, base `64fae9b`, captured 04:34:00Z, 691 entries). Correct choice: at 07:15 the final snapshot did not exist yet |
| K9 Environment lines (`c6 :10–13`) | **VERIFIED** | `.venv/bin/python -VV` → `Python 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]`; `pytest 9.2.0`; `uname` host line `Linux a7yr9xquq7 7.0.0-38-generic … x86_64 GNU/Linux` matches `c6 :13`; OS Debian 12 (bookworm) |
| K10 Timing arithmetic (`c6 :6–7`, mtime) | **VERIFIED** | Window 07:14:38Z→07:14:50Z = **12 s**; the file was written **10.089 s** after the window closes, i.e. after the runner collected output — consistent |
| K11 `12 passed`, 12 dots (`c6 :19–20`) | **VERIFIED arithmetically** | The tested suite defines **12** test functions and has **0** `parametrize`/`skipif`, so 12 collected is the only possible count; `c6 :19` contains exactly **12** dots immediately before `[100%]` |
| K12 The tested source is the 12-test version, and both snapshots pin it | **VERIFIED (this is D1)** | Tested-version candidates: `64fae9b` = 13,639 B, sha256 `91067899…`, blob `063284d4`, **11** tests; `dfdef82`/HEAD/worktree = 18,049 B, sha256 `ce94813c…`, blob `de8c8cfc`, **12** tests. **Both** manifests pin `tests/test_loader_pipeline_parity.py` at `18049 / ce94813c9e` (s24 04:34 and final 07:51), bracketing the 07:14 run, and the working file's mtime is 03:27:39Z — the 12-test version was on disk throughout |
| K13 The 12th test is the native-selection test | **VERIFIED** | The single added test is `test_native_present_opt_in_selects_rust_and_frames_match` (`suite:323`); the run's 12 dots therefore include the test that asserts `using_rust is True`, `fallback_reason is None` and native frames match the pure-Python goldens |
| K14 Output block (`c6 :16–20`) is 810 bytes and its warning is genuine | **VERIFIED** | The five output lines total **810 B** (185 + 369 + 76 + 79 + 19 + newlines). The warning names `.venv/…/pytest_asyncio/plugin.py:306`, where the exact `warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))` call lives, guarded by `if not default_fixture_loop_scope`; `asyncio_default_fixture_loop_scope` is set in **0** config files (`pyproject.toml` has only `asyncio_mode = "auto"`), so the warning is expected on every run |
| K15 `0 skipped, 0 failed` (`c6 :24`) | **VERIFIED** | The summary line reads `12 passed in 11.59s` with no `s`/`x`/`f` markers, the dots line is 12 plain dots, and nothing in the block matches a skip or failure report — consistent with the footer |
| K16 The suite never reads `MEMDIO_PARITY_REQUIRE` | **VERIFIED (this is D2)** | `grep -c MEMDIO_PARITY_REQUIRE` = **0** in both the 11-test and 12-test revisions; `_parity_native` is not imported. The suite's only `pytest.skip` (`suite:378–381`, inside the 12th test) fires when `memdio_rs_native` is not importable — it **skips** rather than fails, even under `MEMDIO_PARITY_REQUIRE=1` |

**Count:** 16 of 16 claims verified (K5 by `cmp` + manifest count, K11/K14/K15 by arithmetic and source
inspection, K12/K16 by revision diff and grep), 0 partial, 0 wrong. Four notes (D1–D4).

## 1. Shape of the record (24 lines)

| Lines | Content |
|---|---|
| 1–3 | Ruled title: "Criterion 6 evidence: loader pipeline parity passes in required native parity mode" |
| 4–5 | Exact command (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`) and cwd |
| 6–7 | UTC window 07:14:38Z–07:14:50Z |
| 8–9 | `HEAD 64fae9be…` and the s24 manifest SHA-256 |
| 10–13 | Python 3.11.2, pytest 9.2.0, OS, uname |
| 15–21 | `FULL TEST OUTPUT`: pytest-asyncio deprecation warning (3 lines), 12 dots → `[100%]`, `12 passed in 11.59s` |
| 23–24 | `Exit code: 0` and `Skip/failure check : 0 skipped, 0 failed` |

There is exactly one C6 evidence file in the repository (`for f in phase5-results/c6-*` returns only this
one), and it is the only C6 path `dfdef82` ever committed.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Moderate (cited HEAD ≠ tested source)** | `c6 :8` cites `HEAD 64fae9be…`, but that commit's `tests/test_loader_pipeline_parity.py` is **13,639 B / 11 tests** (sha256 `91067899…`, blob `063284d4`), so at `64fae9b` the suite can produce at most 11 passes, never the recorded 12. The run used the uncommitted 18,049 B / 12-test file (sha256 `ce94813c…`, blob `de8c8cfc`) that `dfdef82` later committed. The record has no dirty-state paragraph, so its HEAD line alone cannot reproduce the evidence. Mitigation: both snapshot manifests pin the tested file at `18049 / ce94813c9e` (04:34 and 07:51 captures bracket the run) and the file's mtime is 03:27:39Z, so the tested source is still identifiable from the snapshots — but not from the record |
| D2 | **Moderate (required-mode not enforced)** | The title calls this "required native parity mode", yet the suite contains **zero** references to `MEMDIO_PARITY_REQUIRE` and does not import `tests/_parity_native.py`; the environment prefix at `c6 :4` is inert for this file. Worse, the 12th test's `if not native["native"]: pytest.skip(...)` (`suite:378–381`) turns a missing native extension into a **skip**, not a failure, so the command would still exit 0 with `11 passed, 1 skipped` on a native-less interpreter. The recorded run itself did not skip (12 plain dots), so the evidence does show native presence at 07:14 — but the command does not enforce that requirement, only the output happens to demonstrate it |
| D3 | Minor (command spelling) | Criterion 6 (`plans/phase5-exit-criteria.md:10`) spells the proof `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py`; the record uses `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/…`. Equivalent invocation of the same interpreter and flags, but not character-for-character, unlike the C9/C10/C11 records |
| D4 | Minor (index points elsewhere) | `phase5-results/INDEX.md:16` marks criterion 6 **PENDING** and names 16 CI artefacts (`c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt`) that do not exist; the real local record has a different name (`c6-loader-pipeline-parity-s24.txt`), so the index neither records it as present nor points at it |

None of the notes changes the file facts: size, line count and hash are exact; the record sits in the
final snapshot tree with the same digest and in the final manifest as a 1,895-byte entry; its window,
mtime, dot count, summary line and dependency-warning provenance all check out; and the "12 passed"
figure is exactly the number of tests in the version both snapshots pin.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the recorded pytest command was not executed. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git hash-object`, `git log`,
`git status`, `ls`, `grep`, `awk`, `od`, `sed`, `cmp`, `uname`, `.venv/bin/python -VV`, a read-only
`import pytest` version print, and `python3`/`.venv/bin/python` for manifest parsing, byte arithmetic
and diffing the two revisions of the suite. Caveats: (a) the worktree is shared and volatile, so HEAD,
status and untracked counts are point-in-time; (b) the record is tracked and clean, so any later edit
would appear in `git status`; (c) the pass/fail result is verified arithmetically against the pinned
suite (12 tests, no parametrisation, no skip marker in the output) rather than by re-running pytest.
