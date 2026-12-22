# Review — P5 C16 companion preservation check (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c16-preservation-check-s25.md` against the live tree at `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The original C16 file is tracked, clean, 15,496 B, SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, has 243 newline-terminated lines plus unterminated line 244, ends in `[`, and is byte-identical to the HEAD blob. The phase5-results scope is clean and no completion/companion-named file exists there. All six companion-related artifact hash/size/line-count rows and all seven full hashes cited in the s24 draft reproduce; the claimed tracking states are correct. The cited A–H and authorization/pin anchors resolve. The fix draft is untracked and no independent review of that fix draft exists.

## Required changes

1. **Correct the “every artifact” authorization claim** (plan §3 lines 63–66). The table includes the fix report, review of the superseded draft, and verification prep, but they do not each state the full specific gate (explicit authorized task naming the path, pre-write hash match, and post-write recheck). For example, the fix report says the write remains behind an authorization gate and C16 is pending, but does not state all three checks; the review only says the draft retains an authorization gate. Either narrow this sentence to identify which artifacts actually specify each prerequisite, or cite the exact locations and accurately describe the less-detailed artifacts. Do not claim every artifact carries the complete gate unless verified.

2. **Make the reproduction section cover the preservation-check verdict, not only the original file** (plan §1 lines 13–30). Its commands verify original-file hash/size/final bytes/HEAD equality and some status, but do not reproduce the companion artifact table, tracked/untracked classifications, seven-hash audit, A–H anchors, or the absence search that support §§3–5 and P6. Add read-only commands for those claims (including scoped search for completion/companion files) or label §1 narrowly as reproducing only P1–P5 and provide a separate reproducibility procedure for the remaining assertions. Ensure checks fail on mismatch rather than merely printing values.

## Verified command/evidence details

- The original-file shell and Python comparisons reproduce exactly; `git status --short phase5-results` and the original-file status are empty. The HEAD blob hash and live file hash match.
- Recomputed the sizes, line counts, and SHA-256 values for the six tabled artifacts; the seven full hashes embedded in the superseded draft each match their mapped live file, including the installed native `.so` (9,188,200 B).
- The draft fence and A–H headings/line anchors cited in the plan are present at the stated locations. The fix draft is DRAFT/PENDING/BLOCKED and says it supersedes the older draft; no review of the fix draft was found. The named companion/completion file search under `phase5-results` returns no files.
- Historical tool output and timestamps are not independently replayable now; this review verifies the live content and current status only. No tests, builds, probes, benchmarks, or Git mutations were performed.
