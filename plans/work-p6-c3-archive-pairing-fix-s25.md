# P6-C3 Archive Pairing Refresh Fix (s25)

**Task:** Revise the archive pairing census and rules per review `plans/review-work-p6-c3-archive-pairing-s25.md`.
**Mode:** READ-ONLY census. **No moves, no renames, no content edits, no git mutation.**

## 1. Exact Pairing Census (Core Pairing)
The pairing is defined as exact `review-<stem>.md` ↔ `work-<stem>.md` matching within the same scope (`plans/`), regardless of whether the files are tracked, untracked, or ignored.

### Census results (captured at current HEAD)
- **Total Reviews (`review-*.md`):** 407
- **Total Works (`work-*.md`):** 546
- **Exact Pairs:** 132
- **Orphans:** 689

The previous claim of "130 exact pairs and 52 substring-only matches" is retracted. The heuristic-based substring matching is rejected in favor of exact stem-pairing per `plans/work-p6-c3-prep-final-recheck-fix3-s24.md`.

## 2. Historical Leads Classification
The following nine historical leads were checked. Of these, only one matches the `review-<stem>` pattern and is therefore an orphan review. The others are not core pairing candidates.

| File | Pattern Match | Classification |
| :--- | :--- | :--- |
| `review-phase3-ci-matrix-analysis-20261212.md` | `review-` | Orphan Review |
| `release-cut-workflow.md` | No | Historical Lead |
| `phase6-execution-plan.md` | No | Historical Lead |
| `phase6-c1-execution-plan-draft-s24.md` | No | Historical Lead |
| `phase6-c2-q1-execution-plan-draft-s25.md` | No | Historical Lead |
| `phase6-c2-q2-execution-plan-draft-s25.md` | No | Historical Lead |
| `phase6-c2-q5-execution-plan-draft-s25.md` | No | Historical laad |
| `phase6-c3-execution-plan-draft-s24.md` | No | Historical Lead |
| `phase6-c3-prep-s23.md` | No | Historical Lead |

All nine leads exist and have no immediate archive basename collision, but each requires individual disposition. Note: `release-cut-workflow.md` remains under a separate C7 owner hold.

## 3. Protected Control Gates
The pairing and archive process is subject to the following protection rules (per `plans/phase6-c3-execution-plan-draft-s24.md` §4):
- **No a-priori movement:** Control files must remain live at their present paths unless both prerequisites are completed: (1) a reviewed replacement is authored, and (2) a formal reference-update plan is approved and executed.
- **No content changes:** Control files are protected from modification during the pairing/archiving process.
- **Reviewer classification:** Any file not identified as a control file must be explicitly classified by a reviewer.

No authorized move sequence has been executed; the control files remain in their documented positions.

## 4. Conclusion
The census has been corrected to use exact stem-pairing. The historical leads have been accurately reclassified. Protection gates are restored and enforced.

**Verdict:** The pairing state is recorded as requested, without unauthorized mutation of the project tree.
