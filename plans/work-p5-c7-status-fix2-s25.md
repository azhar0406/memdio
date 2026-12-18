# P5-C7 Status Refresh (s25) — FIX2

**Task:** Address the two required changes in `plans/review-work-p5-c7-status-s25.md`, corroborated by `plans/work-p5-c7-status-verify-s26.md`, against `plans/work-p5-c7-status-s25.md`.
**Mode:** Read-only. Only this report was written; no source, test, evidence, plan or decision file was edited; no Git mutation; no benchmark; no rerun of the criterion command.
**Capture:** 2026-12-17; root `/home/node/work/memdio`; current HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Criterion 7 (Opt-out Leg):** verification that the pure-Python implementation (without Rust extensions) preserves parity and determinism.

## Current Status

**Verdict:** `PASS` carried forward from the s24 evidence at HEAD `64fae9b` (16 passed, exit 0). **No rerun at the current HEAD `e1b9066`; rerun pending** (recorded as gap G8 in `plans/work-p5-exit-table-s26.md`, and listed among the pending reruns in `plans/work-p5-evidence-tree-s25.md`).

## Evidence Analysis

- **Primary artifact:** `phase5-results/c7-optout-leg-s24.txt` (1,256 B; SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`).
- **Command executed (verbatim, evidence line 1):** `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
- **Key metrics at capture (HEAD `64fae9b`, 2026-12-17T06:51:07Z):**
  - **Pass count:** 16 tests passed (line 14: `16 passed in 14.72s`; 16 progress dots, no skips/failures).
  - **Exit code:** 0 (line 16).
  - **State:** captured at HEAD `64fae9b`; that commit exists and is an ancestor of current HEAD `e1b9066`.
- **Why this is a carry-forward, not fresh verification:** after `64fae9b`, sources under test changed (`memdio-rs/src/dsp.rs`, `lib.rs`, `multichannel.rs`, `tests/_parity_native.py`, plus a non-behavioral import removal in `tests/test_codec_determinism.py` in `dfdef82`). No rerun of the criterion-7 command exists at `e1b9066`, so the PASS is carried forward from the s24 evidence, not re-established.
- **Verification logic:** the opt-out leg is `MEMDIO_USE_RUST=0`; running the parity matrix and determinism tests in that mode demonstrates the pure-Python fallback's correctness at the captured HEAD.

## Review Summary

- **Mapping:** C7 targets the `rust=0` column of the parity matrix (consistent with `plans/phase5-ci-evidence-plan.md:30`, "exactly the `USE_RUST=0` half of the matrix").
- **Verification:** the recorded command matches the proof requirement in `plans/phase5-exit-criteria.md:11` ("Opt-out/fallback leg preserves parity… exits 0. Local-only.") and the evidence shows exit 0 with 16 passed. **However, no review has approved criterion 7 itself on this evidence.** The only C7 mapping review, `plans/review-p5-c7-mapping-verify-s23.md:2–3`, is "APPROVED for the narrow collection, selector, naming, and provenance verification. This is not approval of Phase 5 criterion 7 as satisfied" — and it predates the s24 evidence file.
- **Gap:** an exact-name review of `phase5-results/c7-optout-leg-s24.txt` (or a rerun at current HEAD) is still needed before criterion 7 can be called satisfied rather than carried forward.

## Conclusion

Criterion 7's evidence shows the required command passed (16 passed, exit 0) at HEAD `64fae9b`. At current HEAD `e1b9066` this is a **carry-forward PASS with a pending rerun**, and criterion 7 itself is not yet approved by any review. Both items are open and are not claimed as closed here.
