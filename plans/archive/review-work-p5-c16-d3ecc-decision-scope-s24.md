# Review — P5 C16 D3-ECC decision scope, s24

**Verdict: CHANGES_REQUESTED.** The note presents O1/O2 without choosing, but repeats material source errors and omits an authorized resolution path and primary-evidence preservation constraint.

## Required changes

1. **Correct D3 control flow** (`plans/work-p5-c16-d3ecc-decision-scope-s24.md:119–128`). Rust's `decode_bytes_with_header` checks CRC before ECC, then uses `ecc.unwrap_or_else(|_| payload.to_vec())`; it does **not** reject an ECC `Err` via `None`. The partial-block `Err` arm keeps the data prefix and returns `Ok`. Python also checks the payload CRC first. Reframe same-input outcomes and N1/N2 classification as open; do not describe a CRC-valid frame as rejected by CRC or infer a confirmed divergence from a hypothetical.
2. **Distinguish demonstrated clean helper divergence from full-frame uncertainty** (`:25–41`). The installed-pair 37-byte clean codeword produces 37 versus 5 bytes, so “only corrupt input exposes the behavior” is false for the public helper. Clean full-frame examples hide it; do not claim that corrupt full-frame behavior is demonstrated without CRC-valid same-input end-to-end evidence. Retain the unbound native-binary/source provenance limitation for all claims about the frozen source.
3. **Restore complete, conditional governance and evidence scope** (`:51–63,100–113,137–145`). Alongside O1, O2 and defer, preserve the reviewed no-divergence finding where supported as a separate possible resolution; do not present O1/O2 as exhaustive for C16. An exception requires explicit user approval, not a preauthorized entry. Qualify O1's tests and source-matched build as path-specific evidence and avoid treating the eleven listed matrix values as the entire cited matrix, which also contains 31, 256 and 500. Keep D1 reconciliation and other separate unresolved items in the closure assessment.
4. **Preserve the original evidence and qualify the approval** (`:104–109,144–156`). Deferral must not direct writing the truncated primary evidence file; the approved completion plan preserves it byte-exact and uses a separately authorized companion. The options review identifies a 134-line version while the current options file has 206 lines, so do not claim its approval establishes all current bytes without version binding; cite the reviewed scope and current limits.

## Verified

O1/O2 mappings, the installed-pair example, no source-matched build recorded, explicit user-approval requirement for an exception, and C16 pending state are supported. No source/evidence edits, Git mutation, tests, build or benchmarks were performed.
