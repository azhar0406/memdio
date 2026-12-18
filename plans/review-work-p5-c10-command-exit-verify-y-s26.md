# REVIEW — work-p5-c10-command-exit-verify-y-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **File identity:** 447 B / 9 lines, sha256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, md5 `51ae4e7121db859b887483d1f63163cc`, mode 644, mtime 2026-12-16T18:45:20Z / birth 18:20:02Z, tracked-clean at `dfdef82`; LF only, 0 tabs, em dash at offset 15 of :9. Exact.
- **Command L2:** 105 bytes (pure ASCII), 4-space indent, 101-byte body, 11 `shlex` tokens, 2 stages, 1 pipe, 1 `!`; the body is character-identical to the criterion-10 proof at `plans/phase5-exit-criteria.md:14` (`IDENTICAL: True`). Exact.
- **Exit L7:** 55 bytes, `Exit code: 0 (expected: inverted grep found no matches)`. Exact.
- **Byte accounting:** 48+105+83+70+35+0+55+7+35 = 438 + 9 LF = 447 = file size. Exact.
- **Live re-run (§5):** proof exit 0; filtered output 0 lines / 0 bytes; raw stage-1 exit 0 with exactly 2 matches (`PARITY.md:20`, `:46`), both DSP-labelled, 0 non-DSP; stage-2 exit 1; `PIPESTATUS` = `0 1`. Exact, including the wording nuance and the dash caveat.
- **Cross-checks (§7):** `work-p5-c10-exit-facts-s26.md:28-30,38` and `review-work-p5-c10-c15-verify-s26.md:19` say what is quoted; `INDEX.md:20,41,51,67` are indeed stale (the file is tracked and :3-:5 carry the header). Exact.

## Required changes
1. **Wrong character count in §4.** The report says `:9` is "35 bytes (34 characters; the em dash contributes 3 bytes)". Live, the line is **35 bytes / 33 characters** (`len(line.decode())` = 33). Correct 34 to 33.
2. **Parenthetical word count in §3.** The report says "Words in the parenthetical | 7". The parenthetical `(expected: inverted grep found no matches)` has **6** whitespace-separated tokens (and 6 words after stripping punctuation). Correct 7 to 6, or state the counting basis if a different one is intended.

## Why changes
Every identity value, byte count, pipeline fact and cross-reference reproduces, but two recorded counts do not - and counts are the deliverable of this task.
