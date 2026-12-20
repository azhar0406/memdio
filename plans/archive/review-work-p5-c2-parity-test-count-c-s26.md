# Review — P5 C2 parity test count C (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c2-parity-test-count-c-s26.md` (2,562 B; SHA-256
`69d17ece31f75fbb8b80c04c6d68e55b0aa7dbd764ca553a32d696f519d2fff0`) against the live matrix
module and C2/C4/C7 evidence. The assigned count itself is correct.

## Required changes

1. **Fix the arithmetic/grouping at report `:47–49`.** AST enumeration gives **nine** `test_p_*`
   functions (P-C06 has separate corruption and malformed functions) plus **three** other named
   functions: `test_mc3m_framing_byte_identical`, `test_mem3_signal_normalization_pinned`, and
   `test_no_numeric_tolerance_predicates`. Replace the contradictory “10 … + 2” text—which then
   lists three names—with **9 + 3 = 12**, or define a different coherent grouping.

2. **Narrow or substantiate the C2/C4 required-set claim at report `:50`.** The explicit
   `Required-test set (12 collected via --collect-only -q, all executed and passed)` occurs in the
   two C4 artifacts at `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt:27` and
   `...USE_RUST1.txt:27`. No C2 `phase5-results/c2*.txt` artifact contains that required-set/12-test
   statement; C2's final artifact records the 72-test Rust byte-parity run. Cite C4 only, or provide
   an exact C2 citation supporting the broader wording.

## Independently verified

- The live file is 526 lines / 22,337 B, tracked and clean, with the reported SHA-256 prefix. All 12
  names and start lines at report `:34–45` match AST and textual enumeration.
- Anchored and unanchored static counts both return 12. The reported collect-only result is
  consistent with that static inventory; no collection or test command was rerun for this review.
- The C7 evidence records `16 passed`, consistent with 12 matrix + four determinism functions.

No test bodies, collection commands, builds, benchmarks, network calls, source edits, evidence
edits, or Git mutations were performed. Only this review file was written. `memdio search` succeeded.
