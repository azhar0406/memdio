# Review — C15 PARITY.md ECC contract test bullet (s27)

**Verdict: APPROVED**

Reviewed: `plans/work-p5-parity-doc-ecc-test-s27.md` (one-line edit to `PARITY.md` §4 adding
`tests/test_ecc_decode_contract.py` to the claimed test targets). Every fact reproduces.

## No required changes

## Verified

- **Edit:** `git diff -- PARITY.md` shows exactly one added line
  (`+- \`tests/test_ecc_decode_contract.py\``) after the `test_parity_native_locator.py` bullet
  and before the `## §5` heading. No other tracked file changed.
- **Hashes:** HEAD `PARITY.md` = `bc324e92…b1ea` (204 L / 14,688 B); worktree =
  `92e07106…1e9e4` (205 L / 14,726 B). Both match the report; delta is +1 line / +38 B.
- **C15 set-equality:** re-ran the exact command from
  `phase5-results/c15-parity-doc-set-equality.txt:2-20` — `SET EQUALITY: PASS`, missing/extra
  both empty. The new test enters `listed` but not the `*parity*` glob intersection, so neither
  direction is affected.
- **Forbidden-wording gate:** `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → no output
  (exit 1, expected).
- **Test file:** `tests/test_ecc_decode_contract.py` is 11,579 B (not 3,419 B as the task
  stated), sha256 `2c1127cc…22dd`, untracked. The report correctly flags this discrepancy.
- **Planning-note logic error:** the report correctly demonstrates that the glob
  `tests/test_*parity*.py` can never match `test_ecc_decode_contract.py`, so the plan's claim
  that adding the test breaks c15 is wrong; the gate passed before the edit too.
- **Scope:** only `PARITY.md` was edited; no source/test/evidence/plan file modified; no git
  mutation or commit.
