# P5-C4 Evidence Tail R (s26)

**Task:** Quote the last 10 lines of both C4 evidence files verbatim and compare, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:40:10Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Files

| File | Size | Lines | SHA-256 | Git |
|---|---:|---:|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` (A) | 2,818 B | 34 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | tracked, clean |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` (B) | 2,817 B | 34 | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | tracked, clean |

## Last 10 lines of A (L25–34), verbatim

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

## Last 10 lines of B (L25–34), verbatim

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

## Comparison of the tails

**Identical**: the last 10 lines of A and B are byte-for-byte the same (same PASS result line, same required-test set of 12 names, same skip-policy verdict).

## Whole-file comparison (for context)

`diff A B` differs only in 4 lines, all expected backend differences:

| Line | A (USE_RUST=0) | B (USE_RUST=1) |
|---:|---|---|
| 1 | header `… LOCAL evidence (USE_RUST=0)` | `… (USE_RUST=1)` |
| 2 | evidence-file name `…USE_RUST0.txt` | `…USE_RUST1.txt` |
| 8 | `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 …` | `MEMDIO_USE_RUST=1 …` |
| 21 | `12 passed in 14.66s` | `12 passed in 9.34s` |

Both files record `Exit code: 0` (L23) and the same 12-dot progress line (L20).

## Verdict

Confirmed: tails are identical; the two files differ only in the backend selector, their own filename, and wall-clock duration. No defect.
