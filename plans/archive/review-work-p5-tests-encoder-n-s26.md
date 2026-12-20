# Review — P5 encoder test-function count N (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct the assertion-site count in §1 and §6.** The report states “7 plain asserts + 2 `pytest.raises` blocks = 9 assertion sites.” The live AST contains **7 `assert` statements total**. The two `pytest.raises` context managers are not assertion statements/sites; they are exception-check contexts. The report may separately describe 7 assert statements and 2 exception-check contexts, but should not add them together as assertion sites.

## Verified

- `tests/test_encoder.py` is 2,531 bytes / 81 LF-terminated lines, SHA-256 `60397ea7b11c82ab58fd4f22b82bd074a9ecaf23a363e01c3380dcc6f91312d9`, MD5 `73a354dfa3233c07bc3727aa1a5acfb4`, tracked and clean. Commit, mtime, mode and birth-time claims match.
- Static AST confirms nine test methods: two in `TestSimpleEncoder` and seven in `TestBinaryEncoder`; there are no module-level tests, parametrization, or async tests. Listed methods/lines and 1:1 case inference match.
- All three claimed snapshot copies exist and are byte-identical to the live file. The local-evidence table also records nine cases.
- No pytest collection or tests were run for this review.

Only this review file was written. `memdio search` succeeded.
