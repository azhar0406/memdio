# Review — Phase 6 C4 prep S23

**Verdict: CHANGES_REQUESTED**  
**Review date:** 2026-12-17  
**Scope:** Read-only review of `plans/phase6-c4-prep-s23.md` against the execution plan, readiness review, applicable ops-docs guidance, and live paths. No source files or review inputs were modified.

## Findings

1. **Blocking: the proposed C4 in-place D5 edit conflicts with the documented supersession policy.** The prep accurately quotes execution-plan §4's narrow C4 file set, but `plans/phase6-ops-docs.md` §4.3 explicitly says the Phase 0 table in `plans/phase-plan.md` is an unapproved reconstruction and “needs a dated supersession addendum, not a rewrite.” The prep proposes replacing that table row in place. Resolve the governing policy and obtain explicit approval for the specific change before presenting the replacement as executable. If the addendum policy governs, prepare the addendum rather than replacing the historical row and reconcile the execution plan's C4 scope/acceptance criterion accordingly.
2. **Blocking: the canonical stale-claim check is still unsatisfied.** The new D5 line removes the false “copies remain” assertion from `phase-plan.md`, but `plans/stale-claims-recheck.md` still says the corrected sentence must include “copies remain in `.cao-tasks/20261205-phase0-resume/`.” The prep verifies that this entire task directory is absent. Thus the proposed line cannot satisfy the cited ACTIVE check verbatim, while changing the recheck file is outside the C4 D5-row-only scope and it is an input to this prep. Define an approved resolution for the stale check (and ownership) before claiming criterion 2 can pass.
3. **Clarify the historical evidence reference.** The proposed D5 row retains `d5-deletion-readiness-20261211.md`, but a read-only search finds no copy of that file in the current checkout. The prep calls this a historical-record pointer but does not state that it is unavailable or provide a recoverable location. Either identify the preserved evidence location or explicitly mark the reference as an unavailable historical citation; do not imply the evidence can currently be followed.

## Verified portions

- The current `plans/phase-plan.md` D5 row is at line 55 and matches the prep's OLD text verbatim.
- `plans/stale-claims-recheck.md` currently titles the item `### 4. D5 Deletion Status — ACTIVE`, not claim/heading 6; the prep correctly flags the anchor drift.
- The three named root files and `.cao-tasks/20261205-phase0-resume/` are absent in this checkout.
- The archived review file remains at `plans/review-phase-plan-r4-staleness-20261212.md` (not yet moved). Its L75/L98 already describe the “11 live” figure as stale; literal replacement would damage historical context. The prep's C4 BUMP/no-op and C3-only ownership proposal is sound, though the execution-plan row 10 still has unresolved `C4/C3` ownership and should be reconciled before execution.
- The proposed wording's claim “verified absent” is supported as a statement about this checkout only; retain that scope qualifier.

## Required follow-up

Reconcile D5 edit-versus-addendum policy, define how the stale-claims recheck is satisfied without an unauthorized edit to its source, and accurately qualify the missing historical evidence citation. Keep row 10 as a no-op for C4 and resolve the C3/C4 owner cell in the execution plan before executing either chunk.

## Independent recheck — row 9/10 and missed occurrences

**Verdict remains CHANGES_REQUESTED.** The earlier review above is retained; this section adds the specific cross-check requested for rows 9–10.

### Additional required changes

1. **Handle all current D5 statements, not only the table row.** The OLD row in the prep is verbatim (`plans/phase-plan.md:55`), but `:63` also says the same three duplicates await deletion and that task-dir copies stay, and `:86` still places “D5 deletion” in the proposed work order. Replacing only `:55` leaves a directly contradictory authorization/action table. Inventory these occurrences and the other D5 mentions (`:75` is conditional, not automatically a stale assertion); decide whether a dated supersession addendum covers them or a separately approved edit is required. Do not declare the overall D5 claim resolved based on the current grep of only `READY, NOT DELETED`. C4's scope and ownership must be reconciled before touching additional lines.
2. **Verify evidence and the whole recheck, rather than checking a heading.** `phase6-c4-prep-s23.md:84` incorrectly says its new row satisfies the old corrected sentence *verbatim*; it omits the `copies remain` clause. `:101–104` searches for a heading, not the actual ACTIVE predicates, and doesn't assert each of the three files separately or detect remaining stale D5 text. Define exact fail-closed checks and expected exits for the ultimately approved resolution; distinguish a missing file from a shell/checker error. Cite `status.md:159` as a historical supervisor record of deletion and historical copies, while limiting present-day checks to this checkout. Absence of the task directory or a root file alone does not prove a deletion event or the fate of copies outside this checkout. Resolve how the outdated recheck's own claim and owner are treated, not silently mark it passed.
3. **Qualify the no-op for row 10 and verify all matches.** The exact old lines in §3.2 match `review-phase-plan-r4-staleness-20261212.md:75,98`; keeping their historical quotes intact is a defensible *proposed* disposition, not an approved owner/scope ruling or an already-executed archive. The phrase `11 live` occurs **three** times: twice on line 75 (historical quotation and commentary) and once on line 98. Line 17 also repeats the historical eight-file membership; both 17 and 75 name now-absent AGENTS/GEMINI. Preserve historical context and document the actual pre/post move path and approved C3/C4 ownership before declaring row 10 complete. Re-scan other current live records separately, rather than rewriting history globally.
4. **Fix C4 scope and full-verification descriptions.** Prep `:157` says all other kept-live docs are excluded, while it itself quotes execution-plan §4 allowing any kept-live doc found stale, subject to disjoint ownership and never editing `README.md` or archived files. Distinguish this two-row prep scope from the actual wider C4 contract and its `C1,C2,C3` dependencies. `stale-claims-recheck.md` also identifies other `phase-plan.md` ACTIVE entries (branch state, E5, D4, local test and E2); assess and assign them or explicitly defer them with a gate impact, instead of repeating the unsupported claim that all other ACTIVE claims are archived. Run the plan's stale-claim, duplicate-narrative and repository-wide link checks with captured exits; the strict link check is currently red, so no C4/global green claim is warranted.

### Verified facts and scope

The three root paths and `.cao-tasks/20261205-phase0-resume/` are absent now; the cited `d5-deletion-readiness-20261211.md` is not found in this checkout. The recommended NEW text has not been applied. The ops-docs addendum-versus-rewrite conflict and missing citation identified above remain blockers. No source documents or Git state were modified in this independent recheck.
