# WORK — All 9 lines verbatim + sha of c10-no-pymc-grep.txt (s26-BD)

**Task:** quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim, with SHA-256.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:35:26Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c10-no-pymc-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **447 B** |
| Lines | **9 lines** (`wc -l` = 9 = `splitlines()`; newline-terminated) — L1–9 is the whole file |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** |
| MD5 | `51ae4e7121db859b887483d1f63163cc` |
| Git blob / commit / mtime / mode | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` / `dfdef82` / 2026-12-16T18:45:20Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 3 non-ASCII bytes (U+2014 em dash on L9) |

## All 9 lines — verbatim (line number + `|` prefix added only for display)

```
1|Exact command (run from /home/node/work/memdio):
2|    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
3|Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4|Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp: 2026-12-16T18:45:09Z
6|
7|Exit code: 0 (expected: inverted grep found no matches)
8|Output:
9|    (no output — empty match set)
```

Byte counts (UTF-8, excluding LF): L1 48, L2 105 (4-space indent), L3 83, L4 70, L5 35, L6 0
(blank), L7 55, L8 7, L9 35 (4-space indent, 3-byte em dash) — **sum 438 B**; + 9 LF = 447 B = the
file size.

The file is the complete criterion-10 evidence artifact: L1–L5 the exact command and header (command
with 4-space indent, GNU grep 3.8 / bash 5.2.15, Debian 12 host, UTC `2026-12-16T18:45:09Z`), L6
blank, L7–L9 the exit marker (`Exit code: 0 (expected: inverted grep found no matches)`), `Output:`,
and the indented `(no output — empty match set)`. The inverted grep (raw `_PyMC` matches in
`PARITY.md` filtered out by `grep -v DSP`) found no matches, so exit 0 is the expected result.

## Byte-exact verification

A programmatic diff of the 9 quoted lines against the source `splitlines()` confirms **L1–L9 are
byte-exact**, including L2's 4-space indentation of the negated grep command, L6's blank line, L7's
parenthetical, L8 `Output:`, and L9's 4-space-indented `(no output — empty match set)` with the
single U+2014 em dash. Line count confirmed two ways: `wc -l` = 9 and `splitlines()` = 9
(newline-terminated, so both agree). Content bytes (438) + 9 LF = 447 B, matching `stat`.

## Consistency with existing reports

- Identity (447 B / 9 lines / SHA `311b2b00…07a4c` / blob `d86eb47` / `dfdef82` / mtime
  2026-12-16T18:45:20Z) matches `review-p5-c10-c11-status-recheck-s24.md:12`,
  `review-work-p5-c10-c15-status-s25.md:52`, `review-work-p5-c10-c15-verify-s26.md:19`,
  `review-work-p5-c10-claims-s26.md:8`, `review-work-p5-c10-exit-facts-s26.md:22`,
  `review-work-p5-c10-header-check-s26.md:9`, `review-work-p5-c10-header-verify-s26.md:8`,
  `review-work-p5-c10-lastline-verify-fix-s26.md:12`,
  `work-p5-c10-approval-status-check-s26.md:32`, `work-p5-c10-approval-status-s26.md:30`,
  `work-p5-c10-c11-status-recheck-fix-s24.md:69`, and `work-p5-c10-c11-status-recheck-s24.md:45`.
- Quoted content matches the prior full 9-line quote in `work-p5-c10-l1-9-facts-az-s26.md`
  (byte-for-byte) and the exit/header quotes in the reviews (L7 `Exit code: 0 (expected: inverted
  grep found no matches)`, L8 `Output:`, L9 `(no output — empty match set)` with a single U+2014).
  No conflicting quote found.
- Context note: the raw `_PyMC` grep emits exactly two DSP-only `PARITY.md` matches (lines 20, 46);
  the filtered command emits nothing and exits 0 (`review-work-p5-c10-c15-verify-s26.md:19`; C10
  criterion citation `phase5-exit-criteria.md:14`). This report merely quotes lines; it makes no
  criterion-status claim.

No discrepancy found.

## Verdict

All 9 lines of `phase5-results/c10-no-pymc-grep.txt` are quoted verbatim above and verified
byte-exact. Source file: 9 lines / 447 B / SHA-256 `311b2b00…07a4c` (MD5 `51ae4e71…63cc`) / blob
`d86eb476…9fd`, tracked-clean at `dfdef82`, mtime 2026-12-16T18:45:20Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-l1-9-bd-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
