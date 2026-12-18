# P5-C6-EVIDENCE-TAIL-R-S26 — last 10 lines of the C6 evidence file, verbatim

**Task:** quote the last 10 lines of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was edited;
no Git-mutating command; no benchmark, build or test. The recorded pytest command was **not**
re-executed.
**Capture:** 2026-12-17T15:40:13Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Last 10 lines, verbatim (lines 15–24 of 24)

```
============================= FULL TEST OUTPUT =============================
/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".
  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
............                                                             [100%]
12 passed in 11.59s
=========================== END FULL TEST OUTPUT ===========================

Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```

Notes on the quote:

- `tail -10` starts at **line 15** because the file has exactly **24 lines**; `:15` is the
  `FULL TEST OUTPUT` banner and `:24` is the `Skip/failure check` line.
- Line 22 in the quote is a **blank line** (the only other blank is `:14`, just above the quoted
  range). The `cat -A` check shows no tabs, no trailing spaces, and a single `$` at each line end —
  LF-only, no CR.
- Line 16 is long and is reproduced unbroken: the `pytest_asyncio/plugin.py:306:
  PytestDeprecationWarning:` message. Line 17 is the continuation warning paragraph, also unbroken.
- The `............` prefix on line 19 is **12 dots** for 12 collected/passed tests.
- The file's last byte is `\n` (confirmed with `tail -c 20 | od -c`: `… f a i l e d \n`), so line 24 is
  newline-terminated and the tail is **not** truncated.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| **Bytes** | **1,895** |
| **Lines** | **24** (`wc -l` = 24; trailing newline present, LF only, no CR) |
| **SHA-256** | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git | **tracked**, clean (`git status --porcelain` = 0 lines); last commit `dfdef82` 2026-12-17T08:28:07Z `wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` |
| mtime / birth | `2026-12-17 07:15:00.089089558Z` / `2026-12-17 07:15:00.088089558Z` (birth 1 ms before mtime — single write) |
| Mode | 644 |
| Snapshot copy | one byte-identical copy (1,895 B / `f157e654…c08c0`) at `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` |

## 3. Header context for the quoted tail (lines 1–14, not part of the requested range)

| Line | Content |
|---:|---|
| 1 | `================================================================================` |
| 2 | `Criterion 6 evidence: loader pipeline parity passes in required native parity mode` |
| 3 | `================================================================================` |
| 4 | `Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py` |
| 5 | `Working directory        : /home/node/work/memdio` |
| 6 | `UTC start                : 2026-12-17T07:14:38Z` |
| 7 | `UTC end                  : 2026-12-17T07:14:50Z` |
| 8 | `HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 9 | `Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 10 | `Python                   : Python 3.11.2` |
| 11 | `Pytest                   : pytest 9.2.0` |
| 12 | `Host OS                  : Debian GNU/Linux 12 (bookworm)` |
| 13 | `Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 14 | *(blank)* |

Consistency between header and quoted tail:

- Command (`:4`) targets `tests/test_loader_pipeline_parity.py`, which has **12** top-level test
  functions live (no parametrize) — matching the 12 dots (`:19`) and `12 passed in 11.59s` (`:20`).
  The test file's mtime is `2026-12-17 03:27:39Z`, i.e. **earlier** than the run at 07:14:38Z, so the
  12-test version was already on disk when the evidence was captured.
  Note a stale table figure elsewhere: `phase5-results/local-evidence.md:160` records
  `| tests/test_loader_pipeline_parity.py | 11 |`, while the live file has 12 and this evidence run
  passed 12 — recorded as an observation, no edit made.
- `UTC start` 07:14:38Z → `UTC end` 07:14:50Z is a 12 s interval that contains the recorded 11.59 s
  run; the file mtime 07:15:00.089Z follows `UTC end` by ~10 s (write after the run).
- `Exit code: 0` (`:23`) agrees with `0 skipped, 0 failed` (`:24`) and `12 passed` (`:20`).
- `HEAD` (`:8`) is the **capture-time** HEAD `64fae9b`; the live HEAD today is `e1b9066`, which is
  expected and not drift in the evidence.

## 4. Corroboration (recorded, not re-executed here)

- The snapshot manifest sha in `:9` (`dbaf5a1d…a5cd91`) is the same manifest hash the approved C5
  evidence carries, and it hashed identically when checked live in this session's earlier C5 task.
- The single snapshot copy is byte-identical (1,895 B / `f157e654…c08c0`), so the tail quoted above is
  the same from the preserved tree copy.
- `phase5-results/local-evidence.md:261` lists `tests/test_loader_pipeline_parity.py` among the **H4**
  matrix + loader-contract deliverables. Its per-file table at `:160` records 11 cases, which the live
  12-function file and this evidence run's 12-passed line contradict (§3) — recorded, not edited.

## 5. Scope and method

- Commands used (all read-only): `nl -ba … | tail -10`, `tail -10 … | cat -A`,
  `tail -c 20 … | od -c`, `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `grep -n '^$'`, `find`,
  `git ls-files --error-unmatch -- …`, `git status --porcelain`, `git log`.
- No `pytest`, no import, no build, no benchmark, no network call; the exit code and pass counts are
  recorded values from the evidence file, not re-derived.

## 6. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command. The host name inside the quoted evidence content is reproduced because the task asks for a
verbatim quote; this task made no live access to that host.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:40:13Z; file values are the committed s24 bytes.*