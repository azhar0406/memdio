# WORK — all 24 lines of c6-loader-pipeline-parity-s24.txt verbatim (s26-EM)

**Task:** quote lines 1–24 (the whole file) verbatim of `phase5-results/c6-loader-pipeline-parity-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the pytest result lines quoted below are evidence text, not checks executed here).

**Capture:** 2026-12-17T21:46:33Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same whole file was quoted earlier as tasks
`-bd/-bj/-bk/-bp/-bt/-cb/-cd/-cf/-cp/-cs/-ct/-cu/-cv/-cz/-db/-de/-dh/-dk/-dp/-dt/-ee`; the live source
file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,895 B** (whole file); content bytes excluding LFs = **1,871 B** |
| Lines | **24 lines** (`wc -l` = 24 = `splitlines()` = newline count; newline-terminated) — this task quotes the whole file |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git blob / commit / mtime / mode | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` / `dfdef82` / 2026-12-17T07:15:00Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, **0 non-ASCII bytes** — pure ASCII; every line ends with a single LF |
| Copies | 2 byte-identical copies: the live file and one snapshot-tree copy (`source-snapshot-final-s24/tree/phase5-results/…`) |

## L1–24 — verbatim (whole file; line number + `|` prefix added only for display)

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

L1–L24 content bytes (UTF-8, excluding LF) sum to **1,871 B**. L14 and L22 are empty; L18 has 2
leading spaces; all other lines are at column 0. L1 and L3 are 80-character `=` separators; L15 and L21
are 76-character `FULL TEST OUTPUT` / `END FULL TEST OUTPUT` banners. The `|` prefixes are display-only
additions. This file is pure ASCII.

The file is the C6 loader-pipeline-parity evidence: L1–L3 the criterion-6 banner; L4–L13 the run metadata
(command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`,
working directory, UTC start/end 07:14:38Z→07:14:50Z, recorded HEAD `64fae9be…`, snapshot manifest
sha256, Python 3.11.2, pytest 9.2.0, Debian 12 host OS, and the host/uname string); L14 empty; L15 the
`FULL TEST OUTPUT` banner; L16–L17 the pytest-asyncio `PytestDeprecationWarning` about the unset
`asyncio_default_fixture_loop_scope` (L17 is the full 369-byte explanatory line); L18 the 2-space-indented
`warnings.warn(...)` line; L19 the 12-dot `[100%]` progress line; L20 `12 passed in 11.59s`; L21 the
`END FULL TEST OUTPUT` banner; L22 empty; L23 `Exit code: 0`; and L24 `Skip/failure check       : 0 skipped,
0 failed`. L13's host/uname text (including `a7yr9xquq7` and the double space in `Fri Sep  4`) is quoted
as recorded text only; no host operation was performed.

## Byte-exact verification

A programmatic diff of all 24 quoted lines against the source `splitlines()` confirms **L1–L24 are
byte-exact**, including the 80-char `=` separators (L1/L3), the exact command and run metadata (L4–L13),
the host/uname string (L13), the 76-char output banners (L15/L21), the full 369-byte warning line (L17),
the 2-space-indented `warnings.warn` (L18), the 12-dot progress line (L19), `12 passed in 11.59s` (L20),
`Exit code: 0` (L23) and `0 skipped, 0 failed` (L24). Empty lines L14/L22 and the L18 indentation are
preserved. Line count confirmed two ways: `wc -l` = 24 and `splitlines()` = 24 (newline-terminated).
Content = 1,871 B (pure ASCII). Both copies are byte-identical (whole file).

## Consistency with existing reports

- Identity (1,895 B / 24 lines / SHA `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` / MD5 `140b6bb03f8a8aab708af917bb0e6b9a` / blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` / `dfdef82` /
  mtime 07:15:00Z) matches `review-work-p5-c6-approval-status-s26.md:12`,
  `review-work-p5-c6-evidence-exist-check-s26.md:7`,
  `review-work-p5-c6-exit-claims-check-s26.md:8`, `review-work-p5-c6-exit-claims-s26.md:12`,
  `review-work-p5-c6-exit-verify-s26.md:11`, `review-work-p5-c6-footer-j-s26.md:8`,
  `review-work-p5-c6-loader-content-s26.md:9`, `review-work-p5-c6-loader-header-s26.md:9`, and the
  earlier whole-file reports `work-p5-c6-l1-24-bd/bj/bk/bp/bt/cb/cd/cf/cp/cs/ct/cu/cv/cz/db/de/dh/dk/dp/dt/ee-s26.md`.
- Quoted content matches prior line-level quotes of this file in those companions (banner, metadata,
  FULL TEST OUTPUT block, `12 passed in 11.59s`, `Exit code: 0`, `0 skipped, 0 failed`). No conflicting
  quote found.
- Context note (quoted as recorded metadata only): the file records a criterion-6 run with HEAD
  `64fae9be…` (older than current `e1b9066`) and `12 passed` / exit 0; existing reviews distinguish this
  historical record from the later rerun. This report quotes only the file and makes no criterion-status
  claim.

No discrepancy found.

## Verdict

L1–L24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` are quoted verbatim above and verified
byte-exact (whole file, 24 lines / 1,895 B / 1,871 B content / SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`). Source file: 24
lines / 1,895 B / SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` (MD5 `140b6bb03f8a8aab708af917bb0e6b9a`) / blob `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, tracked-clean at `dfdef82`,
mtime 2026-12-17T07:15:00Z. This was a read-only quote and identity check — no test, build, benchmark,
network call or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-24-em-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
