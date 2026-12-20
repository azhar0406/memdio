# WORK — all 16 lines verbatim of c7-optout-leg-s24.txt (s26-BW)

**Task:** quote all 16 lines verbatim of `phase5-results/c7-optout-leg-s24.txt` (whole file).

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run (the pytest command quoted below
is evidence text, not a check executed here).

**Capture:** 2026-12-17T18:46:56Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c7-optout-leg-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,256 B** |
| Lines | **16 lines** (`wc -l` = 16 = `splitlines()`; newline-terminated) — the whole file |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git blob / commit / mtime / mode | `55287bf8dd8214417537a61932ecf391abeb00d3` / `dfdef82` / 2026-12-17T06:51:55Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | 2 byte-identical copies: the live file and `source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` |

## L1–16 — verbatim, whole file (line number + `|` prefix added only for display)

```
1|Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
2|Versions: Python 3.11.2, pytest 9.2.0
3|Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
4|UTC: Thu Dec 17 06:51:07 UTC 2026
5|HEAD: 64fae9b
6|Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
7|
8|---
9|/home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
10|The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
11|
12|  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
13|................                                                         [100%]
14|16 passed in 14.72s
15|---
16|Exit Code: 0
```

All 16 lines' content bytes (UTF-8, excluding LF) sum to **1,240 B** (plus 16 LF = 1,256 B). L7 and
L11 are empty; L8 and L15 are the `---` delimiter; L12 has a 2-space indent; all other lines are at
column 0. The file is pure ASCII. **Note:** L3 contains a hostname string; it is quoted here verbatim
as evidence text only — no connection, command or operation was performed against any host.

The file is the criterion-7 **opt-out leg** evidence (native Rust path disabled with
`MEMDIO_USE_RUST=0`, but `MEMDIO_PARITY_REQUIRE=1`): L1 the exact pytest command over
`test_codec_parity_matrix.py` and `test_codec_determinism.py`; L2 Python 3.11.2 / pytest 9.2.0; L3–L5
host, UTC `Thu Dec 17 06:51:07 UTC 2026`, HEAD `64fae9b`; L6 the snapshot manifest SHA-256
`dbaf5a1d…cd91`; L7–L8 blank and `---`; L9–L12 a pytest-asyncio `PytestDeprecationWarning`
(`asyncio_default_fixture_loop_scope` unset) with its two-space-indented `warnings.warn(...)` line;
L13 the progress line ending `[100%]`; L14 `16 passed in 14.72s`; L15 `---`; L16 `Exit Code: 0`.

## Byte-exact verification

A programmatic diff of all 16 quoted lines against the source `splitlines()` confirms **L1–L16 are
byte-exact**, including the full command line (L1), the 40-hex manifest digest (L6), the empty lines
(L7/L11), the `---` delimiters (L8/L15), the 429-byte warning paragraph (L10), the two-space indent
on L12, the 16-dot progress line (L13), the exact `16 passed in 14.72s` timing (L14) and `Exit Code: 0`
(L16). Line count confirmed two ways: `wc -l` = 16 and `splitlines()` = 16. The whole file is quoted;
no lines omitted.

## Consistency with existing reports

- Identity (1,256 B / 16 lines / SHA `7cf06505…ca58` / MD5 `03b86dec…b410ce` / blob `55287bf8` /
  `dfdef82` / mtime 2026-12-17T06:51:55Z) matches `review-work-p5-c7-evidence-sha-check-s26.md:8`,
  `review-work-p5-c7-files-s26.md:9`, `review-work-p5-c7-optout-claims-check-s26.md:13`, and the
  companion whole-file reports `work-p5-c7-l1-16-bg-s26.md` / `-bw-s26.md` (and footer report
  `work-p5-c7-footer-j-s26.md`).
- Quoted content matches prior line-level quotes: the exact command at L1 and the `16 passed in
  14.72s` / `Exit Code: 0` result at L14/L16 (C7 opt-out leg evidence). No conflicting quote found.
- Context note: criterion 7 is the native opt-out leg (`MEMDIO_USE_RUST=0` with
  `MEMDIO_PARITY_REQUIRE=1`, 16 passed / exit 0), distinct from C7's other variants. This report
  merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

All 16 lines of `phase5-results/c7-optout-leg-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 16 lines / 1,256 B / SHA-256 `7cf06505…ca58` (MD5 `03b86dec…b410ce`) / blob
`55287bf8…00d3`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:51:55Z. This was a read-only quote
and identity check — no test, build, benchmark, network call or host operation, and no file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-l1-16-bw-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
