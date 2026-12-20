# Review — P6-C4 addendum target audit (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p6-c4-addendum-target-s25.md` against the live tree at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The four whole-word `D5` occurrences in `plans/phase-plan.md` are exactly at lines 55, 63, 75, and 86, and the quoted content matches. The policy locations in `plans/phase6-ops-docs.md` are lines 101 and 126; the policy supports dated addenda rather than rewriting the historical phase plan. The line-1 superseded banner is present. The inspected target files are unchanged in the worktree.

## Required changes

1. **Scope the marker search to the target file.** Section 3 says a grep for `D5 supersession` “returns 0 results” without naming the searched file or command. That statement is true for `plans/phase-plan.md` (`grep -n 'D5 supersession' plans/phase-plan.md` yields no match, exit 1), but false for `plans/` and the repository: many plans and reviews quote the marker. State explicitly that no marker is present in the target `plans/phase-plan.md`, give the exact command and scope, and do not imply a repository-wide zero. Update the section heading and conclusion as needed so the pre-execution finding is unambiguous.

2. **Correct the “Verbatim Content” label.** Table §1 labels its column “Verbatim Content,” but rows 12, 13, and 15 use `...` and therefore are excerpts, not verbatim lines. Either relabel the column “Content (excerpt)” or reproduce the full exact lines. Keep the line-55 entry consistent with that choice.

3. **Substantiate the S24 no-drift claim.** “No drift detected against the `S24` baseline” does not identify the baseline artifact, capture, or comparison method. Cite the applicable S24 baseline and provide a reproducible comparison anchor (for example, file hash plus exact command), or narrow the claim to the live checks performed. Do not claim a historical comparison that the report does not show.

4. **Tighten the final compliance conclusion.** Limit “fully compliant” and “matches the pre-execution baseline required for the approved C4 execution sequence” to the specific target-file checks established here. The C4 checklist still has separate blocking approvals and execution-plan prerequisites; this target audit does not establish that the overall execution gate is open. Say that the target-file pre-execution conditions checked here match, and explicitly avoid suggesting broader C4 approval or authorization.

## Verification record

- `plans/phase-plan.md`: 185 lines; SHA-256 `6249014830a5dffac698d153086df0893c4d08bf65ddd16417631119f3ebee8b`. A whole-word search yields exactly four matches at the cited lines. `grep -n 'D5 supersession' plans/phase-plan.md` has no matches; recursive `plans/` search does find quoted references elsewhere.
- `plans/phase6-ops-docs.md`: L101 states historical docs are not rewritten and calls for dated addenda or supersession banners; L126 calls for a dated supersession addendum to `phase-plan.md`, not a rewrite. These coordinates and substance are correct, although the audit's ellipses mean the quotations are excerpts rather than full verbatim text.
- The C4 checklist `plans/phase6-c4-execution-checklist-s24.md` lists mechanism, boundary, ownership, execution-plan, and row-10 confirmation as blocking requirements before edits. The target audit cannot attest those requirements have been met.
- No source, plan, or evidence files were changed; no Git mutations or benchmarks were performed. Only this review file was written.
