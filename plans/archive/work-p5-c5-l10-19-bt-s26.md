# WORK — L10–19 verbatim of c5-codec-determinism-s24.txt (s26-BT)

**Task:** quote lines 10–19 verbatim of `phase5-results/c5-codec-determinism-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:30:55Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c5-codec-determinism-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **858 B** |
| Lines | **19 lines** (`wc -l` = 19 = `splitlines()`; newline-terminated) — L10–19 is the 10-line tail, ending at the final line |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** |
| MD5 | `4b1b60b2f0515390b8c22dfe2790d6cd` |
| Git blob / commit / mtime / mode | `45398588c2b640dcca17b6580545776a5cc0b0b8` / `dfdef82` / 2026-12-17T06:50:58Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | 2 byte-identical copies: the live file and `source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` |

## L10–19 — verbatim (line number + `|` prefix added only for display)

```
10|python_version=Python 3.11.2
11|pytest_version=pytest 9.2.0
12|python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36
13|
14|--- full pytest output ---
15|....                                                                     [100%]
16|4 passed in 2.42s
17|--- end pytest output ---
18|exit_code=0
19|skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

L10–19 content bytes (UTF-8, excluding LF) sum to **331 B**. All 10 lines are at column 0 (no
leading indent) with no trailing whitespace; L13 is empty. L15 is the fixed-width pytest progress
line (`....` followed by wide space padding then `[100%]`); L19 is the final line of the file.

The slice is the tail of the C5 codec-determinism evidence: L10–L12 the tool/platform metadata
(`python_version=Python 3.11.2`, `pytest_version=pytest 9.2.0`,
`python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36`); L13 blank; L14–L17 the delimited
pytest output block (`--- full pytest output ---`, the `....  [100%]` progress line,
`4 passed in 2.42s`, `--- end pytest output ---`); L18 `exit_code=0`; L19 the skip/failure check
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`. This is the **historical** s24 evidence
(4 passed / exit 0 at the older `64fae9b`), distinct from the later rerun.

## Byte-exact verification

A programmatic diff of the 10 quoted lines against the source `splitlines()` confirms **L10–L19 are
byte-exact**, including the `key=value` metadata (L10–L12), the empty L13, the wide space padding on
the progress line (L15), the exact `4 passed in 2.42s` timing, the delimiters (L14/L17), `exit_code=0`
(L18) and the full PASS summary (L19). Line count confirmed two ways: `wc -l` = 19 and `splitlines()`
= 19. L19 is the last line; no lines beyond it.

## Consistency with existing reports

- Identity (858 B / 19 lines / SHA `9e2b1353…7a41` / MD5 `4b1b60b2…d6cd` / blob `45398588` /
  `dfdef82` / mtime 06:50:58Z) matches `review-work-p5-c5-approval-status-s26.md:14`,
  `review-work-p5-c5-determinism-facts-s26.md:7`, `review-work-p5-c5-evidence-facts-check-s26.md:8`,
  `review-work-p5-c5-evidence-facts-s26.md:9`, `review-work-p5-c5-latest-facts-s26.md:11`,
  `review-work-p5-c5-review-status-check-s26.md:9`, `work-p5-c5-approval-status-check-s26.md:15,63`,
  `work-p5-c5-approval-status-s26.md:21`, and `work-p5-c5-determinism-facts-s26.md:73`.
- Quoted content matches prior line-level quotes in the companion L10–19 reports
  `work-p5-c5-l10-19-bg-s26.md`, `-bi-s26.md`, `-bl-s26.md`, `-bm-s26.md`, `-bo-s26.md`, `-bp-s26.md`,
  `-bs-s26.md`, the final-line report `work-p5-c5-l19-bd-s26.md`, and the whole-file reports
  `work-p5-c5-l1-19-bj-s26.md` / `-bq-s26.md`. No conflicting quote found.
- Context note: `review-work-p5-c5-review-status-check-s26.md:9` observes that this s24 evidence has
  `4 passed in 2.42s` and **no warning line** (a later s25 report's "(also present in the s24 evidence
  run window)" note was corrected). This report merely quotes lines; it makes no criterion-status
  claim.

No discrepancy found.

## Verdict

L10–19 of `phase5-results/c5-codec-determinism-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 19 lines / 858 B / SHA-256 `9e2b1353…7a41` (MD5 `4b1b60b2…d6cd`) / blob
`45398588…00b8`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:50:58Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-l10-19-bt-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
