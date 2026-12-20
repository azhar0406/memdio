# P5 exit-criteria text vs status table alignment (s26)

**Task:** Compare the live Phase 5 exit criteria with `plans/work-p5-exit-table-s26.md` and record
text/result mismatches. **Mode:** Read-only comparison; no source, criteria, decision, evidence, or
table files were changed. No tests, builds, benchmarks, or Git mutations were run. This report is the
only file written.

**Sources:** `plans/phase5-exit-criteria.md` (criteria 1–16, lines 5–20; six deferred items,
lines 22–29) and `plans/work-p5-exit-table-s26.md` (status table, §2; summary, §1). The table is
timestamped 2026-12-17T12:54:17Z at `e1b9066`; cited findings describe that report's recorded
state, not a newly executed test or CI query.

## Findings

### 1. Criterion 11 is counted PASS while its full proof is still conditional/unverified — substantive mismatch

- The criterion text at `plans/phase5-exit-criteria.md:15` requires **both** the no-`ImportError`
  grep and the parity tests above to pass.
- The table's summary counts criterion 11 among the 14 locally proven criteria
  (`plans/work-p5-exit-table-s26.md:49`); its row labels it **“PASS (local) — condition met, not
  re-approved”** (`:77`).
- But the same row cites conditional approval and a CHANGES_REQUESTED status review. More directly,
  `plans/work-p5-c11-conditional-check-s25.md:52–60` says only the grep component passes and the
  full criterion remains **CONDITIONAL / UNVERIFIED** pending independently validated parity tests.
  Its exact-name review is **CHANGES_REQUESTED** and identifies reporting the full C11 status as
  conditional/unverified (`plans/review-work-p5-c11-conditional-check-s25.md:3,18–30`).
- **Alignment correction:** retain the grep sub-check as PASS, but do not count full criterion 11
  as proven/PASS until the full-proof condition is resolved and supported. Recompute the 14/16
  proven-local summary accordingly (at most 13, absent another basis for C11).

### 2. C2 row attaches G11 as a “Gap” despite the report concluding there is no C2 gap — labeling mismatch

- Criterion 2 is local-only and requires the single `cargo test --locked --test byte_parity`
  command (`plans/phase5-exit-criteria.md:6`).
- The table correctly marks C2 PASS, but its Gap cell says `G11 (macOS not required by criterion
  text)` (`plans/work-p5-exit-table-s26.md:68`). G11 itself says C2 is PASS, the missing macOS leg
  belongs to C13/matrix completeness, and there is **no closing condition for C2** (`:264–270`).
- **Alignment correction:** remove G11 from C2's gap field or relabel it as a non-blocking scope
  clarification, not a C2 gap.

### 3. G11 cites the wrong source line for criterion 2 — citation mismatch

G11 points to `plans/phase5-exit-criteria.md:9` as criterion 2's text
(`plans/work-p5-exit-table-s26.md:266–269`), but criterion 2 is at line **6**; line 9 is criterion
5 (`plans/phase5-exit-criteria.md:6,9`). The local-only evidence is still accurately stated, but
the citation should be corrected to `:6`.

## Items that align (not mismatches)

- Criterion 13 requires a green CI matrix across every claimed target; the table marks it
  BLOCKED and records missing run artifacts/no successful complete run (`plans/phase5-exit-criteria.md:17`;
  `plans/work-p5-exit-table-s26.md:79`).
- Criterion 16 requires a manual review plus approved and recorded dispositions; the table marks it
  BLOCKED/PENDING and records open deviations, unanswered user decisions, and an incomplete review
  (`plans/phase5-exit-criteria.md:20`; `plans/work-p5-exit-table-s26.md:82,150–175`).
- C12 is marked local PASS **and separately unapproved/pending sign-off**, not represented as an
  approved exit result (`plans/work-p5-exit-table-s26.md:53,55,78,177–180`). The later closure
  inventory confirms a recorded historical local PASS but explicitly does not approve C12 overall
  or claim a fresh run (`plans/work-p5-c12-closure-s26.md:11–16,38–41`). This distinction between
  evidence result and approval is not itself a text/table mismatch.
- Criteria 14's local fixture/artifact check is appropriately not described as a benchmark-host
  run (`plans/phase5-exit-criteria.md:18`; `plans/work-p5-exit-table-s26.md:80`).

## Conclusion

The primary status mismatch is C11: the table includes it in its PASS/proven-local total even
though the full criterion remains conditionally unverified in the cited status evidence. Two
additional alignment defects are the placement of G11 in C2's Gap cell despite G11 saying there is
no C2 gap, and G11's off-by-three source-line citation. Other cited blockers (C13 and C16) and the
separation of C12 evidence PASS from approval status align with the criterion text and the table's
own explanations.
