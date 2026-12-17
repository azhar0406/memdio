# Review — P5 open-review triage fix (s24)

**Verdict: CHANGES_REQUESTED.** The recount and mapping are not yet a complete/current, actionable triage.

## Verified

- The census has 76 unique rows: 29 APPROVED, 46 CHANGES_REQUESTED, 1 BLOCKED; the displayed 29/47 totals agree with those rows.
- It includes the omitted C14 recheck and avoids duplicating C3. The four cited work files do exist.
- The action map has 47 rows, matching the not-approved census entries, but several entries are incomplete or misclassified.

## Required changes

1. Add exact UTC capture time and define the census scope. It says “All P5 Reviews” but currently `plans/` has 89 `review-p5-*.md` files; 13 are absent from its 76-row census (some postdate the report). Refresh the count or clearly bound it to a capture instant and separate BLOCKED from CHANGES_REQUESTED.
2. Replace literal `...` truncations and “Review findings need manual extraction” placeholders with each review's complete required changes. In particular, the C10/C11 status review's corrections are mislabeled as still outstanding despite its approved fix/review; trace that lifecycle correctly. Other rows must retain all numbered findings, not summaries that omit obligations.
3. Correct the Action Map's “Current Fix Mapping.” It frequently points only to the reviewed original work file, not a subsequent fix, and does not establish whether a later review covers that fix. For each item distinguish original work, actual follow-up fix, subsequent review/verdict, and any remaining action. Do not mark closure by filename alone. Recheck the specifically required stable-snapshot, C1 snapshot, C16 crosscheck, and commit-staging examples against their full review findings.
4. Provide a lifecycle summary that identifies genuinely unresolved actions, pending re-reviews, blocked items, and resolved/superseded history without implying every historical non-approved verdict is currently open.

Read-only review; no source files or evidence were changed and no tests/benchmarks were run.
