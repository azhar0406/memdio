# REVIEW — work-p5-c4-hex-e-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently
- **USE_RUST0 identity:** 2,818 B / 34 lines / sha256 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` / blob `46270b042a10f257a6221623ad6e6a1615c42d98`, tracked-clean. Exact.
- **USE_RUST1 identity:** 2,817 B / 34 lines / sha256 `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` / blob `0b56d602425c1a3d287835d11d46760c93f09717`, tracked-clean. Exact.
- **Exactly two C4 evidence files at top level:** confirmed. Exact.
- **C2 review citation:** `plans/review-work-p5-c2-parity-test-count-c-s26.md:19` does name the two C4 artifacts. Exact.

## Required change
1. **Wrong INDEX line number (Cross-check section).** The report says the pair is named in `phase5-results/INDEX.md:12`. Line 12 is the *Rust byte parity* row (criterion 2, `c2-byte_parity-{ubuntu,macos}.txt`). The C4 codec-matrix pair is on row **`:14`** (criterion 4, "Codec matrix (norm pin + MC3M)", `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` + `...USE_RUST1.txt`). INDEX.md is tracked-clean at `dfdef82`, so this is not drift. Change `:12` to `:14` (the pair itself is correctly described).

## Why changes
Both file identities and the "two C4 files" census reproduce exactly, but the cross-check cites a line of INDEX.md that names a different criterion's evidence. A citation that points at the wrong row is a factual error, even though the referenced pair is right.

## Minor notes (not required changes)
- `## Read-only confirmation` says porcelain shows only ` M status.md`; later captures now also show ` M memdio-issues.md`, which is post-capture drift, not a defect of this report.
