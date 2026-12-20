# Review — P5 C16 truncation-context note (s24)

**Verdict: CHANGES_REQUESTED.** The note correctly preserves the original and carries forward most approved A–H safeguards, but it omits two material corrections required by the approved completion plan.

## Required changes

1. **Include the corrected D2 FFT numbers in the future-completion instructions.** Require the completion to replace the primary review's erroneous figures with the approved plan §3 values: Python, 960 samples at 48 kHz → 481 bins at 50 Hz; Rust, zero-padding to 4,096 → 2,049 bins at 11.71875 Hz. Cite the approved plan §3 / crosscheck RC4 so those incorrect figures are not carried forward.
2. **Explicitly reconcile the stale E2/H8 exception-ledger claim.** The approved completion review flags the ledger's “H8 has not landed” statement as stale: current Rust and Python sources contain `sincos_poly`. Require the completion to verify this at its capture HEAD and distinguish the stale ledger text from current implementation evidence; do not treat the ledger text as current or as a parity exception. The note mentions D4's pre-H8 rescission but omits this separate ledger correction.

## Verified

The note's source-artifact hash, size and unterminated D5 fragment reproduce. It directs authors to preserve the original and use a companion file, re-anchor all references at actual HEAD, investigate D5 callers/exports, keep D3 open/risk and D5 unfinished pending evidence, map decisions/evidence, keep C16 PENDING with no pre-authorized exception, and provide HEAD/read-only closings. Those parts match the approved plan. The two omissions above are required for an accurate completion checklist.

Read-only review; no source or evidence file changed. Review detail: this file.
