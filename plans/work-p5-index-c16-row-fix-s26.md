# P5-INDEX-C16-ROW-S26 Verification Report (revised)

**Task:** Compare the `INDEX.md` row for Criterion 16 against live C16 evidence status and report mismatches.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.
**Revision:** applies `plans/review-work-p5-index-c16-row-s26.md` (CHANGES_REQUESTED, 1 change); supersedes `plans/work-p5-index-c16-row-s26.md`.

## 1. INDEX Row Analysis
The row for Criterion 16 was extracted from `phase5-results/INDEX.md` (line 26):
- **Criterion**: 16 | No divergent shipped path / exception
- **Expected File**: `c16-divergence-review.md`
- **Status**: **PENDING**
- **Notes**: "Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land."

## 2. Live Evidence Identity
The expected file `phase5-results/c16-divergence-review.md` was verified live.

| Property | Live Value |
| :--- | :--- |
| **Path** | `phase5-results/c16-divergence-review.md` |
| **Size** | 15,496 bytes |
| **Line Count** | 243 lines (`wc -l`; 244 with `splitlines`, because the file is truncated mid-line without a final newline) |
| **SHA-256** | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| **Git State** | Tracked, clean at `dfdef82` |

## 3. Status Verification
The verification compared the `INDEX.md` status against the live state of the evidence and its reviews.

- **Existence**: The file exists, which is a prerequisite for the **PENDING** status.
- **C16 Approval Status**: According to `plans/work-p5-c16-companion-verify-s24.md:29` ("C16 stays **PENDING/BLOCKED**; no route, exception or approval selected") and `plans/work-p5-c16-preservation-check-fix-s25.md:195` ("C16 status: DRAFT, **PENDING/BLOCKED**, no route/exception/approval selected"), C16 remains **PENDING/BLOCKED** due to the truncation defect in the original file and the lack of a finalized, reviewed companion.
- **Path re-check**: every cited path in this report was checked live: `phase5-results/INDEX.md`, `phase5-results/c16-divergence-review.md`, `plans/work-p5-c16-companion-verify-s24.md` and `plans/work-p5-c16-preservation-check-fix-s25.md` all exist. The earlier citation `plans/work-p5-c16-preservation-check-fix2-s25.md` does not exist and has been removed; the existing siblings are `plans/work-p5-c16-preservation-check-s25.md` and `plans/work-p5-c16-preservation-check-fix-s25.md`.
- **Consistency**: The `INDEX.md` status of **PENDING** is accurate and consistent with the current plan state.

## Conclusion
The `INDEX.md` row for Criterion 16 is **accurate**. The expected evidence file is present and tracked, and the status is correctly marked as **PENDING**, reflecting the ongoing work to resolve the divergence review and its associated companion documents.
