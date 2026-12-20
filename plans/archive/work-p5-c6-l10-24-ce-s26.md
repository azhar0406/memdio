# WORK — L10–24 verbatim of c6-loader-pipeline-parity-s24.txt (s26-CE)

**Task:** quote lines 10–24 verbatim of `phase5-results/c6-loader-pipeline-parity-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test, build, benchmark or network run (the pytest command
quoted as evidence text below is not a check executed here).

**Capture:** 2026-12-17T19:17:01Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,895 B** |
| Lines | **24 lines** (`wc -l` = 24 = `splitlines()`; newline-terminated) — L10–24 is the final 15 lines (tail) |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git blob / commit / mtime / mode | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` / `dfdef82` / 2026-12-17T07:15:00Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | 2 byte-identical copies: the live file and `source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` |

## L10–24 — verbatim (line number + `|` prefix added only for display)

```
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

L10–24 content bytes (UTF-8, excluding LF) sum to **1,211 B**. L14 and L22 are empty; L18 has a
2-space indent; all other lines are at column 0. L13 contains a hostname string and the literal
`Fri Sep  4` with **two spaces** between `Sep` and `4` — both quoted verbatim as evidence text only;
no connection, command or operation was performed against any host. The `|` prefixes are
display-only additions.

The slice is the environment/toolchain metadata and full raw test output of the C6 loader-pipeline
parity evidence: L10–L13 the toolchain and host metadata (Python 3.11.2, pytest 9.2.0, Debian 12
bookworm, host/uname); L14 blank; L15 the `=== FULL TEST OUTPUT ===` banner; L16–L18 a
pytest-asyncio `PytestDeprecationWarning` (`asyncio_default_fixture_loop_scope` unset) with its
two-space-indented `warnings.warn(...)` line; L19 the 12-dot progress line ending `[100%]`; L20
`12 passed in 11.59s`; L21 the `=== END FULL TEST OUTPUT ===` banner; L22 blank; L23 `Exit code: 0`;
L24 `Skip/failure check       : 0 skipped, 0 failed` — the last line of the file. L1–L9 (the command
and evidence header) are outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 15 quoted lines against the source `splitlines()` confirms **L10–L24 are
byte-exact**, including the fixed-column `Label : value` metadata, the `Fri Sep  4` double space on
L13, the empty lines (L14/L22), the 2-space indent on L18, the 12-dot progress line (L19), the exact
`12 passed in 11.59s` timing (L20), and the `Exit code: 0` / `0 skipped, 0 failed` result (L23–L24).
Line count confirmed two ways: `wc -l` = 24 and `splitlines()` = 24 (newline-terminated). Slice
content = 1,211 B.

## Consistency with existing reports

- Identity (1,895 B / 24 lines / SHA `f157e654…c08c0` / MD5 `140b6bb0…9a` / blob `cbcc1814` /
  `dfdef82` / mtime 07:15:00Z) matches `review-work-p5-c6-approval-status-s26.md:12`,
  `review-work-p5-c6-evidence-exist-check-s26.md:7`, `review-work-p5-c6-exit-claims-check-s26.md:8`,
  `review-work-p5-c6-exit-claims-s26.md:12`, `review-work-p5-c6-loader-content-s26.md:9`,
  `review-work-p5-c6-loader-header-s26.md:9`, `review-work-p5-index-c6-row-s26.md:12`,
  `work-p5-c2-c6-test-hashes-s26.md:16` and `work-p5-c4567-recheck-fix-s26.md:24`. The snapshot copy
  is byte-identical.
- Quoted content matches prior line-level quotes of this same range in the companion reports
  `work-p5-c6-l10-24-bb-s26.md`, `-bi-s26.md`, `-bm-s26.md`, `-bq-s26.md`, `-bu-s26.md`, `-bx-s26.md`
  and `-bz-s26.md`. Adjacent ranges are quoted in the `l1-9`, `l1-14` and `l1-20` reports. No
  conflicting quote found.
- Context note: C6 is the loader-pipeline parity evidence (12 passed / 0 skipped / 0 failed, exit 0
  at the older HEAD `64fae9b`); this slice is its metadata and raw output. This report merely quotes
  lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L10–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 24 lines / 1,895 B / SHA-256 `f157e654…c08c0` (MD5 `140b6bb0…9a`) / blob
`cbcc1814…ebe`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:15:00Z. This was a read-only quote
and identity check — no test, build, benchmark, network call or host operation, and no file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l10-24-ce-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
