# WORK — all 24 lines verbatim of c6-loader-pipeline-parity-s24.txt (s26-CT)

**Task:** quote all 24 lines (the whole file) of `phase5-results/c6-loader-pipeline-parity-s24.txt`
verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test or benchmark run
(the pytest output quoted below is evidence text, not a check executed here).

**Capture:** 2026-12-17T20:12:34Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). This whole file was quoted earlier as tasks
`-bd/-bj/-bk/-bp/-bt/-cb/-cd/-cf/-cp/-cs`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,895 B** (= 1,871 B of line content + 24 LF) |
| Lines | **24 lines** (`wc -l` = 24 = `splitlines()` = newline count; newline-terminated) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git blob / commit / mtime / mode | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` / `dfdef82` / 2026-12-17T07:15:00Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | 2 byte-identical copies: the live file and `source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` |

## L1–24 — verbatim, whole file (line number + `|` prefix added only for display)

```
1|================================================================================
2|Criterion 6 evidence: loader pipeline parity passes in required native parity mode
3|================================================================================
4|Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
5|Working directory        : /home/node/work/memdio
6|UTC start                : 2026-12-17T07:14:38Z
7|UTC end                  : 2026-12-17T07:14:50Z
8|HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
9|Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
10|Python                   : Python 3.11.2
11|Pytest                   : pytest 9.2.0
12|Host OS                  : Debian GNU/Linux 12 (bookworm)
13|Host/uname               : Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
14|
15|============================= FULL TEST OUTPUT =============================
16|/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
17|The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly to avoid unexpected behavior in future versions. Valid fixture loop scopes are: "function", "class", "module", "package", "session".
18|  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
19|............                                                             [100%]
20|12 passed in 11.59s
21|=========================== END FULL TEST OUTPUT ===========================
22|
23|Exit code: 0
24|Skip/failure check       : 0 skipped, 0 failed
```

All 24 lines' content bytes (UTF-8, excluding LF) sum to **1,871 B**; with the 24 line-feed bytes the
file is 1,895 B. L14 and L22 are empty lines; L18 has 2 leading spaces; all other lines are at column
0. The `|` prefixes are display-only additions. L13 contains the literal `Fri Sep  4` with **two
spaces** between `Sep` and `4` and a hostname string — quoted verbatim as evidence text only; no
connection, command or operation was performed against any host.

The file is the C6 loader-pipeline-parity evidence: L1–L3 a `=` banner and title (criterion 6,
loader pipeline parity in required native parity mode); L4–L13 the metadata block (exact command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`,
working directory, UTC window 07:14:38Z→07:14:50Z, HEAD `64fae9be…`, snapshot manifest sha256
`dbaf5a1d…cd91`, Python 3.11.2, pytest 9.2.0, Debian 12 bookworm, host/uname); L15 the
`FULL TEST OUTPUT` banner; L16–L18 the pytest-asyncio `asyncio_default_fixture_loop_scope` deprecation
warning (L17 is the full 369-byte sentence); L19 the 12-dot progress line `[100%]`; L20
`12 passed in 11.59s`; L21 the `END FULL TEST OUTPUT` banner; L23 `Exit code: 0`; L24
`Skip/failure check : 0 skipped, 0 failed`.

## Byte-exact verification

A programmatic diff of all 24 quoted lines against the source `splitlines()` confirms **L1–L24 are
byte-exact**, including the `=` banners, the padded `key : value` metadata alignment, the exact
command, the 40-hex HEAD and manifest hashes (L8/L9), the `Fri Sep  4` double space and hostname on
L13, the two empty lines (L14/L22), the 2-space indent on L18, the full 369-byte warning sentence
(L17), and the `12 passed in 11.59s` / `Exit code: 0` / `0 skipped, 0 failed` results. Line count
confirmed three ways: `wc -l` = 24, newline count = 24 and `splitlines()` = 24 (newline-terminated).
Slice content = 1,871 B (whole file = 1,895 B).

## Consistency with existing reports

- Identity (1,895 B / 24 lines / SHA `f157e654…c08c0` / MD5 `140b6bb0…b9a` / blob `cbcc1814…be` /
  `dfdef82` / mtime 07:15:00Z) matches `review-work-p5-c6-approval-status-s26.md:12`,
  `review-work-p5-c6-evidence-exist-check-s26.md:7`, `review-work-p5-c6-exit-claims-check-s26.md:8`,
  `review-work-p5-c6-exit-claims-s26.md:12`, `review-work-p5-c6-exit-verify-s26.md:11`,
  `review-work-p5-c6-loader-content-s26.md:9`, `review-work-p5-c6-loader-header-s26.md:9`,
  `review-work-p5-c6-matrix-s26.md:10`, and the earlier exact-range reports `l1-24-bd/bj/bk/bp/bt/cb/
  cd/cf/cp/cs-s26.md` and `work-p5-c6-loader-parity-s25.md`. The final-s24 copy is byte-identical.
- Quoted content matches prior line-level quotes: the exact command, HEAD `64fae9b`, manifest hash,
  `12 passed in 11.59s`, `Exit code: 0` and `0 skipped, 0 failed` appear in the cited review reports
  and the sibling whole-file quotes. No conflicting quote found.
- Context note: C6 is the loader-pipeline-parity evidence (12 passed, exit 0 at HEAD `64fae9b`,
  recorded as the canonical historical run, distinguished from later reruns); this report quotes the
  whole file. It makes no criterion-status claim.

No discrepancy found.

## Verdict

All 24 lines of `phase5-results/c6-loader-pipeline-parity-s24.txt` are quoted verbatim above and
verified byte-exact (1,871 B content / 1,895 B file). Source file: 24 lines / 1,895 B / SHA-256
`f157e654…c08c0` (MD5 `140b6bb0…b9a`) / blob `cbcc1814…be`, tracked-clean at `dfdef82`, mtime
2026-12-17T07:15:00Z. This was a read-only quote and identity check — no test, build, benchmark,
network call or host operation, and no file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-24-ct-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
