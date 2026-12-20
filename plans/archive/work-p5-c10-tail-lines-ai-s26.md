# WORK — Last 5 lines verbatim and line count of c10-no-pymc-grep.txt (s26-AI)

**Task:** record the last 5 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim and its line
count.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:43:24Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c10-no-pymc-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **447 B** (`stat` = `wc -c`) |
| SHA-256 | **`311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-16T18:45:20Z / `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 3 non-ASCII bytes, newline-terminated |

**Line count:** **9** — `wc -l` = 9 and Python `splitlines()` = 9 (all nine lines LF-terminated, so
both conventions agree). The last 5 lines are therefore **L5–L9**.

## Last 5 lines — verbatim (line number + `|` prefix added only for display)

```
5|UTC timestamp: 2026-12-16T18:45:09Z
6|
7|Exit code: 0 (expected: inverted grep found no matches)
8|Output:
9|    (no output — empty match set)
```

**Byte counts (content, excluding LF):** L5 35 B, L6 0 B (blank), L7 55 B, L8 7 B, L9 35 B — sum
132 B. L9 has a 4-space indent and one em dash (U+2014, in "no output — empty match set"), the
source of the file's 3 non-ASCII bytes overall. L7 records `Exit code: 0`, the **negated** grep exit:
the inverted pipeline found no matches (raw grep exit 1 → negated exit 0), which is the expected
result for C10. L5's UTC timestamp (18:45:09Z) differs from the file mtime (18:45:20Z) because the
header records the run capture time.

## Byte-exact verification

A programmatic diff of the quoted lines against the source `splitlines()` confirms **L5–L9 are
byte-exact**, including the blank L6, the parenthetical on L7, and L9's 4-space indent plus em dash.
Line count confirmed two ways: `wc -l` = 9 and `splitlines()` = 9 (agreement, since the file is
newline-terminated).

## Consistency with existing reports

The identity (447 B / 9 lines / SHA-256 `311b2b00…07a4c` / blob `d86eb47` / commit `dfdef82` / mtime
18:45:20Z) matches `work-p5-c10-approval-status-s26.md:30,32`,
`work-p5-c10-approval-status-check-s26.md:32`, `review-work-p5-c10-header-check-s26.md:9`,
`review-work-p5-c10-c15-verify-s26.md:19`, `work-p5-c10-header-lines-s26.md:9`,
`work-p5-c10-evidence-lines-f-s26.md:42`, and `work-p5-c10-header-facts-s26.md:9`. The last-five-line
text matches `work-p5-c10-approval-status-s26.md:67–71` exactly (L5 UTC stamp, L6 blank, L7 exit 0,
L8 `Output:`, L9 indented `(no output — empty match set)`). No conflicting quote found. No
discrepancy.

## Verdict

The last 5 lines (L5–L9) of `phase5-results/c10-no-pymc-grep.txt` are quoted verbatim above (132 B of
content) and verified byte-exact. Line count: **9** (`wc -l` = `splitlines()`; newline-terminated).
File identity: 447 B / SHA-256 `311b2b00…07a4c`, tracked-clean at `dfdef82`, mtime
2026-12-16T18:45:20Z. This was a read-only quote and identity check — no test, build, benchmark or
file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-tail-lines-ai-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
