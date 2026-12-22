# REVIEW — work-p5-c9-verify-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Verified against live files

- **C9 command** `grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` re-run: exit 1, no output. Matches the report and the s25 reference (inner grep exit 1).
- **C10 command** `grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` re-run: exit 1, no output. Matches the report and s25.
- **Reference accuracy:** `plans/work-p5-c9-grep-quick-s25.md` records exactly these two commands with inner-grep exit 1 (and negated exit 0). The report's quotes are faithful.
- **Verdicts:** PASS for both sub-criteria is correct (inverted grep finds no matches → green).

## Required changes

None. Both commands, their exit codes and empty outputs reproduce against the live tree, and the citations of the s25 reference are accurate.

## Note (not a defect)

- The report runs only the inner grep (exit 1); the s25 reference and the criterion use the negated form (`! grep ...`, exit 0). Exit 1 from the inner grep is equivalent evidence, but running the negated form explicitly (as in `phase5-results/c9-no-tolerance-grep.txt` / `c10-no-pymc-grep.txt`) would match the documented command literally. Optional.
