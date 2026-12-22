# WORK — C13 approval status claims verified live (session 26, read-only)

**Task:** verify the claims in `plans/work-p5-c13-approval-status-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark; no network call. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Claim-by-claim

| # | Claim | Live check | Verdict |
|---|---|---|---|
| 1 | Criterion 13 text quoted | `plans/phase5-exit-criteria.md:17` is that text verbatim | ✅ |
| 2 | NOT APPROVED / BLOCKED (CI-only) | `plans/work-p5-exit-table-s26.md:102` "NOT APPROVED — Only capture-contract/workflow reviews are approved; the criterion needs a green run."; `:79` BLOCKED (CI-only) | ✅ |
| 3 | Evidence absent: `c13-parity-ci-run.*`, `phase5-results/ci/` | `ls` → No such file or directory; `git ls-files 'phase5-results/c13*'` empty; no history | ✅ |
| 4 | INDEX row 13 CI-ONLY | `phase5-results/INDEX.md:23` says CI-ONLY, lists the two files and the `gh run view` need; `:50` lists c13 among "Entirely missing"; `:54` CI-ONLY; `:81` CI access item | ✅ |
| 5 | INDEX says "no secrets/tokens needed" while gate audit records A8/A11 UNMET | `INDEX.md:23` says exactly that; `plans/work-p5-c13-latest-state-s26.md` records A8 UNMET (`gh` absent, anonymous curl only) and A11 UNMET (structurally) | ✅ |
| 6 | 17 C13-scoped review files, 5 APPROVED / 12 CHANGES_REQUESTED | `ls plans/review-*c13*` → 17; verdict scan → 5 APPROVED, 12 CHANGES_REQUESTED | ✅ |
| 7 | Latest review = `review-work-p5-c13-artifact-names-fix-s25.md`, 14:10:25Z, CHANGES_REQUESTED, two required changes | mtime 14:10:25; verdict CHANGES_REQUESTED; review lists exactly 2 required changes (double-brace expressions or shorthand; matrix/environment causality + red-leg description) | ✅ |
| 8 | Latest APPROVED = `review-work-p5-c13-workflow-audit-fix-s25.md`, 13:37:39Z, narrow structural | mtime 13:37:39; APPROVED; the review says structural only, no CI run | ✅ |
| 9 | Green Parity run never existed: 31 runs, 0 success | `plans/work-p5-c13-latest-state-s26.md:82` repo-wide success `total_count=0`; `:98–100` "None, ever: 31 … 0 with conclusion=success"; my own earlier live query also returned 0 | ✅ |
| 10 | Gate statuses A1/A2/A3/A4/A7/A8/A11 (14:13Z) | `plans/work-p5-c13-gate-list-s26.md:21–29` lists them with those statuses | ✅ |
| 11 | A7 correction: 8 unexpired `junit-ubuntu-*` artifacts exist though the run is queued | `plans/work-p5-c13-gate-list-s26.md` §2 records the correction and keeps A7 UNMET (no macOS artifacts) | ✅ |
| 12 | Capture-chain caveat (acceptance spec + fix1/fix2 CHANGES_REQUESTED; fix3 unreviewed; only verify-prep APPROVED) | `plans/work-p5-c13-latest-state-s26.md:163–172` and the verdict scan above agree (verify-prep APPROVED, fix2 CHANGES_REQUESTED) | ✅ |
| 13 | C13/C16 are the open hard blockers, C12 lacks sign-off | `plans/work-p5-exit-table-s26.md:55` "NOT READY — C13 and C16 are open; C12 has no sign-off" | ✅ |

## 2. Notes

- Every cited source file exists and the quoted lines match. The CI figures are quoted from earlier captures (the note made no API call); the facts I could re-check without network (0-success query result recorded, run IDs, gate statuses) agree with them.
- Minor: `plans/work-p5-c13-latest-state-s26.md:175` is blank in the file (the repo-wide success line is at `:82`), so that one citation points one line-range off; the fact itself is present and correct.
- Time-bound values (queued run, budget remaining) are snapshot facts and can change.

## 3. Result

All 13 checkable claims reproduce against the live tree. One minor citation offset (`:175` vs `:82` for the repo-wide success query). No substantive defect.

## 4. Commands used (read-only)

```bash
ls phase5-results/ci phase5-results/c13-parity-ci-run.*; git ls-files 'phase5-results/c13*'
sed -n '17p' plans/phase5-exit-criteria.md; sed -n '23p;50p;54p;81p' phase5-results/INDEX.md
ls plans/review-*c13* | wc -l; for f in plans/review-*c13*; do grep -m1 Verdict "$f"; stat -c %y "$f"; done
sed -n '82p;98,100p;163,172p' plans/work-p5-c13-latest-state-s26.md
sed -n '21,29p' plans/work-p5-c13-gate-list-s26.md
sed -n '55p;79p;102p' plans/work-p5-exit-table-s26.md
```

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-approval-status-check-s26.md` | created (this report) |
