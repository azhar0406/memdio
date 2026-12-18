# REVIEW - work-p5-c13-absence-summary-be-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **All 7 filesystem checks are negative:** no `c13-parity-ci-run.json`, no `c13-parity-ci-run.txt`, 0 for `c13-parity-ci-run*`, 0 for `c13*`, 0 for `junit*` (excl. `.venv`), 0 archives/`.xml` under `phase5-results/`, and `phase5-results/ci/` does not exist (`test -d` exit 1).
- **Git:** `git ls-files 'phase5-results/*' | grep -i c13` returns exactly 24 entries, all `plans/*-p5-c13-*.md` task reports inside the two snapshot trees (verified by listing them); the junit/xml/zip/ci grep returns 0.
- **Both manifests:** s24 = 691 entries, 7 with `c13` (all `plans/*.md`), final-s24 = 1,542 entries, 17 with `c13` (all `plans/*.md`); 0 `phase5-results/c13*`, 0 `ci/` or junit, 0 archive/`.xml` entries in either.
- **Criteria exit text:** `plans/phase5-exit-criteria.md:17` is criterion 13 and ends `**CI runners; no benchmark host.**`.

## Required changes
1. **The INDEX.md claim is wrong.** Section 5 says the live `phase5-results/INDEX.md` marks "the 16 CI-matrix cells as PENDING (0/16 present)". Live, row 13 reads `**CI-ONLY**` ("Only CI-produced criterion; needs gh run view <id> --json jobs"), not PENDING (the PENDING rows with 16 cells are criteria 5 and 6, which are not the CI matrix), and no "16 cells" or "0/16" statement appears anywhere in the file. Restate it as: row 13 is CI-ONLY, and the CI matrix evidence is not captured.

## Notes
- The "165 files reference" / "65 reference" counts are unstable in the shared worktree (live grep gives 179 and 101 now, and 168/89 for files predating this report); they should carry a time boundary or a command if kept.
- The final-s24 description of the 10 top-level `c13` entries mentions status and script-draft reports; the set also includes access, prep and script-ready-check reports.

## Why changes
The absence audit itself is correct and well-evidenced, but one cited fact about INDEX.md does not reproduce.
