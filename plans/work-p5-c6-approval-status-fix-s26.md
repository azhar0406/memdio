# P5 Criterion 6 approval status and latest review verdicts (s26) — FIX

**Scope:** Read-only status record for Phase 5 Criterion 6 (loader contract), based on the cited
criterion, evidence, review, and verification reports. Findings distinguish criterion approval from
evidence-file and CI-matrix status. This file is the only file written; no source/evidence change, Git
mutation, benchmark, test, or build was performed for this task.

> **Revision note (this file):** This is a **fix** of `plans/work-p5-c6-approval-status-s26.md`
> (written at **14:14Z**, mtime `2026-12-17 14:14:26`). Per `plans/review-work-p5-c6-approval-status-s26.md`
> (CHANGES_REQUESTED), the "latest review verdicts" portion has been **refreshed to include four
> later live C6-specific reviews** that post-date the original 14:14Z snapshot. All previously
> verified facts are **unchanged**; only the review-verdicts section and its "latest" framing are
> updated, and the original findings are now explicitly marked as a **cutoff-time (14:14Z) snapshot**.
> A new **"as of current review"** note (§6) makes clear that the original's "latest" claims are
> superseded and must not be mistaken for current status.

## Status (verified facts — unchanged from the 14:14Z record)

**Criterion 6: APPROVED / PASS (local-only).** Criterion 6 requires
`MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` to exit 0, and is explicitly
local-only (`plans/phase5-exit-criteria.md:10`). The direct criterion review
`plans/review-work-p5-c6-loader-parity-s25.md` is **APPROVED** and explicitly concludes that the
C6 PASS at HEAD `e1b9066` is supported by an independent exit-0 rerun of all 12 tests
(`plans/review-work-p5-c6-loader-parity-s25.md:1–4,10–35`). The latest live exit verification
likewise records exit 0, 12 passed, 0 failed, 0 skipped at HEAD `e1b9066`
(`plans/work-p5-c6-exit-verify-s26.md:1–17,33–68,83–86`). That s26 verification corroborates
the approved result; it is not itself a review or a new approval.

The canonical local evidence file is
`phase5-results/c6-loader-pipeline-parity-s24.txt`. It records the required native-parity pytest
command, capture HEAD `64fae9b`, 12 passed, exit code 0, and 0 skipped/failed; the evidence review
is **APPROVED** (`plans/review-p5-c6-evidence-s24.md:1–8`; file content independently checked in
`plans/work-p5-c6-evidence-exist-s26.md:7–12,35–53`). The evidence's historical HEAD is not the
latest run: the later approved s25 criterion review and s26 live verification provide current-HEAD
rerun evidence (`plans/review-work-p5-c6-loader-parity-s25.md:4,16–35`;
`plans/work-p5-c6-exit-verify-s26.md:8–11,33–68`).

## Review verdicts — cutoff-time snapshot (14:14Z) vs. current

The original 14:14Z record's verdict table below is **retained verbatim** as a **cutoff-time snapshot**
for provenance. It is then **superseded** by the current review set in §5.

### (a) Snapshot as of the original 14:14Z write (verbatim from the prior report)

| Review | Verdict | Scope and effect |
|---|---|---|
| `plans/review-work-p5-c6-files-s26.md:1–10` | **CHANGES_REQUESTED** | Latest identified review of a C6-specific evidence-file inventory report (as of 14:14Z). It requires that an unapplied INDEX proposal not be called superseding, and narrows the artifact-search claim. It confirms the live INDEX still says PENDING and the 16 CI-cell files are absent; it does **not** overturn the separately approved local Criterion 6 result (`:11–18`). |
| `plans/review-work-p5-c6-loader-parity-s25.md:1–4,34–35` | **APPROVED** | Direct review of the loader criterion; supports C6 PASS at `e1b9066` after an independent 12-test exit-0 rerun. This is the latest identified criterion-level approval. |
| `plans/review-p5-c6-evidence-s24.md:1–8` | **APPROVED** | Approves the historical local evidence report and evidence record; confirms command, provenance, 12 passed, exit 0 and no skips/failures. |
| `plans/review-p5-loader-native-test-s23.md:1–5,17` | **APPROVED** | Earlier, narrower approval of the native-present loader test change; not a separate overall C6 status review. |

The original record (14:14Z) stated: *"The s26 exit verifier and other s26 evidence checks are
verification reports; no matching review for `work-p5-c6-exit-verify-s26.md` was found among the
listed C6 reviews. Do not describe that verification as independently approved."* **That statement is
now outdated** (see §5) — a matching review for the exit verifier does now exist and is **APPROVED**.

## Current review set (as of this fix) — four later live C6-specific reviews

Since the 14:14Z snapshot, **four** additional C6-specific s26 reviews have been written and are live
on disk (all verified this fix, read-only, by mtime + `grep Verdict`):

