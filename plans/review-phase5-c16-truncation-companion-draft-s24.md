# Review — P5 C16 truncation companion draft, s24

**Verdict: CHANGES_REQUESTED.** The original and cited hashes reproduce, but the draft carries unsupported corruption and criterion claims into the proposed companion.

## Required changes

1. **Separate helper corruption results from full-frame observations** (`plans/phase5-c16-truncation-companion-draft-s24.md:218–232`). The cited probe records corruption of a 255-byte ECC helper input and clean full-frame round trips; it does not demonstrate that a corrupt full frame is rejected by fallback while native repairs it. Both shown full-frame callers check payload CRC before ECC (`memdio-rs/src/lib.rs:549–555`, `memdio_rs/__init__.py:365–370`). Remove the asserted full-frame observation or support a precisely specified same-frame experiment with evidence, and retain the CRC-valid reachability question as open. Do not run the probe without authorization.
2. **Correct the criterion and D4 scope** (`:162,324–329,340,348–351`). Criterion 16 requires *no divergent shipped path* as well as approved, recorded intentional deviations; a confirmed shipped divergence is not harmless merely because intent is unproven. Keep C16 pending for unresolved facts without saying failure requires intentional **and** shipped. For D4, distinguish the disproved silent-substitution allegation from the existing fail-loud `except ImportError` in `memdio/core/multichannel.py:139–154`; do not treat the encoder-only C11 grep or H7/H8 authorization as proof of all relevant paths. Preserve the historical pre-H8 claim as unverified unless separately sourced (as required by `review-p5-c16-deviation-disposition-s24.md`).

## Verified

Original `phase5-results/c16-divergence-review.md` is byte-identical to HEAD, 15,496 bytes, 243 newlines and an unterminated final line; SHA-256 is `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`. All seven full hashes cited in the draft match their files. The draft retains A–H, the authorization gate, source-attribution caveat and pending disposition; repair-plan fix2 is not represented as approved. No source/evidence edits, Git mutation, tests, probes or benchmarks were performed.
