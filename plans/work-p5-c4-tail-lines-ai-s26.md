# P5-C4-TAIL-LINES-AI-S26 — last 5 lines of both C4 evidence files

**Task:** record the last 5 lines verbatim of both C4 evidence files.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| File | Size / lines | SHA-256 |
|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B / 34 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B / 34 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

(Paths under `phase5-results/`.)

## Last 5 lines (L30-L34) of `USE_RUST0`

```
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

## Last 5 lines (L30-L34) of `USE_RUST1`

```
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

The two tails are identical line for line. All lines end with a single LF; there are no trailing blank lines after L34.

## Result

Both files end with the required-test-set list and the skip-policy PASS verdict; the last 5 lines are identical between the two files.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-tail-lines-ai-s26.md` | created (this report) |
