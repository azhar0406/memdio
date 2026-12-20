# Review — P6 C4 consolidated fix, s24

**Verdict: CHANGES_REQUESTED.** The three requested corrections are substantially implemented, but the revised checklist retains conflicting review-history and validator-path instructions.

## Required changes

1. **Correct review history throughout** (`plans/work-p6-c4-consolidated-fix-s24.md:10–14,160`). The input table still says no standalone review of the intermediate fix was present, while §4 now correctly cites `plans/review-phase6-c4-execution-checklist-fix-s24.md` as APPROVED. Replace the stale table statement with the actual review and its limited scope; also make the rewrite-fix's own CHANGES_REQUESTED review explicit in the input/precedence section, so the recommended plan cannot be mistaken for an approved executable checklist.
2. **Choose one consistent validator acceptance path** (`:93,102–120,155`). Gate 4 still offers “correct or independently supplement” the embedded validator, while :120 and the final gate require a corrected validator and prohibit signing off using an unmodified one. State that the corrected, separately authorized and reviewed validator is the sole path, or fully specify and authorize the alternative independent-supplement path and reconcile all signoff language. Preserve the proposed non-C4/non-C5/C6 preparer, independent reviewer, fixture coverage, explicit paths and no-write-before-authorization requirements.

## Verified

The intermediate review is APPROVED; both subsequent rewrite reviews are CHANGES_REQUESTED. The link-remediation gate now correctly requires an approved independent owner/scope or authorized non-circular plan amendment, rather than attributing implementation authority to downstream read-only C6. The validator roles, test cases and authorization holds are substantially specified. No source, evidence or Git state was modified; no benchmark was run.
