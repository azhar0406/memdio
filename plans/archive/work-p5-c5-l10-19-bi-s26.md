# WORK — L10–19 verbatim of c5-codec-determinism-s24.txt (s26-BI)

**Task:** quote lines 10–19 verbatim of `phase5-results/c5-codec-determinism-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts). No source, test, evidence, plan, decision or review file was
edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:52:13Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c5-codec-determinism-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **858 B** |
| Lines | **19 lines** (`wc -l` = 19 = `splitlines()`; newline-terminated) — L10–19 is the tail half |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** |
| MD5 | `4b1b60b2f0515390b8c22dfe2790d6cd` |
| Git blob / commit / mtime / mode | `45398588c2b640dcca17b6580545776a5cc0b0b8` / `dfdef82` / 2026-12-17T06:50:58Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |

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

L10–19 content bytes (UTF-8, excluding LF) sum to **331 B**. Line details: L10–L12 `key=value`
version fields, L13 blank, L14 `--- full pytest output ---` fence, L15 the pytest progress line
(`....` + 69 spaces + `[100%]` — four dots, exact spacing preserved), L16 `4 passed in 2.42s`, L17
`--- end pytest output ---` fence, L18 `exit_code=0`, L19 `skip_or_failure_check=PASS (4 passed,
0 skipped, 0 failed)`.

The slice is the tail of the criterion-5 evidence: interpreter/tool versions (Python 3.11.2, pytest
9.2.0, Linux platform), then the fenced full pytest output (four passing tests, green), then the
machine-readable exit markers — exit 0, zero skipped/failed. L1–9 (not quoted here) are the command,
cwd, UTC window, HEAD, snapshot manifest and host header; see `work-p5-c5-evidence-command-lines-aw-s26.md`.

## Byte-exact verification

A programmatic diff of the 10 quoted lines against the source `splitlines()` confirms **L10–L19 are
byte-exact**, including L13's blank line, both `--- … pytest output ---` fences, L15's four-dot
progress line with its exact 69-space pad before `[100%]`, and L19's full parenthetical. Line count
confirmed two ways: `wc -l` = 19 and `splitlines()` = 19 (newline-terminated, so both agree).

## Consistency with existing reports

- Identity (858 B / 19 lines / SHA `9e2b1353…17a41` / blob `45398588` / `dfdef82` / mtime 06:50:58Z)
  matches `review-work-p5-c5-evidence-facts-s26.md:10`,
  `review-work-p5-c5-approval-status-s26.md:14`, `work-p5-c5-evidence-facts-s26.md:29`,
  `work-p5-c5-exit-check-s26.md:14-17,39`, `work-p5-c5-evidence-command-lines-aw-s26.md`, and
  `work-p5-c5-evidence-exit-lines-*` reports.
- Quoted content matches prior line-level quotes: L16 `4 passed in 2.42s`, L18 `exit_code=0`, L19
  `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`
  (`review-work-p5-c5-evidence-facts-s26.md:10`, `work-p5-c5-evidence-facts-check-s26.md:21`),
  and the full-file verbatim quote in `work-p5-c5-evidence-command-lines-aw-s26.md`. No conflicting
  quote found.
- Context note: this is the C5 determinism evidence — local-only, green (4 passed, exit 0). This
  report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L10–19 of `phase5-results/c5-codec-determinism-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 19 lines / 858 B / SHA-256 `9e2b1353…17a41` (MD5 `4b1b60b2…d6cd`) / blob
`45398588…b0b8`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:50:58Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-l10-19-bi-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
