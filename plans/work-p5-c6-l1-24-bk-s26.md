# WORK — all 24 lines verbatim of c6-loader-pipeline-parity-s24.txt (s26-BK)

**Task:** quote all 24 lines verbatim of `phase5-results/c6-loader-pipeline-parity-s24.txt` (whole file).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:59:21Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,895 B** |
| Lines | **24 lines** (`wc -l` = 24 = `splitlines()`; newline-terminated) — the whole file |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git blob / commit / mtime / mode | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` / `dfdef82` / 2026-12-17T07:15:00Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Snapshot copy | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` — exists, **byte-identical** |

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

All 24 lines' content bytes (UTF-8, excluding LF) sum to **1,871 B**. Indentation: L18 is a
2-space-indented `warnings.warn(...)` line; all other lines are at column 0. L14 and L22 are empty;
L1/L3 are 80-char `=` rules; L15 and L21 are `=`-decorated full-test-output fences.

The file is the criterion-6 evidence record: L1–L3 title banner (`Criterion 6 evidence: loader
pipeline parity passes in required native parity mode`); L4–L13 the provenance header — exact command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`, working
dir, UTC window (07:14:38Z–07:14:50Z), historical HEAD `64fae9be…`, snapshot manifest sha
`dbaf5a1d…d91`, Python/pytest versions, host OS and uname; L15–L21 the fenced full pytest output — a
`pytest_asyncio` `PytestDeprecationWarning` about `asyncio_default_fixture_loop_scope` (L16–L18), the
12-dot progress line (L19), `12 passed in 11.59s` (L20); L23–L24 `Exit code: 0` and
`Skip/failure check       : 0 skipped, 0 failed`.

## Byte-exact verification

A programmatic diff of all 24 quoted lines against the source `splitlines()` confirms **L1–L24 are
byte-exact**, including the 80-char `=` rules, the space-padded field labels (e.g.
`Command                  :`, `Skip/failure check       :`), the 2-space indent on L18, the 12-dot
progress line, and the full warning text. Line count confirmed three ways: `wc -l` = 24, newline
count = 24, and `splitlines()` = 24 (all agree, newline-terminated). The whole file is quoted; no
lines are omitted.

## Consistency with existing reports

- Identity (1,895 B / 24 lines / SHA `f157e654…c08c0` / blob `cbcc1814` / `dfdef82` / mtime
  07:15:00Z / snapshot copy byte-identical) matches `review-work-p5-c6-evidence-exist-check-s26.md:7`,
  `review-work-p5-c6-exit-claims-check-s26.md:8`, `review-work-p5-c6-approval-status-s26.md:12`,
  `review-work-p5-c6-loader-header-s26.md:9`, `review-work-p5-c6-loader-content-s26.md:9`,
  `work-p5-c6-evidence-exist-s26.md:10,75`, `work-p5-c4567-recheck-fix-s26.md:24`,
  `work-p5-c4567-recheck-s26.md:29`, and `work-p5-c2-c6-test-hashes-s26.md:16`.
- Quoted content matches prior line-level quotes: L20 `12 passed in 11.59s`, L23 `Exit code: 0`, L24
  `0 skipped, 0 failed` (`review-p5-c6-evidence-s24.md:8`,
  `review-work-p5-c6-exit-claims-check-s26.md:9`, `review-work-p5-c6-loader-content-s26.md:11`,
  `review-work-p5-c6-loader-header-s26.md:11`), and the whole-file quote in
  `work-p5-c6-evidence-command-lines-av-s26.md` (L1–24) plus the L14–24 companion
  `work-p5-c6-l14-24-bh-s26.md`. No conflicting quote found.
- Context note: this is the **canonical historical s24 C6 evidence** (native parity mode, 12 passed,
  exit 0, at older HEAD `64fae9b`), distinct from a later independent rerun
  (`review-work-p5-c6-approval-status-s26.md:12`). This report merely quotes lines; it makes no
  criterion-status claim. L13's uname string is reproduced verbatim as evidence text; no operation
  was performed against any host named in it.

No discrepancy found.

## Verdict

All 24 lines of `phase5-results/c6-loader-pipeline-parity-s24.txt` are quoted verbatim above and
verified byte-exact. Source file: 24 lines / 1,895 B / SHA-256 `f157e654…c08c0` (MD5
`140b6bb0…0b9a`) / blob `cbcc1814…8ebe`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:15:00Z.
This was a read-only quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-24-bk-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
