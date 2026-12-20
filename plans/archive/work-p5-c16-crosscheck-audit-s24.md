# P5 C16 Crosscheck — Rejected Recommendations and Citation Guard (s24)

**Purpose:** prevent downstream plans from treating the rejected prescriptions in the first C16
crosscheck as governing requirements. This is a read-only audit of
`plans/work-p5-c16-crosscheck-s24.md` and its review,
`plans/review-p5-c16-crosscheck-s24.md` (**CHANGES_REQUESTED**). It does not decide the D3/D5
issues, select an option, or alter the criterion.

## Governing rule

`plans/phase5-exit-criteria.md:20` requires **no divergent shipped path or unapproved exception**;
the proof is a manual code-path review plus approved `decisions.md` entries for intentional
deviations, recorded in Phase 5 evidence. That criterion does **not** prescribe an E6 number,
approve an exception, or make an exception the only route to C16 closure. The crosscheck's
recommendations are proposals in a review marked CHANGES_REQUESTED, not new acceptance criteria.

## Rejected or superseded prescriptions

| Crosscheck text / location | Do not cite downstream as a requirement | Correct treatment after review |
|---|---|---|
| “Required Action” to add an approved D3 entry and mark ledger APPROVED, `:267–274`; “Immediate” E6 instruction, `:278–296`; repeated E6 future steps/status, `:374–392` | **Do not treat “add approved E6” as mandatory or pre-authorized.** Do not copy its proposed title/description/rationale, set an APPROVED ruling, mark the ledger approved, or invent a vote ID. | The review RC2 says D3 may resolve by **(a)** corrective parity fix plus verification, **(b)** reviewed finding of no divergence, or **(c)** a **separately user-approved** exception. Only path (c) needs an explicitly authorized decision entry and evidence; record nothing before actual authorization. C16 remains pending while facts are unresolved. |
| D3 rationale that both sides reject corrupt input through zlib, `:169–177,253–265,280–289` | **Do not assert universal rejection, a proven different `Ok(String)`, or that “substantive semantics are APPROVED by N2.”** These statements were based on inaccurate control-flow descriptions, not a valid same-input result. | Review RC1 requires current Rust/Python full- and partial-block paths, callers, CRC-before-ECC order, conditional zlib behavior, and relevant tests to be analyzed independently. Report unproven results as risks. `PARITY.md:43` N2 requires same-stage accept/reject and identical bytes on acceptance; it does not authorize a difference. |
| “Python appends [the trailing partial block] verbatim” / “both do not attempt correction,” `:158–175` | **Do not repeat these as accurate behavior or infer parity from them.** | Rust invokes `decode_block` on a partial block and preserves a data prefix on error (`memdio-rs/src/lib.rs:166–195`); Python slices up to 255 bytes and takes `block[:223]` (`memdio_rs/__init__.py:163–178`). Their caller and CRC/zlib paths matter. Establish behavior with a valid same-input example or a reviewed no-divergence proof. |
| Status tables count D1/D4 as active undocumented deviations, `:14,38–54,78–87,242–249,307–322` | **Do not carry forward the stale active-deviation counts or their PASS/FAIL classifications.** | The review RC3 notes the primary review retracts D1 and rescinds D4 despite stale headings; D1 is a retracted framing claim, D4 is a pre-H8 condition. Reconcile current summaries to evidence. Do not infer D1 proves all-path byte equivalence. |
| D5 is “intentional, not forbidden” and “does not block,” `:48–49,76–87,209 onward,240,249,304–305,348–352,365–370` | **Do not cite the crosscheck as having established that native-only exports are outside C16 or exempt.** | The primary review is truncated in D5. Per review RC3, establish current PyO3 export and caller scope first; classify D5 only from that evidence. If unresolved, mark unfinished, not exempt or confirmed deviation. |
| E2/H8 is OPEN because H8 “has not landed,” `:64–74` | **Do not cite the crosscheck's stale E2 claim as current implementation status.** | Review RC3 identifies `sincos_poly` in live Rust and Python sources; distinguish implementation presence from whether the required parity evidence and ledger bookkeeping are complete. Do not infer all H8 obligations or E2 closure from symbol presence alone. |
| D2 FFT grid numbers `:130–150` and older status repetition | **Do not use the crosscheck's wrong `480/1024` bin and `46.875 Hz` values.** | Review RC4 gives corrected values for 960 samples at 48 kHz: NumPy rFFT 481 bins at 50 Hz; Rust pads to 4096 points, 2049 nonnegative bins, about 11.71875 Hz. Keep classification distinct from user approval. |
| D2 N1 is treated as a general approved exception / “no decisions.md entry needed,” `:354–359` | **Do not state that N1 authorizes arbitrary differences or substitutes for an approved deviation entry.** | Preserve the actual scope of the parity classification and decision records. The review requires distinguishing documented classification from user-approved decision and applying criterion 16 to intentional shipped deviations. |
| “Manual review recorded PASS” / “D3 alone blocks C16,” `:307–322,340–360` | **Do not rely on the summary table as a current criterion verdict or complete blocker census.** | The primary C16 artifact exists but is truncated at D5 and has no complete register/conclusion. Review D3 and D5 evidence, reconcile D1/D4/H8, and report C16 **PENDING** until the criterion is established. |
| Instruction to add a note to the truncated `c16-divergence-review.md` and classify D5 by assertion, `:300–305` | **Do not edit/append to the truncated primary review or use the proposed wording to close D5.** | The later completion plan uses a companion completion, preserves the original, re-anchors findings to current HEAD, and leaves D5 unfinished absent caller-scope evidence. See `plans/work-p5-c16-completion-plan-s24.md` and its review. |

## Approved review corrections to carry forward

`plans/review-p5-c16-crosscheck-s24.md` requests four correction areas. These are review
requirements for any later C16 analysis, unlike the rejected E6 prescription above:

1. **D3:** accurate partial/full-block control flow and caller analysis; no assumed output or
   universal rejection; unresolved outcomes remain risks pending valid evidence.
2. **Remedy neutrality:** distinguish corrective fix, reviewed no-divergence result, and separately
   user-approved exception; do not prefill a ruling or treat N2 as authorization.
3. **D1/D4/D5/H8:** reconcile status to primary/source evidence, establish D5 scope, identify stale
   E2 bookkeeping, and preserve ruling IDs and scope.
4. **Numbers/provenance:** use corrected D2 values, cite the actual current paths/lines, and state
   the source review's recorded HEAD versus the assessment HEAD. The crosscheck review referred to
   `c1ec536` → `64fae9b`; the later approved completion plan was verified at `387ac31`. A new report
   must re-anchor again to its own capture HEAD.

## Safe wording for downstream documents

> The s24 C16 crosscheck was reviewed **CHANGES_REQUESTED**. Its proposed mandatory E6 approval is
> rejected: E6 is not pre-authorized and an exception is not the only resolution. D3 remains an
> evidence question; D5 scope remains to be established. Corrective parity verification, a reviewed
> no-divergence finding, or a separately user-approved exception are distinct paths. C16 stays
> pending until current evidence supports the criterion.

**Read-only:** only this audit note was written; no source, evidence, decisions, ledger, or Git state
was modified. No tests or benchmarks were run.
