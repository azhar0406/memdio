# Review — P5 C8 ready-check fix2, session 24

**Verdict: CHANGES_REQUESTED.** The revised document removes the unsafe recipe and substantially improves provenance, but one explicit test-set distinction from the prior review is still missing.

## Required change

- In `plans/work-p5-c8-ready-check-fix2-s24.md:17–32`, explicitly distinguish the **CI red-leg step** from both the historical full-file C8 red run and CI's four-file parity step. `.github/workflows/parity.yml:121–155` runs only `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` for the CI red leg, not the entire native test file or either 1 MiB case. State that the full-file observation applies to the historical C8 red run, while the separate CI parity step selects both 1 MiB cases. This was explicitly required by `plans/review-p5-c8-ready-check-fix-s23.md:7`.

## Verified

- Neither test ID contains the selector substring; historical C8 evidence invokes the complete native test file and contains its 1 MiB case. The CI parity step invokes both files. The unsafe fixed-path deletion recipe is absent from the revised document, and the content-preserved snapshot and binary provenance qualifications are retained.
- `scripts/phase5_verify.sh:127–154` still accepts arbitrary nonzero red-leg failures, as the revised document notes. No tests, benchmarks, source edits or Git mutations were performed.
