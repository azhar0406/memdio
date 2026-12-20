# P6 C2 Q5 — README state and approved draft edits (s26)

**Task:** Confirm whether the live README contains the Q5 banner and list the required edit from
the approved draft.
**Mode:** Read-only inspection of `README.md` and Q5 planning/review records. No source, plan,
decision, or evidence input was edited; no Git mutation or benchmark was run. This report is the
only write.

## Live README state

At this capture, `README.md` is **353 lines**, **13,663 bytes**, SHA-256
`0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`. It contains zero
`UNVERIFIED` occurrences and zero occurrences of the proposed banner's opening phrase. The live
performance section still has the heading at line 18, a blank line 19, the table beginning at line
20, five unchanged data rows through line 26, and the original single-run provenance footnote at
line 28. Thus **the banner is absent**.

This matches the previous direct live report, `plans/work-p6-c2-q5-readme-state-s26.md:8–25`.

## Required edits in the approved Q5 draft

The approved checklist is `plans/phase6-c2-q5-perf-table-options-fix-s24.md`. Its specific banner
proposal is §3.1, lines 217–264. The review,
`plans/review-p6-c2-q5-perf-table-fix-s24.md:3–16`, says the checklist was **APPROVED** and confirms
the in-window placement, no README edit at review time, and the projected 353-to-358 line change.
The approved draft prescribes:

1. **Insert five lines only**: the following four-line blockquote and one trailing blank line,
   between the original blank line 19 and table header line 20 (inside the authorized README L18–26
   scope):

   ```markdown
   > UNVERIFIED — these are single-run development figures; no qualifying
   > provenance (host, n, date, IQR or raw artifact) was identified in the repo
   > for any row. Phase 4 results report median+n measurements for different
   > operations (codec/semantic micro-benchmarks) and do not source these figures.

   ```

2. Preserve all existing performance rows and the L28 footnote byte-for-byte; they shift down by
   five lines. Do not replace or remove the five values, make an after-table insertion around L27,
   or add a `1.3x` claim (`phase6-c2-q5-perf-table-options-fix-s24.md:235–264`).
3. Expected change: pure insertion with no deletions, `git diff --numstat` of `5 0`; README would
   become 358 lines and have a new hash. Required post-edit checks are listed in the approved
   checklist §3.3; this read-only task did not run them or make the edit.

## Decision boundary

The approved review approves the **analysis/checklist**, not the implementation or a user ruling.
The checklist itself states Option B is a recommendation pending the Q5 user decision
(`phase6-c2-q5-perf-table-options-fix-s24.md:11–17,217`). The governing execution plan labels the
choice as a user decision at `plans/phase6-execution-plan.md:201`. Accordingly this report records
the live absence and the draft's required change; it does not treat approval of the draft as
authorization to edit `README.md`.
