# Review — P6 C4 addendum target verification, s24

**Verdict: CHANGES_REQUESTED.** The three block bytes match, but a malformed full hash and incomplete/misassigned line references prevent use as a precise target map.

## Required changes

1. **Correct the prep digest and give exact source coordinates** (`plans/work-p6-c4-addendum-verify-s24.md:22–29,68–75`). Row 2 repeats `2373deb476` inside its hash and is not the actual 64-hex SHA-256. The correct digest for all three blocks is `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd`. Identify the actual fence-body ranges: checklist `plans/phase6-c4-execution-checklist-fix-s24.md:88–101`, prep `plans/phase6-c4-prep-s23.md:69–82`, and draft `plans/work-phase6-c4-addendum-draft-s23.md:71–84`. Explicitly identify the draft's §7 at lines 192–203 as execution gates, distinct from the addendum text in §2.
2. **Correct the L76/L86 file attribution and complete the requested map** (`:106–124,147–153`). `plans/stale-claims-recheck.md:76` is the D5 ACTIVE heading and `:86` is the stale corrected sentence; the latter asserts copies remain in an absent task directory. `plans/phase-plan.md:86` is a different D5 work-order step, and its line 76 is blank. Add both file-qualified references and their roles, retain the correct `phase-plan.md:57,59` insertion anchors, and remove the statement that L76 is not requested. State that the stale-claim file requires separately authorized disposition, not merely the addendum.
3. **Preserve the execution gate and fix cited reference details** (`:14–20,123–124,147–154`). The referenced review is APPROVED but it does not itself authorize insertion: draft §7 requires the recorded decisions, approved boundary and plan/ownership amendments first; the prep identifies a missing D5-specific authorization record. Say this verification validates bytes and present path absence only, not authority or the truth of the addendum's user-authorization claim. The cited checklist also has a broken §7 gate-evidence link at line 302 (`plans/phase6-c4-addendum-draft-s23.md` lacks `work-`); identify the live path rather than silently passing it. The cited review's hash section is at lines 41–45, and its closing verification note starts at line 64, not 65.

## Verified

Raw UTF-8 extraction gives 14 lines, 1,360 bytes and the identical hash above in all three sources; `phase-plan.md:55,57,59,63,86` and ops-docs lines 101/126 reproduce. The three named root files and task directory are absent in this checkout. No source/evidence edits, Git mutations, tests or benchmarks were performed.
