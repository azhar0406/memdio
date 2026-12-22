# Review — P5 C9/C10/C11/C15 recheck fix2 (s25)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` (SHA-256
`29d4ed1d00559dda15d140bffb8ae91b76a10a92bbe46bbae457ba5e196f4802`) read-only against the sole
required change in `plans/review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md`, the carried-forward fix,
`PARITY.md`, live test-file names, and criterion text at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Required change resolved

The replacement C15 block now checks `PARITY.md` readability, uses `nullglob` to require a nonempty
glob, checks every matched file for readability, captures both pipelines' `PIPESTATUS` immediately,
requires every producer status to be zero and both materialized sets to be nonempty, and only then runs
`diff`. This directly closes the upstream-failure/readability hole identified by the prior review.

All reported live observations reproduce independently:

- Four readable glob inputs; `A_status=0 0 0` and `B_status=0 0`.
- Both sets contain exactly `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
  `test_native_python_byte_parity.py`, and `test_parity_native_locator.py`; `diff` produces no output
  and exits **0**.
- `grep -niE 'approximate|approx' PARITY.md` produces no output and exits **1**.
- The failure demonstration also reproduces: a missing-input producer gives `demo_ls_rc=2`, while the
  unguarded process-substitution comparison gives `demo_diff_rc=0`, validating why the new gates matter.

The scope statement is accurate. `PARITY.md` cites `test_codec_determinism.py` at L62/L150/L184/L186 and
`test_rust_dsp_cross_language.py` at L20/L46; the four-name claim is explicitly parity-name-filtered, not
an assertion about every test filename in the document.

## Carried-forward results

Fresh read-only predicate checks also reproduce C9 raw grep exit **1**, C10 first-grep/filter exits
**0/1**, and C11 raw grep exit **1**, with all scoped inputs readable. The report properly preserves C9
and C10 as local predicate observations and full C11 as **CONDITIONAL / UNVERIFIED** with G1–G6 still
open; it does not claim a test run or fresh criterion-level approval.

No required changes. No source, evidence, plan input, or Git state was modified; no test, build, or
benchmark was run. This review file is the only file written.
