# Fix — Phase 6 C3 draft `plans/README.md` reviewer CHANGES_REQUESTED (s34, developer C)

Reviewer `a7ac84c0` returned CHANGES_REQUESTED in `plans/review-p6-c3-readme-draft-s34.md`. Only edit
`plans/README.md` and its report (`plans/work-p6-c3-readme-draft-s34.md` — note: the earlier task file is at that
path; write/overwrite the report to `plans/report-p6-c3-readme-draft-s34.md` instead so the original task stays
intact; mention both paths). Do NOT edit manifest, script, source, other plans, and **do NOT move/rename/delete/
stage/commit/push anything**.

Fix all required changes in the review:
1. **DEFER semantics/signature order:** state DEFER rows remain held for separate active-phase/C7/user-gate
   resolution; signing this manifest alone never authorizes their move. Fix workflow order to: refresh full
   census/reference data -> run gates and independent review -> user signs the exact final detached
   hash/revision -> execute only if artifact and tree still match; later changes require refresh + renewed
   approval. Keep local no-move draft status (no execution).
2. **Link-gate claim/baseline:** stop claiming the live-doc link gate passes. Distinguish (a) README-local 0-FAIL
   check (passes) from (b) overall live/archive gate, which is not established under the draft manifest (KEEP LIVE
   FAIL records exist: `plans/work-p5-master-evidence-index-s24.md` 15, `plans/phase3-linux-targets.md` 4,
   `plans/phase3-wheel-matrix.md` 14; plus uncensused `.pytest-tmp`/`phase5-results` source failures). Leave
   overall gate explicitly pending/blocked until resolved; do not reclassify files here. Correct future commands
   at `plans/README.md:53` to full `python3 scripts/c3_link_gate.py --mode strict` and
   `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json` (or state
   script pending).
3. **Stale metadata/report:** remove or accurately time-scope hard-coded "revision 1", 6,003 rows (2765/3229/9),
   and 7,595 baseline; prefer links plus draft/pending/refresh-required text without volatile counts. Fix report
   enumeration: the nine DEFER rows = three e6/release rows + five `phase6-c7-deferred-plan-fix*` rows + base
   `phase6-c7-deferred-plan-s24.md`.

**Acceptance:** re-run README-local link parser check (0 FAIL from `plans/README.md`), verify all links resolve,
no-move check (`git status --porcelain -- plans` excluding `??` empty; `plans/archive/` unchanged), report updated
with commands/results. Reply done with summary + report path. No secrets.
