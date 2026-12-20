# Re-review — Phase 6 C3 draft `plans/README.md` after CHANGES_REQUESTED fix (s34, same reviewer a7ac84c0)

Read your earlier review `plans/review-p6-c3-readme-draft-s34.md`, the fix task `plans/work-p6-c3-readme-fix-s34.md`,
the developer's report `plans/report-p6-c3-readme-draft-s34.md`, and current `plans/README.md`.

**Mode:** read-only. Write ONLY `plans/review-p6-c3-readme-rereview-s34.md` (<=40 lines). No moves/renames/deletes/
stage/commit/push; do not edit README, manifest, or other files.

**Verify each required change from your review:**
1. DEFER semantics: DEFER rows remain held for separate active-phase/C7/user-gate resolution; signing manifest alone
   never authorizes their move. Workflow order: refresh full census/reference data -> gates + independent review ->
   user signs exact final detached hash/revision -> execute only if artifact and tree still match; later changes
   require refresh + renewed approval. Local no-move draft status kept.
2. Link-gate claim: README-local 0-FAIL passes (15/15 links resolve); overall live/archive gate explicitly pending/
   blocked (KEEP LIVE FAIL records exist per your review: work-p5-master-evidence-index-s24.md 15,
   phase3-linux-targets.md 4, phase3-wheel-matrix.md 14, plus uncensused sources); future commands corrected.
3. Stale metadata removed/time-scoped; report DEFER enumeration corrected (3 e6/release + 5 c7-deferred-plan-fix* +
   base c7-deferred-plan-s24.md). Report links/path note correct.
4. Re-run README-local link validation (0 FAIL from plans/README.md) and no-move checks (`git status --porcelain --
   plans` excluding `??` empty; `plans/archive/` unchanged; README untracked).

Verdict **APPROVED** or **CHANGES_REQUESTED** with exact findings/commands in the review file. Reply done with
verdict + path. No secrets.
