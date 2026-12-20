# Review - P6 C4 approved-checklist diff (s24)

**Verdict: CHANGES_REQUESTED.** The main conclusion (the approved `...-fix-s24.md` is the only authoritative execution source; the rewrite chain is blocked) is correct and its six gate items reproduce, but three status claims are wrong or unverified against the live tree.

## Verified live

- `plans/review-phase6-c4-execution-checklist-fix-s24.md` is **APPROVED** - the baseline is correctly called authoritative.
- `review-...-rewrite-s24.md`, `review-...-rewrite-fix-s24.md`, `review-...-rewrite-fix2-s24.md` are all **CHANGES_REQUESTED** - as the doc states for those three.
- The six §3 gate items match `plans/phase6-c4-execution-checklist-fix-s24.md:285-290` verbatim in substance: validator exit 0; Step 0 five results recorded; row-10 no-op logged; edits localised to one 14-line block after L57; row 9 marked resolved by addendum; link checker run/recorded not claimed green.
- `plans/review-p6-c4-consolidated-fix-s24.md` is CHANGES_REQUESTED (the §2.1 citation is real), and it does state the consolidated checklist retains conflicting review-history and validator-path instructions.

## Required changes

1. **`rewrite-fix3` is not CHANGES_REQUESTED - it is unreviewed** (`:17`). No `review-*rewrite-fix3*` file exists; the doc asserts "CHANGES_REQUESTED (following the rewrite-fix chain)" by inference. State it as unreviewed (or cite an actual review) rather than attributing a verdict that was never issued.
2. **The D5 line recheck is not "pending"** (`:52`). `plans/review-p6-c4-d5-line-recheck-fix2-s24.md` is **APPROVED**; the "pending final confirmation of the a-priori map vs the actual file tail" describes the earlier state. Report it as approved (fix2) or drop it from the open-RC list.
3. **"5 pre-simulation results" is a mislabel** (`:24`). The gate item is Step 0's five pre-execution re-grep results (`checklist-fix:286`, prep §8), not simulation results; the simulation is the prep §3.1 self-test (four scenarios). Correct the wording so the five recorded results are not confused with the validator self-test.

## Notes (non-blocking)

- §2.1 cites the consolidated-fix review for the rewrite variants' conflicts; that review covers `work-p6-c4-consolidated-fix-s24.md`, which folds in the rewrite material, so the citation is indirect - the direct rewrite-fix reviews (`...-rewrite-fix-s24.md`, `...-fix2-s24.md`) are the primary evidence.
- The BLOCKED conclusion stands in any case: the approved baseline requires a real D5 authorization record and a non-C5 amendment owner, neither of which exists.
