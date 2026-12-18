# Review — P6 C2 Q5 line count (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Separate the reviewed Option B proposal from execution authorization (`plans/work-p6-c2-q5-line-count-s26.md:71–74,90–100`). The approved specification recommends B pending the user's Q5 decision; the draft records that the edit remains blocked (`plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md:178–201`). Make 358 conditional on that proposed edit and do not imply the insertion is authorized or ready to execute.
2. Correct the draft history (`:67–74`). The cited final draft is **fix3**, not fix4; the earlier approved s24 specification already specifies five added lines and 358. Cite actual evidence for any historical 357-line proposal, or present it only as a hypothetical alternate calculation rather than a superseded draft.
3. Correct the shift description (`:52–54`): original lines 18–19 stay in place; original line 20 and subsequent lines shift by five.

## Verified

The live README has 353 lines, 13,663 bytes, the reported SHA-256 and no `UNVERIFIED` occurrence. Applying the proposed four quoted lines plus a blank in memory yields 358 lines. No source or Git state was changed; no tests or benchmarks were run.
