# Review — P5/P6 s24 approved-review ledger fix

**Verdict: CHANGES_REQUESTED.** The omitted readiness review and several lineage cautions are corrected, but the refreshed census is internally inconsistent and the replacement ledger does not map its approvals.

## Required changes

1. **Reconcile and preserve the refreshed census** (`plans/work-p5-s24-approved-ledger-fix-s24.md:14–26,37–50,111–113`). The stated 155 total conflicts with its own 56 + 97 + 1 = 154, and 56 − 40 = 16, not 18 further approvals. The supplied command prints the current unfiltered tree, not the claimed 09:35:19Z census or its distribution; it also omits dates and mapping. At review, filtering current mtimes through 09:35:19Z yields 154, including 56 APPROVED, 97 changes and 1 BLOCKED; the earlier cutoff reproduces 113/40/72/1. Recompute and label the cutoff precisely as a current-mtime reconstruction or supply a saved capture and document differences, and provide runnable UTC filtering and counting. Do not equate an mtime filter with a captured immutable snapshot.
2. **Supply the complete content-verified approval mapping** (`:10–12,52–61`). This fix supersedes the original census, yet gives no mapped ledger for the 40 historical or 56 refreshed approvals; its command extracts only review filenames and verdicts. Include each review, reviewed artifact and relevant time, mapping by the review's content, and explicitly flag ambiguous/missing mappings rather than inferring them from names. Include added successor approvals and account for concurrent edits.
3. **Reconcile successor and supersession semantics** (`:70–75,83–98,103–109`). C6 fix2 explicitly supersedes the approved fix artifact; state that fact and distinguish replacement of the operative artifact from invalidating the historical review, alongside the unresolved review-verdict provenance conflict. The C1 fix2 row calls it historically "unreviewed" and currently has "none found" without establishing a content-based search; the prior review notes an approval by report. Verify and cite that report if available, or label the status unknown rather than infer no review from absent filenames. Qualify all successor statuses as of the refresh and give dated supporting sources.

## Verified

The readiness review is APPROVED and its mtime predates the original cutoff. C6 fix2 was approved at 08:59:55Z, C7 fix3 received CHANGES_REQUESTED at 09:17:50Z, and C6 fix2 cites a CHANGES_REQUESTED review whose current content says APPROVED. No source/evidence changes, Git mutations or benchmarks were performed.
