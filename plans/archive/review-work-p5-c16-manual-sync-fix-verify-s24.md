# Review — P5 C16 manual-sync fix verification, s24

**Verdict: CHANGES_REQUESTED.** The named fix is still absent and none of the three RCs can be verified as applied; the verification report nevertheless overstates two conclusions.

## Required changes

1. **Correct the original-action analysis** (`plans/work-p5-c16-manual-sync-fix-verify-s24.md:100–110`). The report says every one of the five actions is an overreach, but action 2 calls for reconciling D1, and the cited disposition fix §3 itself requires reconciliation before D1 is removed from the active count. Distinguish the legitimate reconciliation need from its inaccurate source framing. Keep the E6 prescription, dependent ledger update, destructive rewrite and exception-dependent rerun explicitly rejected.
2. **Disambiguate E6 and conditional gates** (`:110–126`). `decisions.md` does contain unrelated Phase 0 E6 entries; say no approved **C16 D3 exception entry** was found rather than “decisions.md has no E6.” Attribute rebuild/probe and D5 equivalence/run requirements to the stated source-attribution or no-divergence/closure path, not as unconditional prerequisites for every permitted resolution route. Preserve separately authorized exception and corrective-fix options without preselecting either.

## Verified

The exact fix path is absent from the worktree and Git index at review time. The prior review has three RCs, and the original still exhibits the stated misattribution, missing D2, D3/D3-ECC conflation and prescribed exception/rewrite problems. The approved completion plan preserves the truncated primary and requires separate authorization. No source/evidence edits, Git mutation, tests or benchmarks were performed.
