# Review — Phase 6 execution sequence, session 24

**Verdict: CHANGES_REQUESTED.** The high-level DAG (`C1/C2/C3 -> C4 -> C5 -> C6`, with C7 on a separately gated branch) matches the execution plan. The readiness labels and acceptance gates do not: the sequence would start unresolved work and would replace the required clean link gate with a non-increasing diagnostic.

## Required changes

1. **Restore the absolute C6 gate and reconcile checker remediation with chunk order** (`plans/work-phase6-execution-sequence-s23.md` lines 35–40 and 51–57).
   - `FAIL delta = 0` / “no new failures” is diagnostic only. The governing acceptance is `python3 scripts/check_relative_links.py --root . --strict` exit **0**, with **FAIL=0 WARN=0**; new broken-link identities must also be rejected.
   - B-C6-BASELINE is not “RESOLVED” by adopting a weaker criterion. Keep C6 blocked until the classified `.cao-tasks` policy and real typo/link repairs produce a fresh clean run.
   - C1/C2/C3's own repository-wide `missing=0` verification commands cannot pass on the known-red baseline. The execution plan makes C6 read-only and terminal, whereas the C6 checker-fix prep assigns C6 a checker edit. Resolve that ownership/sequencing conflict explicitly: schedule approved remediation before the affected chunk sign-offs, or obtain a reviewed execution-plan change. Do not label C1 ready/C6 terminal while their gates are mutually unreachable.

2. **Replace dynamic C3 regeneration with a reviewed frozen manifest and complete C3 gates** (Round 1 and B-C3-MANIFEST).
   - The execution-plan and C3 reviews prohibit a fresh exclusion-based dynamic move set. “Current count: 236” and “fresh dynamic regen” are not approval. Use one explicit per-file source/destination/owner/scope/status manifest, protect live Phase 5/6 controls and new review/work products, and require renewed review for any set/content change.
   - Include the plans-restructure-depth user decision, destination-collision/untracked-file handling, and explicit approval for reference-rewrite edits outside C3's original leaf-move-only file set. C3 is blocked until those are resolved; it is not an unqualified parallel bootstrap item.

3. **Carry every unresolved C2/C4 decision into the sequence** (Round 1, Round 2, and blocker table).
   - C2 lists only the memdio-issues and README rulings. Add the GEMINI disposition while recognizing that `GEMINI.md` is absent/ignored: do not schedule an edit to a nonexistent file or recreate it without authorization. Preserve all user-only move/delete/publishing gates and the separate C2 verification commands.
   - B-C4-SOP is not resolved merely because the execution plan now says “supersession addendum.” `plans/review-phase6-c4-prep-s23.md` still requires an approved resolution for the stale-recheck predicates, the unavailable historical citation, all other D5 statements, and the C3/C4 row-10 ownership/no-op. Mark these as C4 blockers in addition to C1–C3 completion.

4. **Make C5's input the complete actual execution record, and keep unresolved work blocked rather than “resolved”** (Round 3 and critical-blocker table).
   - A final `git mv` list is insufficient: C5 must reconcile C1/C3 and contingent C2 actuals, untracked filesystem moves, approved reference edits, exceptions, dates, and the governing summary path. The C5 prep currently remains under review; do not present C5 as mechanically unblocked by C4 alone.
   - C7's detailed dependency row correctly names Phase 1 release + D-001 + plan approval, but B-C7-GATE should remain **BLOCKING/DEFERRED**, not “RESOLVED,” until those prerequisites and the sibling-input/planning-hold conditions are actually satisfied. Also retain the local-only publishing gate for final C1–C6 completion.

## Verified portion

The dependency edges and disjoint top-level owner roles in the work report agree with `plans/phase6-execution-plan.md` §4/§6. No files were moved or edited and no Git-mutating commands were run during this review.
