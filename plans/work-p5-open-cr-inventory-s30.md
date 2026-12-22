# Open CR inventory — s26/s27 review files (read-only, s30)

Captured 2026-12-18 at HEAD `e1b9066` (phase5-parity); verdicts re-read from each review's `**Verdict:**` line; no fixes applied, no other file edited; all six are CHANGES_REQUESTED.

## 1. plans/review-work-p5-c2-l61-100-bo-s26.md — CHANGES_REQUESTED (:3)
- Target: `plans/work-p5-c2-l61-100-bo-s26.md` (:5).
- Required (:11-15): correct the “whole file is pure ASCII” claim at target `:21` and `:122` —
  L1 holds one U+2014 em dash; only L61–L100 are pure ASCII; rest of conclusion may stand.

## 2. plans/review-work-p5-c8-red-l61-120-bo-s26.md — CHANGES_REQUESTED (:3)
- Target: `plans/work-p5-c8-red-l61-120-bo-s26.md` (:1; quotes `c8-red-leg-scratch-venv.txt`).
- Required (:15): empty-line census incomplete — lists 7 empty lines (L62/L68/L75/L77/L95/L109/
  L117) but L102 is empty too (8 total); add L102 to the list and the byte-exact section.

## 3. plans/review-work-p5-c10-l1-9-bm-s26.md — CHANGES_REQUESTED (:3)
- Target: `plans/work-p5-c10-l1-9-bm-s26.md` (:7).
- Required (:7): at target `:52,74-75` distinguish the first grep (exit 0, two DSP matches) from
  the filtered pipeline (`grep -v` → 1; pipeline → 1; negated command → 0); the evidence records
  the pipeline exit, not a first-grep exit of 1.

## 4. plans/review-work-p5-c11-conditional-s26.md — CHANGES_REQUESTED (:3)
- Target: `plans/work-p5-c11-conditional-s26.md` (:7).
- Required 1 (:7): at target `:19,24,28` drop “all C4–C8 approved / re-issue is the only gap” —
  the cited C7 review approves only the narrow mapping (`review-p5-c7-mapping-verify-s23.md:3-4`);
  the prior review demands final-state C4–C8 evidence + G6 grep captures
  (`review-p5-c10-c11-status-recheck-fix-s24.md:11-13`; `work-p5-c11-test-evidence-s24.md:169-180`);
  attribute the exit table's condition-met line to that table; address the provenance/scope gap.
- Required 2 (:8): reconcile the handoff — submitted summary/detail name an unrelated
  snapshot-pairing fix; report the actual C11 deliverable and its findings.

## 5. plans/review-work-p5-c12-l91-107-bo-s26.md — CHANGES_REQUESTED (:3)
- Target: `plans/work-p5-c12-l91-107-bo-s26.md` (:5).
- Required (:10-12): at target `:37` change the final separator line `L101` → `L103`; single-`#`
  lines are L91/L94/L98/L103 (L101 is a PREVIOUS-CANONICAL-FILE line); quotation needs no change.

## 6. plans/review-work-p5-c14-l221-275-bl-s26.md — CHANGES_REQUESTED (:3)
- Target: `plans/work-p5-c14-l221-275-bl-s26.md` (:5).
- Required (:11-13): at target `:237` fix the census path — `review-p5-c14-fixture-census-s25.md`
  does not exist; intended record is `review-work-p5-c14-fixture-census-s25.md` (add `work-`);
  quotation and measurements otherwise stand.
