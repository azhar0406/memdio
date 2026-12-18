# P5-C4-L35-34-BE-S26 (file `work-p5-c4-tail-5-be-s26.md`) — both C4 evidence files end at L34; L30-34 quoted

**Task:** verify both C4 evidence files end at L34 and quote their last 5 lines (L30-34).
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## End-at-L34 verification

| File | `wc -l` | `awk NR` | Final byte | Ends at L34? |
|---|---:|---:|---|---|
| `c4-...-USE_RUST0.txt` | 34 | 34 | `\n` | yes |
| `c4-...-USE_RUST1.txt` | 34 | 34 | `\n` | yes |

Both files have exactly 34 LF-terminated lines, so L34 is the last line and the file ends cleanly (not truncated).

## File identity

| File | Size | SHA-256 |
|---|---:|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |

(Paths under `phase5-results/`.)

## L30-34 of `USE_RUST0` (verbatim)

```
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

## L30-34 of `USE_RUST1` (verbatim)

```
#   test_p_c06_c4_malformed_rejected, test_p_c07_c5_unicode, test_p_c08_c6_1mib,
#   test_mc3m_framing_byte_identical, test_mem3_signal_normalization_pinned,
#   test_no_numeric_tolerance_predicates
# Skip-policy verdict: with 0 skips, the "fail the evidence if any required test is
# skipped" rule does not trigger; this evidence file stands as PASS.
```

The two ranges are identical line for line. All lines end with a single LF.

## Result

Both files end at L34 (34 lines each, LF-terminated). L30-34 are identical in both: the final three required-test names and the two-line skip-policy PASS verdict.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-tail-5-be-s26.md` | created (this report) |
