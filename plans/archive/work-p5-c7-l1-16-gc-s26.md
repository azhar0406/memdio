# WORK — all 16 lines of c7-optout-leg-s24.txt verbatim (s26-GC)

**Task:** quote lines 1–16 (the whole file) verbatim of `phase5-results/c7-optout-leg-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test, build, benchmark
or network run (the pytest result lines quoted below are evidence text, not checks executed here).

**Capture:** 2026-12-17T22:19:07Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same whole file was quoted earlier as tasks
`-bg/-bu/-bw/-by/-cf/-cw/-cz/-db/-de/-dh/-dk/-dt/-ea/-ee/-eo/-fa/-ff/-fo`; the live source file is
unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c7-optout-leg-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,256 B** (whole file); content bytes excluding LFs = **1,240 B** |
| Lines | **16 lines** (`wc -l` = 16 = `splitlines()` = newline count; newline-terminated) — this task quotes the whole file |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| MD5 | `03b86dec5a2c90996a7b9ac91bf410ce` |
| Git blob / commit / mtime / mode | `55287bf8dd8214417537a61932ecf391abeb00d3` / `dfdef82` / 2026-12-17T06:51:55Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, **0 non-ASCII bytes** — pure ASCII; every line ends with a single LF |
| Copies / variants | 2 byte-identical copies: the live primary and one snapshot copy (`source-snapshot-final-s24/tree/phase5-results/…`); exactly one content variant exists (no near-name sibling, no s24-tree or nested copy), per `work-p5-c7-distinct-variants-v-s26.md` |

## L1–16 — verbatim (whole file; line number + `|` prefix added only for display)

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

L1–16 content bytes (UTF-8, excluding LF) sum to **1,240 B**. L7 and L11 are empty; L12 has 2
leading spaces; L8 and L15 are `---` thematic breaks; all other lines are at column 0. The `|`
prefixes are display-only additions. This file is pure ASCII.

The file is the C7 opt-out-leg evidence: L1 the pytest command with `MEMDIO_PARITY_REQUIRE=1
MEMDIO_USE_RUST=0` (the Python/opt-out leg) over `test_codec_parity_matrix.py` and
`test_codec_determinism.py`; L2–L6 the metadata (versions, host/uname, UTC, recorded HEAD `64fae9b`,
snapshot manifest sha256); L7 empty; L8 `---`; L9–L10 the pytest-asyncio `PytestDeprecationWarning`
about the unset `asyncio_default_fixture_loop_scope` (L10 is the full 429-byte explanatory line); L11
empty; L12 the 2-space-indented `warnings.warn(...)` line; L13 the 16-dot `[100%]` progress line; L14
`16 passed in 14.72s`; L15 `---`; and L16 `Exit Code: 0`. L3's host/uname string (including
`a7yr9xquq7` and `Fri Sep 4`) is quoted as recorded text only; no host, venv or test operation was
performed.

## Byte-exact verification

A programmatic diff of all 16 quoted lines against the source `splitlines()` confirms **L1–L16 are
byte-exact**, including the exact command (L1), the metadata (L2–L6), the `---` breaks (L8/L15), the
full 429-byte warning line (L10), the 2-space-indented `warnings.warn` (L12), the 16-dot progress line
(L13), `16 passed in 14.72s` (L14) and `Exit Code: 0` (L16). Empty lines L7/L11 and the L12 indentation
are preserved. Line count confirmed two ways: `wc -l` = 16 and `splitlines()` = 16 (newline-terminated).
Content = 1,240 B (pure ASCII). Both copies are byte-identical (whole file).

## Consistency with existing reports

- Identity (1,256 B / 16 lines / SHA `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` / MD5 `03b86dec5a2c90996a7b9ac91bf410ce` / blob `55287bf8dd8214417537a61932ecf391abeb00d3` / `dfdef82` /
  mtime 06:51:55Z) matches `review-work-p5-c7-evidence-lines-f-s26.md:26`,
  `review-work-p5-c7-evidence-sha-check-s26.md:8`, `review-work-p5-c7-files-s26.md:9`,
  `review-work-p5-c7-final-approval-s26.md:9`, `review-work-p5-c7-footer-j-s26.md:7`,
  `review-work-p5-c7-optout-claims-check-s26.md:13`, `review-work-p5-c7-optout-claims-s26.md:19`, and
  the earlier whole-file reports
  `work-p5-c7-l1-16-bg/bu/bw/by/cf/cw/cz/db/de/dh/dk/dt/ea/ee/eo/fa/ff/fo-s26.md`.
- Quoted content matches prior line-level quotes of this file in those companions (command, metadata,
  pytest-asyncio warning, 16 dots, `16 passed in 14.72s`, `Exit Code: 0`). No conflicting quote found.
- Variant note: `work-p5-c7-distinct-variants-v-s26.md` records exactly one content variant (this
  1,256 B file) with one snapshot copy; no near-name sibling or second variant exists. This report
  quotes only the named live file and makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–16 of `phase5-results/c7-optout-leg-s24.txt` are quoted verbatim above and verified byte-exact
(whole file, 16 lines / 1,256 B / 1,240 B content). Source file: 16 lines / 1,256 B / SHA-256
`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` (MD5 `03b86dec5a2c90996a7b9ac91bf410ce`) / blob `55287bf8dd8214417537a61932ecf391abeb00d3`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:51:55Z.
This was a read-only quote and identity check — no test, build, benchmark, network call or file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c7-l1-16-gc-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
