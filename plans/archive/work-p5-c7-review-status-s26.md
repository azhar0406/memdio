# P5 Criterion 7: latest review verdicts and required changes (s26)

**Scope:** Read-only summary of the C7-related reviews available in `plans/`, their findings and
their scope. A review of a status/evidence report is not automatically a criterion-level approval.

## Latest review verdicts

| Review | Verdict | Findings / required changes |
|---|---|---|
| `plans/review-work-p5-c7-files-s26.md:1–20` | **APPROVED** | The reviewed C7 evidence-file inventory is accurate: the tracked evidence file's size, hash, line count and recorded command/result were verified. **No required changes.** A non-blocking note says adding an explicit “no rerun at current HEAD; PASS carried forward” qualifier would align the last sentence with the corrected status report; the reviewer says this does not affect the file-check claims (`:17–20`). This review does not approve C7 itself. |
| `plans/review-work-p5-c7-status-fix2-s25.md:1–21` | **APPROVED** | The reviewed status report correctly qualifies the 16-pass, exit-0 result as carried forward from the 2026-12-17 06:51Z evidence at `64fae9b`, records that there was no rerun at `e1b9066`, and says rerun is pending. It also correctly says the review does not approve Criterion 7 itself. The two changes from the original review—qualify PASS as carry-forward and narrow the Review Summary—were resolved; **no required changes remain for fix2** (`:7–10,19–21`). |
| `plans/review-work-p5-c7-status-fix-s25.md:1–18` | **CHANGES_REQUESTED** | Required three corrections: (1) report commit-level source differences separately from snapshot comparisons and do not claim the captured run's exact inputs are proven; (2) describe the result as the recorded native-required Python/fallback-leg test run, not general correctness without Rust; (3) bound claims about review coverage and present a fresh rerun as conditional/open, not mandatory without authority (`:4–11`). The later `work-p5-c7-status-fix3-s25.md` addresses these points (`:30–56,58–76,78–101`), but that fix3 report is explicitly **unreviewed** (`plans/work-p5-c7-approval-status-s26.md:30`; fix3's corrected wording at `:12–18,103–109`). |
| `plans/review-work-p5-c7-status-s25.md:1–17` | **CHANGES_REQUESTED** | Required (1) restate the conclusion as a historical evidence carry-forward, not fresh validation at current HEAD; and (2) correct the Review Summary because the cited mapping review did not approve C7 satisfaction and predates the evidence (`:6–12`). Those issues were resolved in the approved fix2 report (`plans/review-work-p5-c7-status-fix2-s25.md:7–10`). |
| `plans/review-p5-c7-mapping-verify-s23.md:1–8,50–62` | **APPROVED, narrow scope** | Approves collection, selector, naming and provenance verification only. It explicitly says it is **not** approval of Criterion 7 as satisfied, ran no tests, and does not establish a parity pass. It also warns that its provenance note is not a complete clean-room inventory. No additional C7 acceptance requirement is imposed by this review. |

## Status-report corrections and open boundary

The original C7 status report's factual evidence values matched, but its current-tense “satisfied / all-green” conclusion overstated a historical run and its Review Summary overstated review coverage (`plans/review-work-p5-c7-status-s25.md:19–22`; `plans/review-work-p5-c7-status-s25.md` was reviewed in `plans/review-work-p5-c7-status-s25.md`? See review citation above). The subsequent review of the first fix requested the additional provenance, native-required semantics, and approval/rerun qualifications (`plans/review-work-p5-c7-status-fix-s25.md:4–11`). Fix3 makes those corrections and leaves exact-name review and a possible fresh stamp as open questions, not established mandatory steps (`plans/work-p5-c7-status-fix3-s25.md:12–18,78–101`); however, no review of fix3 is recorded in the cited status census (`plans/work-p5-c7-approval-status-s26.md:30`).

The underlying criterion requires the stated `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0` test command to exit 0 and is local-only (`plans/phase5-exit-criteria.md:11`). The C7 evidence records 16 passed and exit 0 at `64fae9b`, but no rerun at current HEAD `e1b9066` is recorded; the INDEX row remains PENDING (`plans/work-p5-c7-approval-status-s26.md:17–20,31`). Thus an APPROVED review of a report or file inventory should not be presented as a Criterion 7 approval.

## Bottom line

The latest C7 file-inventory review is **APPROVED** with no required changes; the latest approved
status-report review is **APPROVED** for fix2, also with no remaining changes. Earlier status reviews
were **CHANGES_REQUESTED** on the stale-HEAD/overbroad-summary and provenance/semantics/scope issues;
fix3 addresses the latter but remains unreviewed. The approved mapping review is explicitly narrow,
and none of these review verdicts constitutes criterion-level C7 approval.
