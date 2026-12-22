# REVIEW - work-p5-c5-l1-19-facts-ba-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** `phase5-results/c5-codec-determinism-s24.txt` = 858 B / 19 lines, sha256 `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`, HEAD blob `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked-clean, pure ASCII. Exact.
- **Raw verbatim block:** all 19 lines are byte-identical to live, including blank L13 and the padded L15 progress line. Exact.
- **Line readings:** L1 command, L13 blank, L14-L17 pytest block, L18 exit_code=0, L19 PASS line all describe the live lines. Exact.

## Required changes
1. **The status claim is wrong.** The report says plain `git status --porcelain` shows only ` M memdio-issues.md` and ` M status.md`. Live, plain porcelain lists 3,790 entries: those two tracked modifications **plus 3,788 untracked files** (concurrent-session `plans/*` reports etc.). Only `git status --porcelain --untracked-files=no` shows just the two. Correct the sentence or cite the tracked-only command.
2. **The L13 table row is malformed.** `| 13 | ``(blank) |` has an unclosed double-backtick span and no closing cell pipe. Write it as `| 13 | *(empty line)* |`.

## Why changes
The identity and the quote are exact, but one factual claim about the worktree state does not reproduce, and one table row is malformed markup.
