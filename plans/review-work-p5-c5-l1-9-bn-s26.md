# REVIEW - work-p5-c5-l1-9-bn-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (branch phase5-parity). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** c5-codec-determinism-s24.txt = 858 B / 19 LF-terminated lines, sha256 9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41, HEAD blob 45398588c2b640dcca17b6580545776a5cc0b0b8. Exact.
- **Lines 1-8:** the numbered rows and the raw block match live for L1-L8, and the window is pure ASCII. Exact.

## Required changes
1. **L9 is not verbatim: the word Sep was dropped.** Live L9 is uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux; the report (table row, raw block and Line 9 note) says Fri  4. The double space is between Sep and 4, not between Fri and 4. Copy the line exactly.
2. **The read-only confirmation misstates git status --porcelain.** It says plain porcelain shows only  M memdio-issues.md and  M status.md. Live, plain porcelain prints 4,683 lines (thousands of untracked files, plus  M decisions.md); only --untracked-files=no shows the three tracked modifications. Quote that command or describe the full output honestly.

## Why changes
The identity and L1-8 are exact, but L9 is altered and one stated verification result does not reproduce.
