# REVIEW - work-p5-c5-l1-9-bb-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** `phase5-results/c5-codec-determinism-s24.txt` = 858 B / 19 lines, sha256 `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`, HEAD blob `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked-clean, pure ASCII. Exact.
- **L1-9 quote:** both the numbered table rows and the raw block are byte-identical to live. Exact.
- **Size/line/hash confirmation table:** 19 / 858 / `9e2b1353...7a41`. Exact.

## Required changes
1. **The status claim is wrong.** The report says plain `git status --porcelain` shows only ` M memdio-issues.md` and ` M status.md`. Live, plain porcelain lists 3,849 entries: those two tracked modifications **plus 3,847 untracked files** (concurrent-session `plans/*` reports etc.). Only `git status --porcelain --untracked-files=no` shows just the two. Correct the sentence or cite the tracked-only command.
2. **The L7 note misattributes content.** It says "Line 7 - the snapshot manifest path and its recorded sha256". Live, L6 is `snapshot_manifest=...` (the path) and L7 is only `snapshot_manifest_sha256=...`. Split the note into L6 (path) and L7 (sha256).

## Why changes
The identity and the quote are exact, but one worktree-state claim does not reproduce and one line-number note is off by one.