| Review (mtime) | Verdict | Scope and effect |
|---|---|---|
| `plans/review-work-p5-c6-testcount-verify-s26.md` (14:25:32Z) | **CHANGES_REQUESTED** | Reviews the C6 **test-count** verification report. Requires the report to correct stale file-length claims (`test_loader_pipeline_parity.py` is 485 physical lines, not the "465" last-test-start line cited at `work-p5-c6-testcount-s26.md:113,134`), while confirming the test-**function** count is verified. Concerns the test-count *report wording*, not the criterion. |
| `plans/review-work-p5-c6-matrix-s26.md` (15:31:48Z) | **CHANGES_REQUESTED** | Reviews the C6 **CI-matrix** inventory. Confirms **0/16** `c6-loader-contract-*` cells present (live `ls`/`find`/`git ls-files` all empty). Requires corrections to the matrix report; does **not** touch the local-only criterion PASS. |
| `plans/review-work-p5-c6-evidence-exist-s26.md` (15:36:36Z) | **APPROVED** | Reviews the C6 **evidence-existence/metrics** report against live evidence, criterion, INDEX, CI plan, both snapshot manifests, Git history and the test-module source at `e1b9066`. Approves that verification report. |
| `plans/review-work-p5-c6-exit-verify-s26.md` (15:57:11Z) | **APPROVED** | Reviews the C6 **exit verification** report (`work-p5-c6-exit-verify-s26.md`). **Independently re-ran** the C6 command → 12 passed, exit 0, 11.5s, and confirmed the report's claims. **This is the review the 14:14Z record said it "did not find."** |

### Effect on the criterion-level approval

- The **direct criterion-level approval remains `plans/review-work-p5-c6-loader-parity-s25.md`
  (APPROVED)** — that is the review that approves Criterion 6's PASS at `e1b9066`.
- The **later exit-verifier review (`review-work-p5-c6-exit-verify-s26.md`, APPROVED, 15:57Z)**
  **approves the exit-verification report** (i.e. it confirms the 12 passed / exit 0 verification is
  accurate and independently reproducible). **It does not replace** the direct criterion-level
  approval; the two are complementary — one approves the criterion result, the other approves the
  verification artifact that corroborates it.
- The two **CHANGES_REQUESTED** reviews (`-testcount-verify-` at 14:25Z, `-matrix-` at 15:31Z) are
  scoped to **report wording** (a stale file-length claim; the CI-matrix inventory) respectively.
  Neither overturns the local-only Criterion 6 PASS.

## Boundary: local criterion versus CI evidence index (unchanged)

Criterion 6 is local-only, so the 16 CI-matrix artifacts are not prerequisites for the criterion's
local PASS. The live `phase5-results/INDEX.md:16` nevertheless still marks those 16
`c6-loader-contract-...` cells **PENDING**; the latest matrix inventory reports 0/16 present
(`plans/work-p5-c6-matrix-s26.md:3–8,29–63`). The related s26 file review also says a proposed
INDEX update is unapplied and does not supersede the live row
(`plans/review-work-p5-c6-files-s26.md:5–9`). Thus the accurate combined state is: **local C6
criterion approved/pass; separate CI matrix/index row pending**. The pending row and CHANGES_REQUESTED
file-inventory reviews do not negate the approved local-only criterion.

## "As of current review" note (added by this fix)

- The **original 14:14Z record** is a **cutoff-time snapshot**. Its claim that *"no matching review
  for `work-p5-c6-exit-verify-s26.md` was found"* is **no longer true**: as of current review,
  `plans/review-work-p5-c6-exit-verify-s26.md` **exists and is APPROVED (15:57Z)**.
- Do **not** read the 14:14Z "latest" labels as the current status. The **current** set of C6-specific
  reviews is the four listed in §5 (plus the s25 criterion approval and the s24/s23 evidence reviews
  that pre-date the snapshot and remain unchanged).
- The **criterion-level approval** is unchanged: `review-work-p5-c6-loader-parity-s25.md` (APPROVED).
- **All verified facts** (criterion text, canonical evidence file identity 1,895 B /
  `f157e654…`, 12 passed / exit 0, INDEX PENDING, 0/16 matrix) **remain unchanged** by this fix; only
  the review-verdicts currency is corrected.

## Bottom line (current)

Criterion 6 has an **APPROVED local PASS** (direct criterion review
`review-work-p5-c6-loader-parity-s25.md` = APPROVED; local-only). Its s26 live exit-0/12-pass
verification is **now also independently reviewed and APPROVED**
(`review-work-p5-c6-exit-verify-s26.md`, 15:57Z) — but that approval is of the **verification report**,
complementary to (not a replacement for) the direct criterion-level approval. Two C6-specific
s26 verification/matrix reports carry **CHANGES_REQUESTED** (test-count report wording at 14:25Z;
CI-matrix inventory at 15:31Z), scoped to report wording, not the criterion. The separate 16-cell CI
evidence status remains **PENDING** (0/16 present). Keep those scopes distinct.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark/test/build run. This is the only file written for the fix.*