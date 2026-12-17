# Review — P5 C16 manual review sync, s24

**Verdict: CHANGES_REQUESTED.** The work file itself was reviewed; its sync table misattributes statements and recommends an unauthorized, unselected exception as mandatory.

## Required changes

1. **Rebuild the D1–D5 comparison with accurate source citations and review status** (`plans/work-p5-c16-manual-sync-s24.md:5–20`). Include a D2 row. The cited crosscheck line numbers are incorrect (e.g. :374–387 is the proposed E6 mitigation, not the listed D1/D4/D5 quotations). The manual review explicitly calls D3 behavior-equivalent and D5 not a deviation (`work-p5-c16-manual-review-s24.md:29–31`), contrary to several attributed claims. Distinguish the old primary review's D1/D4 retractions from the disposition fix's residual validation; do not call consistent open/documentation statements a conflict merely because wording differs. Identify the independent crosscheck review as CHANGES_REQUESTED, including its D3 control-flow, D5 scope and H8 caveats.
2. **Correct D3 versus D3-ECC and D5** (`:9–10,17–19,24–25`). The disposition fix separates D3's unproven corrupt-partial-block path from D3-ECC's observed clean-codeword difference on the installed pair, with source-matched rebuild still needed. D5 is not unanimously classified as outside C16: the disposition and options keep export scope and equivalence open, and cite test definitions rather than a run. Explain these conflicts and caveats and retain C16 PENDING/BLOCKED without claiming a missing exception is the sole blocker.
3. **Remove the prescribed E6 approval and destructive rewrite** (`:20,27–33`). The E6-only route is from the independently rejected crosscheck, not the cited disposition row. Preserve distinct possible corrective fix, reviewed no-divergence finding and separately user-approved exception routes; do not prefill an approval or direct a decision/ledger edit. Preserve the truncated primary review as evidence and reference the approved companion completion plan, with any write subject to separate authorization. State precise conditional verification gates rather than a generic rerun after entry.

## Verified

The source primary review ends mid-D5; the disposition fix and neutral options keep C16 blocked and D5 unresolved. The crosscheck review rejects pre-authorizing an exception and distinguishes unproven D3 effects from observed outcomes. Read-only review: no source/evidence edits, Git mutation, test or benchmark.
