# Review — P5 retrieval-v4 tests R (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-tests-retrieval_v4-r-s26.md` (3,944 B / 81 lines; SHA-256
`fc519985b7b2dace877d22a1295349684031432b25b61ecb496b95794858d5f2`) against the live module,
AST, and Git identity. The assigned count and size are correct; one helper-class description needs
correction.

## Required change

**Correct report `:56` from “nested helper storage class” to “module-level helper class.”**
`FakeStorage` begins at `tests/test_retrieval_v4.py:10` with column offset zero in the module body;
it is not nested inside another class or function. Its four methods are nested in the class, but that
does not make the class itself nested. The conclusion's neutral “helper `FakeStorage` class” at `:81`
is already accurate.

## Independently verified

- `tests/test_retrieval_v4.py` is tracked and clean, **9,751 B / 233 LF-terminated lines**, SHA-256
  `61bc38298c0210da6488e7eda3dabd2c05891aec31a84e3c1a11e898627a8343`, Git blob
  `c2690c1a2eca3433ee500f5014240e2a48ad4bec`.
- AST confirms exactly **12** test functions, all top-level, at every listed line. Nine have no
  parametrization. The other three are at L171, L195, and L216 with the exact reported decorators at
  L170, L194, and L215 and two literal cases each. Static expansion is therefore **9 + 3×2 = 15**.
- `sem` at L127 is nested in the L122 test, `_seed_control_storage` at L158 is a module-level helper,
  and `FakeStorage`'s methods at L11/L18/L22/L26 are not tests. No test classes or additional nested
  tests exist.

Collection was not rerun. No test bodies, builds, benchmarks, network calls, source edits, evidence
edits, or Git mutations were performed. Only this review file was written. `memdio search` succeeded.
