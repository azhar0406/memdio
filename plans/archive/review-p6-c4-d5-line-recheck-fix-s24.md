# Review — Phase 6 C4 D5 line recheck fix, session 24

**Verdict: CHANGES_REQUESTED.** The four historical lines, hashes, policy excerpts and pre-insertion counts reproduce, but the post-insertion simulation and command transcript are not sufficiently precise.

## Required changes

1. **Correct and reproduce the post-insertion count** (`plans/work-p6-c4-d5-line-recheck-fix-s24.md:54–55,158–178`). The stated `sim [55,77,89,100]` is the shifted set of historical lines, not all whole-word D5 matches after insertion. The 14-line block itself adds D5 matches at 58, 59 and 60; an independent in-memory simulation produces all matches `[55,58,59,60,77,89,100]` and historical matches `[55,77,89,100]`. State the filtering explicitly, consistent with prep P5 excluding the quoted addendum, and supply the exact runnable simulation and exit status.
2. **Make the command transcript reproducible and narrow unsupported claims** (`:41–55,73–76,138–144`). Command 9 contains `(...)` rather than the actual five paths, and command 14 refers to a Python simulation that is not supplied. Provide exact executed commands for both and distinguish `grep` finding no exact `D5 supersession` marker from proving that no differently worded supersession exists. Current hashes and an older mtime alone do not prove unchanged bytes throughout the period since prep; use a recorded prep-time digest if available, or say the current bytes match the quoted prep facts and tracked HEAD at capture.

## Verified

Live `grep -nw` returns the four requested lines 55/63/75/86; substring grep adds only the two MD5 lines. Both policy lines, the three SHA-256 values, status record and current absence checks reproduce. The proposed insertion remains separately approval-gated. No source edits, Git mutations or benchmarks were performed.
