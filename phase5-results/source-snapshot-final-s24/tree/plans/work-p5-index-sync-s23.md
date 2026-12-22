# Work report: Phase 5 index sync S23

**Date:** 2026-12-16 UTC  
**Task:** Update `phase5-results/INDEX.md` (criterion presence/status) against current files in `phase5-results/`, using expected evidence names from `plans/phase5-ci-evidence-plan.md`. Only edit `phase5-results/INDEX.md`; no git mutating commands.

## What was done

- Read `plans/phase5-ci-evidence-plan.md` for expected evidence filenames per criterion (S1 naming summary).
- Compared each criterion's expected file(s) to what exists on disk (`ls phase5-results/`).
- Marked presence as PRESENT / PARTIAL / MISSING / UNVERIFIABLE and added notes.
- Updated only `phase5-results/INDEX.md`; left all source/tests untouched.

## Current status of criteria (from `ls phase5-results/`)

| Criterion | Expected file(s) | Present? |
|---|---|---|
| c1 golden vectors stable | `c1-goldens-check.txt` | PRESENT |
| c2 rust byte parity | `c2-byte_parity-{ubuntu,macos}.txt` + logs | PARTIAL (ubuntu only) |
| c3 native/Python byte parity + guards | `c3-native-python-byte-parity.txt` + logs | PRESENT |
| c4 codec matrix | `c4-codec-matrix...` | MISSING |
| c5 determinism | `c5-determinism...` | MISSING |
| c6 loader contract | `c6-loader-contract...` | MISSING |
| c7 opt-out leg | `c7-optout-leg...` | MISSING |
| c8 red leg scratch venv | `c8-red-leg-scratch-venv.txt` | PRESENT |
| c9 no tolerance | `c9-no-tolerance-grep.txt` | PRESENT (not acceptance-grade) |
| c10 no _PyMC authority | `c10-no-pymc-grep.txt` | PRESENT (missing header) |
| c11 no conditional ECC path | `c11-no-conditional-ecc-grep.txt` | PRESENT |
| c12 rust verification loop | `c12-rust-verification-loop.txt` | PRESENT (not green — clippy/machete/deny blocked) |
| c13 CI parity matrix green | `c13-parity-ci-run.json` + jobs | MISSING / UNVERIFIABLE |
| c14 phase 4 schema compatible | `c14-phase4-schema-fixture.json` | PRESENT |
| c15 docs/test filename set equality | `c15-parity-doc-set-equality.txt` | PRESENT |
| c16 no divergent shipped path | `c16-divergence-review.md` | MISSING |

Also present: `local-evidence.md` (part of raw test results).

## Changes made

- Rewrote `phase5-results/INDEX.md`:
  - Fixed missing table rows (e.g., c2 now shows ubuntu-only partial).
  - Corrected "Missing" list: removed false positives like c1/c3/c8/c14/c15.
  - Added a **Summary** section listing entirely missing (c4,c5,c6,c7,c13,c16), needs redo/header (c2, c9, c10, c15), not green (c12), partial (c2, c8).
  - Preserved header metadata (date, branch, mode, naming source, criteria sources).

## Notes

- No source or test files modified; only `phase5-results/INDEX.md` written.
- Criteria 9, 10, 15 lack command/tool-version/host/UTC headers per plan S3 and are marked NOT ACCEPTANCE-GRADE / missing header.
- Criterion 12 raw files exist but fmt/clippy/machete/deny tools are not installed → not proven green.
- Criterion 13 requires `gh` on a machine that can run parity.yml → UNVERIFIABLE here.

## Recommendation

Install `cargo-clippy`, `cargo-machete`, `cargo-deny`, and ensure `gh` is available so criterion 12 and 13 can be verified before closing Phase 5.
