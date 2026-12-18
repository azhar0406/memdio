# P5 C7 — opt-out leg evidence facts (qv, s26)

**Task:** verify live that `phase5-results/c7-optout-leg-s24.txt` is 1,256 B / 16 lines with SHA-256
prefix `7cf06505`; write `plans/work-p5-c7-evidence-facts-qv-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark or pytest run.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

---

## 0. Verdict

**The record is exactly as stated: 1,256 bytes, 16 lines, SHA-256 `7cf06505…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes | **1,256** (`stat -c %s`, `wc -c`, `git cat-file -s` of the blob, snapshot copy — all agree) |
| Lines | **16** (`wc -l`, `awk END{NR}`, `grep -c ""` — all 16; ends with `\n`) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** (prefix `7cf06505`) |
| Git blob | `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 06:51:55 |
| Snapshot copy | `phase5-results/source-snapshot-final-s24/tree/phase5-results/` — 1,256 B, identical SHA-256 |
| Earlier snapshot | absent from `source-snapshot-s24/tree` (captured 04:34Z, before this 06:51Z record) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 1,256 B | **VERIFIED** | Four independent readings (stat, `wc -c`, `git cat-file -s`, snapshot copy size) all return 1,256 |
| K2 16 lines | **VERIFIED** | `wc -l` 16, `awk END{NR}` 16, `grep -c ""` 16; last byte is `\n`, so newline count = line count |
| K3 SHA-256 prefix `7cf06505` | **VERIFIED** | Full digest `7cf065056d82…1f63ca58`; first eight hex digits are `7cf06505` |
| K4 Tracked, committed, clean | **VERIFIED** | Blob `55287bf8…` in `dfdef82`; no worktree modification |
| K5 Header field set: Command / Versions / Host / UTC / HEAD / Snapshot Manifest SHA256 / Exit Code (`c7 :1–6,:16`) | **VERIFIED as present** | All seven lines exist in that order; see D1 for the two fields the other evidence records carry and this one omits |
| K6 Command is the criterion-7 proof command (`c7 :1`) | **VERIFIED** | `plans/phase5-exit-criteria.md:11` requires `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`; the record's `.venv/bin/python -m pytest -q …` is that command with the project interpreter and nothing else added |
| K7 Versions: Python 3.11.2, pytest 9.2.0 (`c7 :2`) | **VERIFIED** | `.venv/bin/python --version` → 3.11.2; `import pytest` → 9.2.0 |
| K8 HEAD `64fae9b` (`c7 :5`) | **VERIFIED as capture baseline** | `64fae9b` is the s24 base commit in the snapshot manifest; HEAD is now `e1b9066` (post-capture drift, not an error) |
| K9 Snapshot Manifest SHA256 `dbaf5a1d…` (`c7 :6`) | **VERIFIED** | `sha256sum phase5-results/source-snapshot-s24/manifest.json` → `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`, exact match |
| K10 UTC `Thu Dec 17 06:51:07 UTC 2026` (`c7 :4`) | **VERIFIED** | File mtime 06:51:55Z, 48 s later — consistent with a header written just before the run finished |
| K11 `16 passed in 14.72s`, 16 dots, `Exit Code: 0` (`c7 :13–16`) | **VERIFIED arithmetically** | `tests/test_codec_parity_matrix.py` defines 12 test functions, `tests/test_codec_determinism.py` 4, and neither file uses `parametrize` → 16 collected tests; the output block contains 16 dots, `16 passed` and no `skipped`; exit 0 matches the criterion's "exits 0" |
| K12 The only warning is a pytest-asyncio deprecation (`c7 :8–12`) | **VERIFIED** | The text is the `asyncio_default_fixture_loop_scope` `PytestDeprecationWarning` from `pytest_asyncio/plugin.py`; it is not an error and does not affect the exit code |
| K13 The record is a single local cell, not the eight-cell matrix (`c7` whole file) | **NOTE** | `phase5-results/INDEX.md:17` still specifies eight files (`USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`) and marks row 7 **PENDING**; the s24 file proves criterion 7's local-only leg on Debian/py3.11 only |

**Count:** 12 of 12 checkable claims verified (K8 at capture time; K11 and K12 arithmetically/textually),
0 partial, 0 wrong. K13 is a scope observation, not a claim. Two minor notes (D1–D2).

## 1. Content of the record (16 lines)

| # | Line content |
|---|---|
| 1 | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 2 | `Versions: Python 3.11.2, pytest 9.2.0` |
| 3 | `Host: Linux a7yr9xquq7 … x86_64 GNU/Linux` |
| 4 | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| 5 | `HEAD: 64fae9b` |
| 6 | `Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 7–8 | `---`, then the `pytest_asyncio` deprecation warning (5 wrapped lines, 8–12) |
| 13–14 | 16 dots + `[100%]`, then `16 passed in 14.72s` |
| 15–16 | `---`, then `Exit Code: 0` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Unlike the C1 and C4 records, this file has no explicit working-directory line, no evidence-file-name line and no criterion reference. The cwd is only inferable from the warning path (`/home/node/work/memdio/.venv/…`), and nothing in the file says it answers criterion 7. The command, versions, host, UTC, HEAD, snapshot hash and exit code are all present, so the record is still self-identifying enough to be used |
| D2 | Minor | `phase5-results/INDEX.md` is stale about this evidence: row 7 lists only the eight-cell matrix as **PENDING**, and the "Entirely missing" line still names `c7` — although the s24 local record exists, is tracked and reproduces. The index was amended for c4's local-only recording but not for c7's |

Neither note changes the fact set: the size, line count and hash all match, the snapshot copy is
byte-identical, and the recorded run is arithmetically consistent (12 + 4 tests, no parametrisation,
16 dots, `16 passed`, exit 0).

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and the pytest command was **not** re-run (re-running would mint new evidence rather than
verify the recorded bytes). Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`,
`git ls-files -s`, `git log`, `git status`, `git show`, `ls`, `find`, `grep`, `awk`, `od`,
`.venv/bin/python --version` and a read-only `import pytest` version print. Caveats: (a) the worktree
is shared and volatile, so HEAD and index states are point-in-time; (b) the file is tracked and clean,
so any later change would appear in `git status`; (c) the `16 passed` figure is checked against the
test functions and parametrisation in the two named files, not by executing them.
