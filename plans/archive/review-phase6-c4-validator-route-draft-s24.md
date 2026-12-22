# Review — P6 C4 validator-owner route draft (s24)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the review-history census** (`plans/phase6-c4-validator-route-draft-s24.md:18–21`). Rewrite-fix2 is CHANGES_REQUESTED, but rewrite-fix3 is a later proposal with no located review, not itself CHANGES_REQUESTED. Identify each by artifact and review; absence of approval is not a negative verdict.

2. **Distinguish the validator's claimed contract from its actual behavior** (`:25–28`). The approved checklist states those exit semantics, but its embedded script uses `os.path.lexists` for P1/P2 and cannot reliably distinguish inaccessible parents from missing paths; only the two reads catch `OSError` (`plans/phase6-c4-execution-checklist-fix-s24.md:150–152,173–188`; `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md:47`). Do not describe access errors as reliably producing exit 2. Explicitly identify this and the other documented fail-open gaps as defects to correct and test before acceptance.

3. **Reconcile route and gate claims** (`:50–79,83–94`). The Route 2 paths are proposed, not authorized: the table's “2 authorized paths” contradicts its own no-write condition. A0 alone does not unblock Routes 1 or 2: explicit path/edit authorization, preparation and fixtures, independent review, acceptance and any necessary plan amendment/reapproval remain outstanding. Route 3 is a conditional alternative in the neutral options note, not “not recommended by the sources”; it requires fully specified supplemental checks, reconciliation and formal approval by the appropriate acceptance authority, not merely plan-owner scope approval. Update comparison and concluding gate statements accordingly.

4. **Make frozen evidence and test coverage executable** (`:43–48`). HEAD does not identify dirty working-tree bytes and cannot alone freeze the post-edit inputs. Record and retain actual exact input bytes and hashes, dirty status, validator and fixture versions/hashes, repository root and relevant filesystem absence/access state; invalidate results when these or authorization change. Include the exact-byte historical-line/addendum check and independent manual comparison required by the consolidated proposal, and ensure the full negative/access/date/placement/decision-mapping matrix is covered before acceptance.

5. **Update source status without rewriting history** (`:3–5,13–15`). The fix2 consolidated note was absent at the draft's capture but now exists (`plans/work-p6-c4-consolidated-fix2-s24.md`, captured 11:42Z). Reconcile its corrected-validator-only proposed path and current review/authorization status; do not present its existence or this draft as implementation authority.

## Verified

- The intermediate checklist review is APPROVED, the validator is embedded in it, and both proposed standalone paths are currently absent. The options note is neutral and the consolidated-fix review asks for one consistent, explicitly authorized path. No role is assigned or execution authorized by this review.
- The report correctly frames the common assignment prerequisite, independent preparation/review/acceptance structure and the need to amend the checklist for standalone use, subject to the corrections above.

No source, evidence or Git state was modified; no benchmark was run.
