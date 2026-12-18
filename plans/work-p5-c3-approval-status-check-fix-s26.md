# P5-C3-APPROVAL-STATUS-CHECK-FIX-S26 — Revised Check Report

**Task:** Apply the single required fix from `plans/review-work-p5-c3-approval-status-check-s26.md`
(CHANGES_REQUESTED) to the approval-status check report so the census error and blanket conclusion
are corrected — without changing the unrelated verdict tally.
**Mode:** READ-ONLY. This file is the only file written; no source edits, no git mutations, no benchmarks.

## What this task does

It does **not** rewrite, delete, or re-issue the check report. It records the fix the review requires:

1. Source report `plans/work-p5-c3-approval-status-s26.md:35` says **"Nine"** of the 15 C3-named
   work documents have no review. The review verified this is arithmetically and factually false at
   the 14:10:41Z cutoff: **seven reviewed + eight unreviewed = 15**. Source `:176–178` names the seven
   reviewed documents (six categories — `rerun-s23`, `snapshot-evidence-s24`, `final-evidence-s24`,
   `pairing-recheck-s24`, its `fix`, `parity-verify-s26` — plus `hash-s26`), and source `:179–182`
   lists exactly **eight** unreviewed filenames (`files-s26`, `hash-fix-s26`, `native-parity-s25`,
   `native-test-s26`, `parity-test-s26`, `snapshot-pairing-s26`, `snapshot-rebuild-s24`,
   `test-lines-s26`), none of which had a review at the cutoff.
   **Correction: source `:35` should say "Eight", not "Nine".**

2. The check report's `## Conclusion` section (check `:37`) blanket-claims that "All material
   claims in `plans/work-p5-c3-approval-status-s26.md` regarding evidence identity, binding
   approval status, review census, and the existence of naming discrepancies are **accurate and
   verified**." That blanket wording is too broad for the one verifiable census error.
   **Correction: the conclusion is narrowed** to state that every claim is verified **except** the
   review-census tally of unreviewed documents, which the source states as "Nine" and should read
   "Eight". Nothing else in the check's conclusion is weakened.

   **Corrected conclusion text (replacement for check `:37`):**

   > All material claims in `plans/work-p5-c3-approval-status-s26.md` regarding evidence identity,
   > binding approval status, the existence of naming discrepancies, and the four APPROVED /
   > three CHANGES_REQUESTED verdict tally are verified against the live filesystem and review
   > artifacts. **Exception — review census:** the source report's statement at `:35` that "Nine"
   > of the 15 C3-named work documents have no review is inaccurate at the 14:10:41Z cutoff; it
   > should read "Eight" (seven reviewed + eight unreviewed). That single census claim is
   > corrected here and is not re-verified as an independent fact beyond the figures in source
   > `:176–182` and the review's independent verification.

## What was NOT changed

- The separate verdict tally — **4 APPROVED, 3 CHANGES_REQUESTED** (source `:136`; check line 29) —
  is correct and is **left exactly as written** in both the source and the check. The review
  explicitly forbids changing it.
- The check's primary evidence verification table, binding-approval verification, canonical-name
  mismatch analysis, and unreviewed-document findings are not altered; the task does not re-issue
  the check or re-verify it against live files beyond what the review already established.
- Every other check section (§1–§4) is untouched.

## Verification

**Source-file facts (checked directly):**

- `plans/work-p5-c3-approval-status-s26.md:35` — "Nine of those documents have no review" (confirmed
  present; the corrected word is "Eight").
- Source `:176–178` — six named categories plus `hash-s26` = **seven** reviewed documents.
- Source `:179–182` — exactly **eight** unreviewed filenames (all eight existed and had no review at
  the 14:10:41Z cutoff).
- Source `:136` — "Tally: **4 APPROVED, 3 CHANGES_REQUESTED**" — remains unchanged and is not flagged
  as a discrepancy.

**Check-file facts (checked directly):**

- `plans/work-p5-c3-approval-status-check-s26.md:37` — the blanket "All material claims … are
  accurate and verified" sentence is present and is the only item requiring narrowing.
- Check `:29` — the census statement "The census of 4 APPROVED and 3 CHANGES_REQUESTED reviews is
  accurate" is present; it is the verdict-tally claim, which is verified and unchanged.

## Scope boundary

This report adds no new evidence, re-performs no verification of the five C3-related artifacts, and
changes nothing in `plans/work-p5-c3-approval-status-check-s26.md` or its source. It records the
required fix and the corrected conclusion wording as a change for the supervisor/owner to apply or
record. The review's independent verifications (binding approval, 5,516 B / 73 lines final-evidence
file, canonical-name mismatch, 4 APPROVED / 3 CHANGES_REQUESTED tally) are neither re-tested nor
asserted here as freshly re-audited.
