# Review — Phase 6 C2 Q2 memdio-issues options fix, session 24

**Verdict: CHANGES_REQUESTED.** The tracked-file correction and scoped historical counts are useful, but the revision ends after §1 and does not deliver the promised CRC analysis or options decision.

## Required changes

1. **Complete the missing sections and options** (`plans/phase6-c2-q2-memdio-issues-options-fix-s24.md:9–13,40`). The review-change map points to §§2, 3 and 5, but the file ends at §1. Cite `plans/phase6-c2-disposition-analysis-s23.md:99–130` and its s24 fix; describe the single 376-byte entry, the unreproduced CRC mismatch and open future store-integrity follow-up. Present both keep-root and archive options with consequences and ground the keep-root recommendation in the live-tracker content. Distinguish a recommendation from a user ruling: Q2 is an outstanding user decision in the execution plan, not authorization to execute a move.
2. **Separate reference counts from required update cost** (`:25–40`). A grep match is not necessarily a link or an actionable stale reference. The cited s23 analysis distinguishes historical prose from active documents and reports zero tracked Markdown link targets. Classify and enumerate active references needing changes under an explicitly chosen move, preserve historical records, and distinguish the impact from C2's allowed edit scope and any separately owned work. Do not claim that all 15 files / 37 lines require updates, or that this single count is the only valid basis for a decision. Label the 37-line result as a capture-time tracked working-tree measurement, not a HEAD-tree count; live `git grep` now finds 15 files / 38 lines, illustrating drift. Provide reproducible exact counting commands, including the self-file exclusion, and record the capture time for the working-tree measurement.

## Verified

`memdio-issues.md` is tracked, clean and 376 bytes; its entry flags a non-blocking future integrity check. The s23 reference audit records 15 tracked files / 35 lines; the live grep finds 15 / 38 and no tracked Markdown link targets. No source edits, Git mutations or benchmarks were performed.
