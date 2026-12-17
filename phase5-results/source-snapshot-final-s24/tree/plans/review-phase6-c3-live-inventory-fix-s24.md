# Review - Phase 6 C3 live inventory fix (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/phase6-c3-live-inventory-fix-s24.md` against the required changes in `plans/review-phase6-c3-live-inventory-s23.md` and the live tree. Read-only; no moves or git-mutating commands run.

## Required change 2 - candidate composition reconciled

- §2 step 8 now prints each composition bucket as a reproducible one-liner and, per §6 item 5, the top-level `review-*.md` count and the candidate `review-*` count are both the same figure. I re-ran the script: `review_top=189 review_cand=189` - equal, so the earlier 111-vs-110 discrepancy is resolved (it was exclusion-rule ordering, now shown explicitly).
- Note: the bucket counts overlap (`phase6-*` files also match the `phase[3-9]` pattern), so the buckets do not arithmetically sum to the candidate total. This is a labelling nuance in the one-liners, not a wrong headline count; the headline `top/candidates/live` come from `wc -l` on the lists and are exact.

## Required change 3 - blanket "archive-safe" removed

- §5 now calls the new records "unclassified candidates pending disposition" (L102) and states the planning aids must be classified live-or-archival before any move. The §94 blanket archive-safe assertion is gone. This matches C5's protection of s23 work/review products.

## Counts vs live tree

The document records one timestamped snapshot (330/318/137 untracked) and warns counts drift. My live re-run now shows `top=433 candidates=421 live=12 untracked=240`, i.e. further additions from concurrent agents - consistent with the document's explicit drift warning, not a defect. All 203 prep snapshot rows are still at top level (snapshot_missing=0, 203 of 203 still candidates).

## Control-chain protection (item 2)

§4 still lists the merge map, chunk precheck, user-gated items and stale-claims file as archive candidates needing disposition - the issue is kept open, not silently dropped.

## Minor (not blocking)

- The s23 review's item 1 concerns C3 manifest approval; the document correctly states no approved manifest exists and the 318/421-row set is not approved. Untracked entries (137 at capture, 240 now) cannot be `git mv`ed - correctly flagged in §7.
- The composition one-liners' overlap could be clarified (e.g. exclude `phase6-` from `other-stage`), but it does not affect the recorded headline counts.

## Conclusion

Both documented required changes (composition reproducibility, removal of the archive-safe assertion) are addressed and independently reproducible from the embedded script. Counts are a point-in-time snapshot with an explicit drift caveat, and the snapshot rows remain intact. Approved.
