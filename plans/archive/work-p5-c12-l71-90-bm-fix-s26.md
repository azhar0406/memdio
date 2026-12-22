# P5-C12-L71-90-BM-S26 Verification Report (fixed)

**Task:** Quote lines 71-90 verbatim of `c12-rust-verification-loop.txt`.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks. Only this report file written.

**Fix:** applies the one required change from `plans/review-work-p5-c12-l71-90-bm-s26.md` (CHANGES_REQUESTED):
L87 was garbled in the prior report; the whole 20-line block is re-copied programmatically from the live
file below, so no line is hand-transcribed. Fix capture: 2026-12-18T06:07:29Z UTC, HEAD `e1b9066`.

**File identity (live):** 6,875 B, 107 LF-terminated lines, sha256
`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked and clean.

## Verbatim Extraction
The lines 71-90 of `phase5-results/c12-rust-verification-loop.txt` are as follows:

```text
# Output detail:
#   fmt:      no output (clean).
#   clippy:   0 warnings, 0 errors;     Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.41s
#   test:     running 29 tests / running 72 tests / running 5 tests / running 8 tests / running 1 test / running 0 tests / running 0 tests
#             test result: ok. 29 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.01s
#             test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
#             test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s
#             test result: ok. 8 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.15s
#             test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.16s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#             test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
#   machete:  cargo-machete didn't find any unused dependencies in this directory. Good job!
#   deny:     advisories ok, bans ok, licenses ok, sources ok  (3 non-fatal license-not-encountered warnings for 0BSD/Unlicense/Zlib allowances)
#
# NATIVE BINDING (rebuilt by maturin develop --locked, CPython 3.11)
#   so_path=.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
#   size_bytes=9188200 mtime=Dec 17 07:46
#   build_id=Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   wheel: memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl (built by maturin 1.16.0)
```

## L87 (the corrected line), explicitly

L87 is 174 bytes including its final LF (173 content bytes) and reads:

```text
#   d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5  ../.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
```

## Conclusion
Lines 71-90 of `phase5-results/c12-rust-verification-loop.txt` are recorded verbatim; the programmatic
check after writing confirms all 20 lines match the live file exactly, including L87.
