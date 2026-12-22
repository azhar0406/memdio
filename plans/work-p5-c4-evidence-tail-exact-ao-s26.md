# P5-C4-EVIDENCE-TAIL-EXACT-AO-S26 — lines 25-34 of both C4 evidence files

**Task:** quote lines 25-34 verbatim of both C4 evidence files.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| File | Size / lines | SHA-256 |
|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B / 34 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B / 34 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

(Paths under `phase5-results/`.)

## Lines 25-34 of `USE_RUST0`

```
# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
# the string "skipped" does not appear anywhere in the run output.
# Required-test set (12 collected via --collect-only -q, all executed and passed):
#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

## Lines 25-34 of `USE_RUST1`

```
# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;
# the string "skipped" does not appear anywhere in the run output.
# Required-test set (12 collected via --collect-only -q, all executed and passed):
#   test_p_c01_c0_empty, test_p_c02_c1_single_byte, test_p_c03_c2_block_aligned,
#   test_p_c04_c3_random, test_p_c05_c4_clean, test_p_c06_c4_corruption,
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

L25 contains an em dash (`—`, U+2014). The two ranges are identical line for line. All lines end with a single LF.

## Result

Lines 25-34 are identical in both files: the PASS result with 12 passed / 0 skipped, the 12-name required-test set, and the skip-policy PASS verdict.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-evidence-tail-exact-ao-s26.md` | created (this report) |
