# P5 C16 — Neutral O1/O2 Decision Options Summary (s24)

**Purpose:** concise summary of the two C16 governance paths and the related user decisions.
This note does not select an option, make a ruling, authorize code changes, or close C16.
Source: `plans/work-p5-c16-decision-options-s24.md`, whose review
`plans/review-p5-c16-decision-options-s24.md` is **APPROVED** for that options draft.

## O1 — Align the fallback implementation

- Change fallback `ecc_decode` to match the native behavior for short/partial Reed–Solomon
  blocks, then decide and implement whether the fallback also performs error correction or
  remains strip-only.
- Validate the documented length matrix and corruption cases against the native path. If
  strip-only behavior remains, the correction-capability difference still needs an explicit
  scope/exception disposition; if correction is added, verify matching rejection behavior for
  unrepairable inputs.
- Establish a source-matched native build and preserve its source commit, binary hash, test
  results, and `cargo test --locked` result before attributing a green result to the frozen
  source.

**User decision required:** approve the implementation direction and, specifically, whether the
fallback should add error correction or remain strip-only. Any remaining behavioral difference
must still be resolved under the parity contract; this option is not itself C16 approval.

## O2 — Explicitly accept a documented difference

- Make no fallback code change for the accepted behavior.
- Record a specific user-approved exception in `decisions.md` (E7/E8 as applicable), describing
  the difference, that it ships under the same public API name, the N1/N2 classification/scope,
  and the approved evidence and decision identity.
- Keep D3 (corrupt partial-block behavior) separately open unless the ruling explicitly resolves
  it. Use the reviewed length matrix as the accepted behavior specification and verify the
  relevant shipped paths.

**User decision required:** cast an explicit vote approving the exception and its exact scope.
Implementers or supervisors cannot approve this option unilaterally. It does not waive D3/D5 or
other C16 requirements unless the ruling expressly covers them.

## Decisions and evidence required whichever path is considered

1. **D3:** establish CRC scope for the full-frame path, produce a same-input example of a short
   corrupt final block, and classify the result under N1/N2. No outcome is assumed in this note.
2. **D3-ECC:** choose O1 or O2 and complete its implementation/evidence or user ruling.
3. **D4:** ground the historical claim or withdraw it, and confirm the shipped paths without
   silent substitution.
4. **D5:** user/supervisor must declare whether native-only PyO3 exports are harness utilities or
   shipped public API; then provide evidence matching that declared scope (equivalence evidence
   or an explicit scope decision if shipped).
5. **C16 completion:** resolve D3–D5 and complete the missing evidence-file sections identified
   by the source options draft before scoring C16. The existing binary has no source-matched
   rebuild attribution; do not use it to claim source-matched acceptance.

## Neutral status

O1 is a code-change route with implementation and parity-evidence obligations. O2 is a
user-authorized exception route with documentation and scope obligations. The separate
“Option C” in the source draft is to leave C16 **PENDING** behind a defined re-check gate; it
defers the decision and does not count as either O1 or O2 closure. No option is preferred here,
and no decision or C16 PASS is recorded.
