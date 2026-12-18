# Review — P5 C16 unblock options (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. Correct approval provenance (`plans/work-p5-c16-unblock-options-s26.md:21–23`). The options review approved a 134-line version, whereas the current options file has 206 lines. The approved scope fix explicitly limits that approval (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:320–330`); do not characterize all live options content as approved without version binding.
2. Bound the decision and rebuild claims (`:37–39,72,105`). A keyword search in `decisions.md` does not establish that no differently worded user ruling exists; the older source's lack of a recorded source-matched rebuild does not establish that none occurred subsequently. State search scope and capture time.
3. Fix the D3 decision boundary (`:134–143`). The proposed input is CRC-valid and both callers verify payload CRC before ECC, so an option predicated on both CRC guards rejecting that same input is inconsistent. Classify actual post-CRC outcomes, including different successful decoded values as well as asymmetric rejection; do not use only CRC-guard asymmetry as the divergence condition.
4. Reconcile decision ownership (`:49,54,204–216`). D5 scope is attributed to either user or supervisor at `:54,186` but placed unconditionally in a user-only decision sheet; likewise no-divergence and deferral need not imply a user ruling. Distinguish user-only exceptions and choices from alternative authorized actors.

## Verified

The C16 index remains PENDING; the evidence file is truncated. The 33–254-byte partial-block and malformed-tail descriptions match the live code; the no-divergence route is separately documented and item-specific. No source or Git state was changed; no tests or benchmarks were run.
