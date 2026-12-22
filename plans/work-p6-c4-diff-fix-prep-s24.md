# P6 C4 Approved-Checklist Diff Fix — Review Prep (s24)

**Purpose:** list the facts a read-only reviewer should verify in
`plans/work-p6-c4-approved-checklist-diff-fix-s24.md`, against the governing review
`plans/review-work-p6-c4-approved-checklist-diff-s24.md` and cited primary records. This is a
verification checklist, not a new verdict on C4 or authorization to execute or edit anything.

## 1. Required corrections from the CHANGES_REQUESTED review

1. **`rewrite-fix3` status:** confirm there is no review artifact for
   `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` (glob `plans/review-*rewrite-fix3*`).
   Its correct status is **UNREVIEWED**, not CHANGES_REQUESTED by inheritance. Check that the fix
   does not present the absent review as a verdict and that the rewrite chain remains blocked due
   to the reviewed predecessors and no approved execution path.
2. **D5 line recheck status:** confirm
   `plans/review-p6-c4-d5-line-recheck-fix2-s24.md` is **APPROVED**. It verifies the D5 insertion
   simulation, 14-line block, shift arithmetic and filtering rule. The earlier pending state was
   superseded; ensure the fixed diff removes it from the open-RC list without treating the
   simulation approval as authorization to amend the phase plan.
3. **Step 0 language:** check the baseline at
   `plans/phase6-c4-execution-checklist-fix-s24.md:56–68` and the approved diff review's RC3.
   Step 0's five entries are **pre-execution re-grep results** to run immediately before edits,
   not “pre-simulation results.” Separately, `plans/phase6-c4-prep-s23.md:249–271` §3.1 describes
   the validator self-test with four scenarios. Confirm the fix preserves that distinction.
4. **Evidence hierarchy:** the original review's non-blocking note says
   `review-p6-c4-consolidated-fix-s24.md` is indirect support for rewrite conflicts because it
   reviews a fold-in note. Verify the direct rewrite-fix1 and rewrite-fix2 reviews are cited as
   primary evidence, the consolidated-fix review is only supplementary, and rewrite-fix3 remains
   unreviewed.

## 2. Main conclusion and authoritative checklist

Verify these are independently supported, and not overstated:

- `plans/phase6-c4-execution-checklist-fix-s24.md` is the sole approved execution baseline;
  `plans/review-phase6-c4-execution-checklist-fix-s24.md` is **APPROVED**. Confirm the baseline is
  not confused with the later rewrite variants.
- The rewrite draft, rewrite-fix1, and rewrite-fix2 have direct **CHANGES_REQUESTED** reviews;
  rewrite-fix3 is unreviewed. Consolidated-fix and addendum-verification issues remain separate
  open review chains. Check live filenames/verdicts rather than relying on a prior status table.
- The D5 line-map/simulation recheck being approved closes that narrow verification task only; it
  does not settle D5 authorization, create a decisions entry, or permit edits.
- The conclusion that C4 is **BLOCKED** rests on unresolved rewrite/addendum-verification issues
  and required formal D5 supersession authorization by a non-circular (non-C5) owner. Verify the
  approved baseline's actual authorization requirements and current decision/owner records before
  accepting this conclusion as current. Do not infer an authorization merely from the recheck or
  a proposed process.

## 3. Six C4 delivery-gate items to verify verbatim in substance

Compare `plans/work-p6-c4-approved-checklist-diff-fix-s24.md:90–108` with the approved baseline at
`plans/phase6-c4-execution-checklist-fix-s24.md:283–290`:

1. Validator exit **0**, all predicates PASS, failing list empty.
2. Step 0's five pre-execution re-grep checks ran immediately before the edit and results were
   recorded.
3. Row-10 no-op is logged.
4. Edits remain within the approved boundary: one 14-line block after L57.
5. Execution-plan row 9 is marked resolved by addendum.
6. Run the link checker at report time and record output, exit code and timestamp; do **not** claim
   it is green.

Check that no wording quietly changes “run/recorded, not claimed green” into a green requirement,
confuses Step 0 with the four-scenario validator self-test, or treats a gate requirement as already
executed evidence.

## 4. Useful independent checks and boundaries

- Compare each status table to the actual review's first verdict lines; check whether purportedly
  absent review files are genuinely absent. Do not extrapolate verdicts along a document chain.
- If checking the D5 simulation record, the APPROVED fix2 review reports `block_lines=14`, original
  D5 lines `[55, 63, 75, 86]`, shifted historical lines `[55, 77, 89, 100]`, three inserted-block
  lines containing five D5 word occurrences, and PASS for its simulation/filtering rule. These are
  facts about line arithmetic and a simulation, not a live phase-plan edit or user authorization.
- The baseline's Step 0.5 captured a shared-worktree `git status` count at a historical time; its
  rule explicitly says the status need not be empty. Do not assert the 422-entry count is current.
- Any live link-checker count or current HEAD is time-sensitive; re-run only if the review task
  explicitly requests that read-only check and timestamp its result. The diff fix itself does not
  claim the old link count remains current.
- Do not execute C4, run the benchmark, edit the checklist/phase plan/decisions, or modify evidence
  as part of this prep. Verify records only.

## 5. Review disposition target

The reviewer should decide whether the three required corrections and the supporting status claims
in the fix match live records. Keep four statuses distinct: **APPROVED baseline**, **CHANGES_REQUESTED
reviewed variants**, **UNREVIEWED fix3**, and **APPROVED narrow D5 line recheck**. An approved
checklist or simulation does not itself approve the D5 supersession or unblock C4 execution.

**Read-only:** this prep lists verification steps only; it authorizes no action and reports no new
execution result.
