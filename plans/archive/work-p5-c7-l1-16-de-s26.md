# WORK — all 16 lines verbatim of c7-optout-leg-s24.txt (s26-DE)

**Task:** quote all 16 lines (the whole file) of `phase5-results/c7-optout-leg-s24.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no pytest, build,
benchmark or network run (the pytest command and output quoted below are evidence text, not checks
executed here).

**Capture:** 2026-12-17T20:55:06Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). This whole file has not been quoted verbatim in an
earlier task (only its claims/exit status were reviewed); the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c7-optout-leg-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,256 B** (= 1,240 B of line content + 16 LF) |
| Lines | **16 lines** (`wc -l` = 16 = `splitlines()` = newline count; newline-terminated) |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git blob / commit / mtime / mode | `55287bf8dd8214417537a61932ecf391abeb00d3` / `dfdef82` / 2026-12-17T06:51:55Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, **0 non-ASCII bytes** — the whole file is pure ASCII |
| Copies | 2 byte-identical copies: the live file plus one snapshot-tree copy (`source-snapshot-final-s24`) |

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

All 16 lines' content bytes (UTF-8, excluding LF) sum to **1,240 B**; with the 16 line-feed bytes the
file is 1,256 B. L7 and L11 are empty lines; L12 has 2 leading spaces; every other line is at column
0. The `|` prefixes are display-only additions.

The file is the C7 opt-out-leg (`MEMDIO_USE_RUST=0`) codec-parity/determinism evidence: L1 the exact
pytest command with both `MEMDIO_PARITY_REQUIRE=1` and `MEMDIO_USE_RUST=0`; L2 Python 3.11.2 / pytest
9.2.0 versions; L3 the host `a7yr9xquq7` and uname string (containing `Fri Sep 4` with a **single**
space here — unlike the double space in several other evidence files — quoted verbatim as evidence
text only; no connection, command or operation was performed against any host); L4 UTC
`Thu Dec 17 06:51:07 UTC 2026`; L5 `HEAD: 64fae9b`; L6 the snapshot manifest SHA-256
`dbaf5a1d…5cd91`; L7 empty; L8 the `---` banner; L9–L10 the pytest-asyncio `PytestDeprecationWarning`
(L10 is the full 429-byte explanatory line); L11 empty; L12 the 2-space-indented `warnings.warn(...)`
line; L13 the 16-dot `[100%]` progress line; L14 `16 passed in 14.72s`; L15 the closing `---` banner;
L16 `Exit Code: 0`.

## Byte-exact verification

A programmatic diff of all 16 quoted lines against the source `splitlines()` confirms **L1–L16 are
byte-exact**, including the exact command (L1, with both env assignments), the host/uname line (L3),
the full 64-hex manifest SHA-256 (L6), the full 429-byte warning line (L10), the 2-space indent on L12,
the 16-dot progress line (L13), the `16 passed in 14.72s` result (L14) and the `Exit Code: 0` line
(L16). Line count confirmed three ways: `wc -l` = 16, newline count = 16 and `splitlines()` = 16
(newline-terminated). Content = 1,240 B (whole file 1,256 B). Both copies are byte-identical.

## Consistency with existing reports

- Identity (1,256 B / 16 lines / SHA `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` / MD5 `03b86dec5a2c90996a7b9ac91bf410ce` / blob `55287bf8dd8214417537a61932ecf391abeb00d3` / `dfdef82` / mtime
  06:51:55Z) matches `review-work-p5-c7-evidence-lines-f-s26.md:26`,
  `review-work-p5-c7-evidence-sha-check-s26.md:8`, `review-work-p5-c7-files-s26.md:9`,
  `review-work-p5-c7-final-approval-s26.md:9`, `review-work-p5-c7-optout-claims-check-s26.md:13`,
  `review-work-p5-c7-optout-claims-s26.md:19`, `review-work-p5-c7-status-fix2-s25.md:14`,
  `review-work-p5-c7-status-live-s26.md:9`, `review-work-p5-c7-status-s25.md:19`, and
  `review-work-p5-evidence-hash-inventory-s26.md:11`.
- Quoted content matches prior line-level facts in those reviews: L1 command, L5 `HEAD: 64fae9b`,
  L13 16 dots `[100%]`, L14 `16 passed in 14.72s`, L16 `Exit Code: 0`. No conflicting quote found.
- Context note: C7 opt-out leg (`MEMDIO_USE_RUST=0`) is 16 passed / exit 0; this report merely quotes
  lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

All 16 lines of `phase5-results/c7-optout-leg-s24.txt` are quoted verbatim above and verified
byte-exact (1,240 B content / 1,256 B file). Source file: 16 lines / 1,256 B / SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`
(MD5 `03b86dec5a2c90996a7b9ac91bf410ce`) / blob `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:51:55Z.
This was a read-only quote and identity check — no pytest, build, benchmark, network call or host
operation, and no file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-l1-16-de-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
