# REVIEW — work-p5-collect-fix-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Both required changes (prior review `review-work-p5-collect-s26.md`, CHANGES_REQUESTED) are resolved

1. **Collect the four acceptance modules (RC1):** Set A is exactly `test_codec_parity_matrix.py`, `test_codec_determinism.py`, `test_native_python_byte_parity.py`, `test_loader_pipeline_parity.py`; the exact command is recorded; count 39, exit 0, with the deprecation warning noted. The earlier 53 is preserved as a separately labeled observation (Set C) for the locator-substituted set. Correct.
2. **Explain the scope ambiguity (RC2):** §1 distinguishes the five-file claimed suite (Set B, `PARITY.md` §4) from the four acceptance modules (§5.2), and §3 states collection is neither execution nor parity-gate acceptance. Correct.

## Independent re-collection (all counts reproduce)

Using `.venv/bin/python -B -m pytest -p no:cacheprovider --collect-only -q` (pytest 9.2.0, Python 3.11.2):

- **Set A (four acceptance modules): 39, exit 0** — per file 12 + 4 + 11 + 12 = 39. Every file's count matches the report's breakdown.
- **Set B (five claimed files): 57, exit 0** (locator adds 18).
- **Set C (earlier report's set): 53, exit 0.**
- All three emitted the same benign `asyncio_default_fixture_loop_scope` deprecation warning and ran no test bodies.

## Citations re-verified

- `PARITY.md:145–153` (§4) lists exactly five claimed modules including `test_parity_native_locator.py`. Correct.
- `PARITY.md:180–185` (§5.2) exit criteria name exactly the four acceptance pytest files (determinism at L184) plus `cargo test --test byte_parity`. Correct.

## Required changes

None. Both prior required changes are addressed and every count, exit code, per-file breakdown and citation reproduces exactly.

## Note (not a defect)

- Counts are collection-time facts; they matched at review time, so they are currently stable.
