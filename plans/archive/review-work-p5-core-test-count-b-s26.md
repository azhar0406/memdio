# Review — P5 core test count B (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-core-test-count-b-s26.md` (5,494 B / 110 lines; SHA-256
`4f52288b8a004c46a6f2372ea056d99be9ace39de319895f13f32c061b4e807a`) against both live test
modules, their ASTs and Git metadata, `tests/conftest.py`, and the cited C7 evidence.

## Required change

**Correct the matrix file's last-commit timestamp at report `:33`.** Commit
`aa45cb3beddbebb1010c0ca67239b73525e4baba` has author and committer timestamp
**`2026-12-13T01:03:17+05:30`**, not `2026-12-13T01:03:17Z`. Preserve the recorded offset, or
convert it correctly to **`2026-12-12T19:33:17Z`**. The determinism file's `dfdef82` /
`2026-12-17T08:28:07Z` entry is correct.

## Independently verified

- `tests/test_codec_determinism.py` is 222 lines / 7,668 B with the reported SHA-256 and exactly
  four top-level test functions; `tests/test_codec_parity_matrix.py` is 526 lines / 22,337 B with
  the reported SHA-256 and exactly 12. The total is **16**. Both files are tracked and clean.
- Anchored and unanchored textual counts and AST counts agree. Every reported function name,
  start/end line, docstring flag, and top-level-function total (11 and 32) matches. Neither module
  nor `tests/conftest.py` contains classes, async/nested test definitions, parametrized fixtures,
  collection hooks, or `parametrize`; the static function-to-case 1:1 reasoning is supported.
- `phase5-results/c7-optout-leg-s24.txt:1,14,16` contains the exact two-file command,
  `16 passed in 14.72s`, and `Exit Code: 0`, corroborating without rerunning tests.
- The module-docstring summaries and the statement that the files end inside the final test bodies
  are accurate. No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or
  Git mutations were performed. Only this review file was written. `memdio search` succeeded.

The count report needs only the timestamp correction.
