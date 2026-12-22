# P5-C7 Status Fix (s25)

**Criterion 7 (Opt-out Leg):** Verification that the pure-Python implementation (without Rust
extensions) maintains parity and determinism.

**Mode:** read-only. Only this file written. No source, plan, decision or evidence file edited;
no Git mutation; no benchmark.
**Capture:** 2026-12-17 — root `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Current Status
**Verdict:** `PASS (evidence re-read; no rerun at current HEAD; narrow review only)`

## Evidence Analysis
- **Primary Artifact:** `phase5-results/c7-optout-leg-s24.txt`
  (1,256 B, 16 lines, tracked, SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`).
- **Command executed (recorded in the artifact):**
  `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
- **Key Metrics (from the artifact):**
  - **Pass Count:** 16 tests passed.
  - **Exit Code:** 0.
  - **State:** Evidence recorded at HEAD `64fae9b`; **no rerun at the current HEAD `e1b9066`**.
    `64fae9b` is an ancestor of `e1b9066` (30 commits behind). Since the evidence capture,
    `tests/test_codec_determinism.py` was modified in `dfdef82` (removed an unused
    `import hashlib`; one line, no behavioral change); no Rust/source change relevant to the
    opt-out leg is known. This is a read-only re-read of s24 evidence, not fresh verification.
- **Verification Logic:** The "opt-out leg" is the case where `MEMDIO_USE_RUST=0`. Running the
  parity matrix and determinism tests in this mode demonstrates the pure-Python fallback stays
  all-green on the tree the evidence was captured from.

## Review Provenance (as it stands)
- **Mapping:** C7 targets the `rust=0` column of the parity matrix.
- **The only review on record** is `plans/review-p5-c7-mapping-verify-s23.md`, whose verdict is
  "APPROVED **for the narrow collection, selector, naming, and provenance verification**. This is
  **not** approval of Phase 5 criterion 7 as satisfied." It predates the s24 evidence file
  (`64fae9b` / 2026-12-17T04:26Z review vs 06:51Z evidence capture).
- **Consequence:** no review has approved the criterion-7 evidence or the PASS conclusion.
  This report re-reads the artifact and its claims readably; it does not upgrade the review.
- **Gap reference:** `plans/work-p5-exit-table-s26.md:73,231` records the same state as gap
  G8 (C7/C8/C4/C12: "evidence re-read; no rerun"; G8 = no HEAD re-execution) and flags the
  narrow-review provenance at line 73.

## Conclusion
Phase 5 Criterion 7 evidence is intact and accurate as a **re-read of the s24 capture**
(16/16, exit 0 at `MEMDIO_USE_RUST=0`, artifact hash-verified). The PASS stands as a
re-verification of existing evidence, **not** as a fresh run at HEAD `e1b9066`, and **no
review has approved the criterion itself** beyond the narrow s23 mapping approval. Closing
the remaining gaps requires a dedicated re-run at the current HEAD and a review of that
rerun (tracked as G8 in `work-p5-exit-table-s26.md`).