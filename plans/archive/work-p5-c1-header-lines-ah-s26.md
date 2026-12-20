# WORK — First 5 lines verbatim and line count of c1-goldens-check.txt (s26-AH)

**Task:** record the first 5 lines of `phase5-results/c1-goldens-check.txt` verbatim and its line
count.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines` and
UTF-8 byte counts). No source, test, evidence, plan, decision or review file was edited; no
Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T16:38:54Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | **3,003 B** / **51 lines** (`wc -l` = 51 = `splitlines()`; newline-terminated) |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T03:27:59Z / `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 17 non-ASCII bytes |

This is the **historical 03:23Z dirty-worktree run** artifact (superseded by
`c1-goldens-check-final-s24.txt`), but it is the file named in the task and still present/tracked.

## First 5 lines — verbatim (line number + `|` prefix added only for display)

```
1|================================================================================
2|CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
3|Evidence file : phase5-results/c1-goldens-check.txt
4|Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
```

**Byte counts (content, excluding LF):** L1 80 B, L2 48 B, L3 51 B, L4 77 B, L5 75 B — sum 331 B.
Non-ASCII characters in the quoted block: L2 has an em dash (U+2014, in "CRITERION 1 — GOLDEN")
and L5 has an en dash (U+2013, in "03:23:47Z (start) – 03:23:59Z (end)"); each is 3 UTF-8 bytes.
L1 is 80 `=` characters; the field labels on L3–L5 are space-padded (`Evidence file :`, `Host OS
      :`, `UTC timestamp :`).

## Byte-exact verification

A programmatic diff of the quoted lines against the source `splitlines()` confirms **L1–L5 are
byte-exact**, including the em dash, the en dash, the 80 `=` characters, and the exact spacing in the
field labels. Line count confirmed two ways: `wc -l` = 51 and Python `splitlines()` = 51 (the file
is newline-terminated, so the counts agree).

## Consistency with existing reports

The identity (3,003 B / 51 lines / SHA-256 `68f5344e…b739` / blob `4dea9ae` / mtime 03:27:59Z) matches
`work-p5-c1-approval-status-s26.md:11,62`, `work-p5-c1-latest-facts-s26.md:34,69`,
`work-p5-c1-latest-facts-check-s26.md:13`, `work-p5-c1-manifest-diff-ab-s26.md:22,28,30`,
`work-p5-c1-manifest-entries-u-s26.md:29,30,40,42`, and the s26 header memory note
`8ecf18b2-…` (3,003 B). No prior report quotes the first five lines verbatim, so there is no
conflicting header text. No discrepancy found.

## Verdict

The first 5 lines of `phase5-results/c1-goldens-check.txt` are quoted verbatim above (331 B of
content) and verified byte-exact. Line count: **51** (`wc -l` = `splitlines()`; newline-terminated).
File identity: 3,003 B / SHA-256 `68f5344e…b739`, tracked-clean at `dfdef82`, mtime
2026-12-17T03:27:59Z. This was a read-only quote and identity check — no test, build, benchmark or
file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-header-lines-ah-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
