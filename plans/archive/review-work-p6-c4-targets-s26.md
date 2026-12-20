# Review — P6 C4 addendum targets (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Narrow the marker conclusion** (`plans/work-p6-c4-targets-s26.md:41–45,52,59`). A case-sensitive search for the literal `D5 supersession` establishes only that this exact string is absent from the target. It cannot rule out a differently worded D5-specific supersession marker or addendum. Replace the general absence claim with the literal observation, while retaining the existing whole-file superseded banner. The upstream fix's review flags the same issue (`plans/review-work-p6-c4-addendum-targets-fix-s26.md:7`).
2. **Bound or validate recursive counts** (`:34–43,53,70–72`). `grep | wc` masks grep errors because the pipeline reports `wc`'s exit status. Capture and check grep's status and stderr before asserting a complete recursive count, or label the historical figures as unverified pipeline outputs. Keep the counts time-scoped; they naturally change with concurrent files.

## Verified

Both target-file hashes, byte and line counts, cited lines, four whole-word D5 occurrences, policy quotations and exact marker absence reproduce. The two example files contain the cited marker. Current recursive counts have changed since capture. No source or Git state was changed; no tests, builds or benchmarks were run.
