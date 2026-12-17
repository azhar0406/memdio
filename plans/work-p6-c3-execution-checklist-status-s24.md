# P6 C3 prep/checklist status (s24)

**Task:** list all C3 prep/checklist files with review verdicts and mtimes, open RCs, and next action.
**Mode:** READ-ONLY. This file is the only write.
**Capture:** 2026-12-17T10:1xZ · branch `phase5-parity` · HEAD moving.

## 1. File/verdict table (exact paths, mtimes UTC)

| Artifact | Artifact mtime | Review | Review mtime | Verdict |
|---|---|---|---|---|
| `plans/work-p6-c3-recount-s24.md` | 06:55 | `plans/review-p6-c3-recount-s24.md` | 07:42:27 | CHANGES_REQUESTED |
| `plans/work-p6-c3-recount-fix-s24.md` | 07:47 | `plans/review-p6-c3-recount-fix-s24.md` | 08:01:37 | **APPROVED** |
| `plans/work-p6-c3-live-inventory-final-s24.md` | 08:18 | `plans/review-p6-c3-live-inventory-final-s24.md` | 08:52:35 | CHANGES_REQUESTED |
| `plans/work-p6-c3-live-inventory-final-fix-s24.md` | 08:54 | (no conventional review found) | — | baseline cited as approved by later docs |
| `plans/work-p6-c3-prep-final-recheck-s24.md` | 09:07 | `plans/review-p6-c3-prep-final-recheck-s24.md` | 09:11:13 | CHANGES_REQUESTED |
| `plans/work-p6-c3-prep-final-recheck-fix-s24.md` | 09:18 | `plans/review-p6-c3-prep-final-recheck-fix-s24.md` | 09:33:44 | CHANGES_REQUESTED |
| `plans/work-p6-c3-prep-final-recheck-fix2-s24.md` | 09:36 | `plans/review-p6-c3-prep-final-recheck-fix2-s24.md` | 09:50:12 | CHANGES_REQUESTED |
| `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` | 09:56 | (none at capture) | — | unreviewed, newest |
| `plans/work-p6-c3-census-script-s24.md` | 09:54 | `plans/review-work-p6-c3-census-script-s24.md` | 10:00:11 | CHANGES_REQUESTED |
| `plans/work-p6-c3-prep-claims-check-s24.md` | 10:11 | (none at capture) | — | unreviewed |

Related earlier: `plans/phase6-c3-prep-fix-s24.md` is APPROVED (`review-phase6-c3-prep-fix-s24.md`,
07:49:18); `plans/phase6-c3-prep-s23.md` was CHANGES_REQUESTED (2026-12-16 18:56:26).

## 2. Open RCs

- **`review-p6-c3-prep-final-recheck-fix2-s24.md` (09:50:12, on fix2):** RC1 the §1.3 script is a
  stub and cannot reproduce counts; RC2 regular-file vs `plans/*.md` directory ambiguity; RC3
  remaining "safe-move/approved move sequence" implication and retained protections. **This is what
  fix3 (09:56) addresses; fix3 is not yet reviewed.**
- **`review-work-p6-c3-census-script-s24.md` (10:00:11, on the census script):** RC1 disclaim the
  old-filter move inference; RC2 accurate census definitions and pairing (`git ls-files` is
  recursive); RC3 explicit failures and reproducibility (checked Git commands).
- Earlier recheck/fix reviews (09:11, 09:33) are superseded by fix2/fix3 lineage.

## 3. Next action

1. Get `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` reviewed (it is the newest prep-chain
   artifact and has no review yet); confirm it closes fix2's three RCs.
2. Fix `plans/work-p6-c3-census-script-s24.md` for its three RCs (the script is reused by the prep
   chain, so this is the shared dependency).
3. Do not treat any count as stable: the tree drifts (756 → 806 Markdown files within 15 min; see
   `plans/work-p6-c3-prep-claims-check-s24.md`). Every census must be re-run at its own HEAD/UTC.
4. C3 archiving remains a census, not an approval; no file is an approved archive candidate.

*Read-only; no file outside this report was written; no git mutation.*
