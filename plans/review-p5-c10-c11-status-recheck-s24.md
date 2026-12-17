# Review — P5 C10/C11 status re-check (s24)

**Verdict: CHANGES_REQUESTED.** The re-check's central verdict is correct — no status drift, C10/C15
PASS, C11 grep PASS with the full criterion CONDITIONAL / UNVERIFIED — and I reproduced every
headline claim live. But the artifact contains four factual errors (two swapped C6/C7 labels, an
invented evidence filename, a miscounted file set, and a misread exit value) that a status re-check
should not carry.

## What verifies

- **C10:** live `grep -rn '_PyMC' … | grep -v 'DSP'` → raw rc 1, negated exit 0; evidence file
  `c10-no-pymc-grep.txt` (447 B, 18:45Z) records the same. PASS, no drift.
- **C11a:** live `grep -n 'except ImportError' memdio/core/encoder.py` → rc 1 / negated 0;
  `encoder.py` 11,060 B, mtime 2026-12-16 12:49:57Z — unchanged; evidence file matches.
- **C11 full criterion:** CONDITIONAL / UNVERIFIED matches the APPROVED verify fix
  (`review-p5-c10-c11-c15-verify-fix-s24.md`, "C11's ECC-grep component is reported PASS while the
  full criterion is CONDITIONAL / UNVERIFIED"). The fix report is 9,923 B as cited.
- **C15:** set equality reproduces — PARITY.md lists 6 test files, 4 match `test_*parity*.py`, all
  4 on disk, no extras; `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → rc 1. PASS.
- **Drift table (§5):** every row reproduces — greps unchanged, encoder.py size/mtime unchanged,
  the four test-file mtimes (locator/loader 03:27Z, native 18:55Z, matrix 12:49Z) all as stated,
  c12 toolchain fix `cargo test --locked` = 115 tests (29+72+5+8+1) exit 0 at 07:46Z
  (`work-p5-c12-toolchain-fix-s24.md:136`).
- **§6 verdict** ("no status drift detected") is the right conclusion.

## Required changes

1. **§3 table, C6 row — wrong subject and invented filename.** The row says "DSP parity" with
   `c6-dsp-parity-s24.txt (name per fix report)`. Criterion 6 (exit-criteria L10) is **Loader
   contract**, and the fix report (L74) names **`c6-loader-pipeline-parity-s24.txt`** — which
   exists. `c6-dsp-parity-s24.txt` exists nowhere. Fix both the label and the path.
2. **§3 table, C7 row — swapped subject.** The row says "loader pipeline parity" with
   `c7-optout-leg-s24.txt`. Criterion 7 (L11) is the **Opt-out/fallback leg**; "loader pipeline
   parity" belongs to C6. The two rows' subjects are exchanged (the filenames are right).
3. **§2, "All three `test_*parity*.py` files".** There are **four** on disk
   (`test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`,
   `test_native_python_byte_parity.py`, `test_parity_native_locator.py`). Say four — or cite the
   glob's actual expansion.
4. **§2, c10 evidence "Recorded: raw exit 1".** The evidence file records
   `Exit code: 0 (expected: inverted grep found no matches)` — the *negated* exit, not the raw 1.
   §3's c11 wording ("Recorded: exit 0") is correct; make §2 match it.

## Minor notes

5. The §3 "evidence files exist (verified: …)" list omits C6's file entirely — a consequence of
   defect 1; with the corrected filename the list closes to six criteria.
6. §3's "consistent with provenance (HEAD 64fae9b, manifest `dbaf5a1d…`)" is accurate for the
   pre-freeze captures but does not mention that the frozen final state is `b3944c7e…` and that
   c4–c8 captures predate it (established by the C11 evidence inventory). One clause would keep
   the two artifacts consistent.
7. §2's "test_cookie_parity_matrix.py — not present (typo excluded)" is an odd aside; harmless but
   unexplained.

*Read-only review; greps, set computation, mtimes and hashes re-run once each.*
