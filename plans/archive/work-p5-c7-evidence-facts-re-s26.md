# P5 C7 — opt-out leg evidence facts, second dedicated pass (re, s26)

**Task:** verify live that `phase5-results/c7-optout-leg-s24.txt` is 1,256 B / 16 lines with SHA-256
prefix `7cf06505`; write `plans/work-p5-c7-evidence-facts-re-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
pytest command was **not** re-run.
**Capture:** 2026-12-18T03:45:26Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**All three requested facts hold: 1,256 bytes, 16 lines, SHA-256 `7cf06505…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes | **1,256** (`stat -c %s`, `wc -c`, `git cat-file -s`, snapshot copy — all agree) |
| Lines | **16** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** (prefix `7cf06505`) |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 06:51:55 |
| Final-snapshot copy | 1,256 B, identical SHA-256 |
| Earlier s24 snapshot | absent (captured 04:34Z, before this 06:51Z run) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,256 B | **VERIFIED** | Four independent readings return 1,256 |
| K2 16 lines | **VERIFIED** | `wc -l` 16, `awk END{NR}` 16, `grep -c ""` 16; LF-terminated |
| K3 SHA-256 starts `7cf06505` | **VERIFIED** | Full digest `7cf065056d82…1f63ca58`; the final-snapshot copy is byte-identical |
| K4 Tracked, committed, clean | **VERIFIED** | Blob `55287bf8…` from `dfdef82`; porcelain empty |
| K5 Line 1 is criterion 7's proof command | **VERIFIED** | `plans/phase5-exit-criteria.md:11` requires `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` to exit 0; line 1 is that command with `.venv/bin/python -m` and nothing else |
| K6 Header block gives versions, host, UTC, HEAD and snapshot-manifest hash (`c7 :2–6`) | **VERIFIED** | Python 3.11.2 and pytest 9.2.0 match the venv; host and uname are this machine (`uname -n` → `a7yr9xquq7`); `HEAD: 64fae9b` is the capture baseline; the manifest digest matches `source-snapshot-s24/manifest.json` |
| K7 UTC `06:51:07Z` vs mtime `06:51:55Z` (`c7 :4`) | **VERIFIED** | 48 s between the recorded run second and the file write |
| K8 `16 passed in 14.72s`, 16 dots, `Exit Code: 0` (`c7 :13–16`) | **VERIFIED arithmetically** | `tests/test_codec_parity_matrix.py` has **12** `def test_*` and `tests/test_codec_determinism.py` has **4**; neither uses `parametrize`, so 16 collected tests is the only possible count, and the block shows exactly 16 dots |
| K9 The only warning is the pytest-asyncio loop-scope deprecation (`c7 :8–12`) | **VERIFIED** | The text is the `asyncio_default_fixture_loop_scope` `PytestDeprecationWarning` from `pytest_asyncio/plugin.py`; it is not an error |
| K10 No skip or failure is recorded anywhere in the file | **VERIFIED** | `grep -ci skipped` → 0; no `failed`/`error` line; the 16 dots are all passes |
| K11 The two test files it exercises are unchanged since before the capture | **VERIFIED** | `test_codec_determinism.py` mtime 2026-12-16 18:55, `test_codec_parity_matrix.py` 2026-12-16 12:49; both tracked and clean, so the recorded 16-test set is the same set that exists today |

**Count:** 11 of 11 claims verified (K8/K9 arithmetically and textually, K5 by command comparison),
0 partial, 0 wrong. Two minor notes (D1–D2).

## 1. How the 16 lines break down

| Lines | Content |
|---|---|
| 1 | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 2–6 | `Versions`, `Host`, `UTC`, `HEAD`, `Snapshot Manifest SHA256` |
| 7 | `---` |
| 8–11 | pytest-asyncio deprecation warning (four lines, one blank) |
| 12 | `---` |
| 13–14 | `................  [100%]`, `16 passed in 14.72s` |
| 15–16 | `---`, `Exit Code: 0` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | The record has no explicit working-directory line, no evidence-file-name line and no criterion reference. The cwd is only inferable from the warning path (`/home/node/work/memdio/.venv/…`), and nothing in the file states that it answers criterion 7. Command, versions, host, UTC, HEAD, snapshot hash and exit code are all present, so it remains usable |
| D2 | Minor | `phase5-results/INDEX.md:17` still specifies a sixteen-file matrix (`USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`) and marks row 7 **PENDING**, while the "Entirely missing" line still names `c7`. This tracked local record proves the criterion's local-only run on Debian/py3.11 but is not reflected in the index |

Neither note changes the fact set: size, line count and hash are exact, the snapshot copy is
byte-identical, and the recorded run is self-consistent (12 + 4 test functions, 16 dots, `16 passed`,
no skip, exit 0).

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was not re-executed. Facts came from `stat`, `wc`, `sha256sum`,
`git cat-file -s`, `git ls-files -s`, `git log`, `git status`, `ls`, `uname -n`, `grep`, `awk`, `od`,
`.venv/bin/python --version` and a read-only `import pytest` version print. Caveats: (a) the worktree
is shared and volatile, so HEAD and index states are point-in-time; (b) the file is tracked and clean,
so any later change would appear in `git status`; (c) `16 passed` is checked against the test
functions and parametrisation in the two named files, not by executing them.
