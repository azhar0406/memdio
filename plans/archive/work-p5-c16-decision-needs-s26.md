# P5 C16 — exact user decisions and authorizations needed (s26)

**Purpose:** list the C16 user choices and scope declarations that remain open, with citations.
**Mode:** Read-only review; this report is the only write. No source, plan, decision, or evidence
input was edited; no Git mutation or benchmark was run.

## Current status and citation scope

Criterion 16 requires “No divergent shipped path or unapproved exception remains” and a manual
code-path review plus approved decision-register entries for intentional deviations
(`plans/phase5-exit-criteria.md:20`). The results index still marks C16 **PENDING**
(`phase5-results/INDEX.md:26`). A recent decision brief’s original version received
**CHANGES_REQUESTED** (`plans/review-work-p5-c16-brief-s26.md:3–11`); use its corrective successor
`plans/work-p5-c16-brief-fix-s26.md` for the refined boundaries below. That fix states C16 remains
PENDING and no route is selected, ranked, or pre-authorized (`:10–19`). The citations here identify
what needs user choice or authorization; they do not imply any option is approved.

## Decisions and declarations

1. **Choose the C16 disposition path for the demonstrated D3-ECC divergence, or defer it.** The
   available paths are: **O1**—fix/align the fallback; **O2**—an explicit user-approved exception;
   **Option C**—keep C16 PENDING with a re-check gate; or, where supported by independent evidence,
   a reviewed finding of no divergence. Option C is deferral, not closure or authorization; a
   no-divergence finding must address the demonstrated installed-pair discrepancy rather than
   merely noting that a full-frame example hides it. Sources: neutral paths in
   `plans/work-p5-c16-brief-s26.md:73–77,79–143`; corrected route attribution and deferral boundary
   in `plans/work-p5-c16-brief-fix-s26.md:51–72`; approved scope-fix catalogue
   `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:208–227`.

2. **If O1 is chosen, decide the fallback ECC contract:** should fallback `ecc_decode` also perform
   error correction, or remain strip-only? This is a user-owned contract choice; either changes
   documented behavior. O1’s slice correction applies conditionally to valid short final codewords
   of 33–254 bytes; it must not be applied to full 255-byte blocks. Malformed-tail/rejection and
   corruption cases need separate specification and evidence before claiming parity. Sources:
   `plans/work-p5-c16-brief-s26.md:79–101`; precision/caveat in
   `plans/work-p5-c16-brief-fix-s26.md:21–49`.

3. **If O2 is chosen, cast an explicit user vote on the exact exception scope.** The exception must
   describe the strip-only/no-correction and partial-codeword-length difference, state that both
   implementations are exposed under the same public name, identify the applicable N1/N2 scope,
   and state the treatment or references for D3 and D5. E7/E8 are illustrative labels only; neither
   exists as a C16 entry. An implementer or supervisor cannot approve this exception unilaterally.
   Sources: `plans/work-p5-c16-brief-s26.md:103–123`; options draft
   `plans/work-p5-c16-decision-options-s24.md:76–101`; approved scope fix
   `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:158–173`.

4. **D3 boundary: authorize/require the evidence and then classify it against N1/N2.** The needed
   evidence is a CRC-scope check and a valid same-input CRC-valid frame with a short corrupt final
   RS block; only then can the two stacks’ behavior be classified. Do not infer an answer from a
   hypothetical or from a CRC-mismatching frame. Keep D3 separate from the demonstrated D3-ECC
   public-helper difference. Sources: `plans/work-p5-c16-brief-s26.md:186–220`; corrected Rust
   control-flow issue in `plans/work-p5-c16-brief-fix-s26.md:31–49`; approved scope fix
   `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:257–270,296–298`.

5. **D4 historical claim: ground it in historical source/commit evidence, or withdraw it.** The
   current shipped-path check indicates fail-loud behavior and does not itself substantiate the
   historical pre-H8 silent-substitution assertion. Sources:
   `plans/work-p5-c16-brief-s26.md:224–247`; corrected status in
   `plans/work-p5-c16-brief-fix-s26.md:80–87`; disposition status
   `plans/work-p5-c16-deviation-disposition-fix-s24.md:208`.

6. **D5 API-scope declaration: classify the native-only exports as internal/harness utilities or
   shipped public API.** The declaration must identify its basis and be matched with evidence:
   harness-only requires a recorded boundary; shipped API requires a reviewed, surface-specific
   equivalence/contract matrix and source-matched results, or an authorized documented scope
   decision. Do not use the “N3 = harness-only” label as authority; the corrected brief flags that
   label mismatch. Sources: `plans/work-p5-c16-brief-s26.md:251–285`;
   `plans/work-p5-c16-brief-fix-s26.md:108–126`; disposition status
   `plans/work-p5-c16-deviation-disposition-fix-s24.md:209`.

## Separate authorization / closure work—not another behavioral option

- **Evidence companion:** the primary C16 review is truncated; completing it requires a separately
  authorized companion, and the primary review must remain preserved. This is an authorization to
  do documentation work, not a choice between O1 and O2. Sources:
  `plans/work-p5-c16-brief-s26.md:56–60,299–303` and approved scope fix
  `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:307–316,331–337`.
- **Other open work:** D1 records still need reconciliation; the D3-ECC probe is from the installed
  pair and needs a source-matched rebuild before attributing its outcome to frozen source. These
  are evidence/reconciliation requirements, not additional user-selected codec contracts.
  Sources: `plans/work-p5-c16-brief-s26.md:65–69,151–182,289–303` and
  `plans/work-p5-c16-brief-fix-s26.md:40–49`.
- No single item, including an O1 fix, an O2 exception, or deferral, establishes C16 PASS; all
  applicable items and evidence must be resolved through an authorized route
  (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:313–316`).

## Bounded decision-ledger check

At this report’s read, `decisions.md` contains no C16-named line (bounded search of its 206 lines).
The `ecc|exception` matches are in the unrelated H7/H8 decision block (`:127–156`) and C12 MSRV
exception (`:190–206`); neither records a C16 choice. The bounded method and its historical capture
are also documented in `plans/work-p5-c16-brief-fix-s26.md:98–106,138–147`. This supports saying
that no C16 choice/exception is recorded in the checked ledger—not a claim about records outside
that file.
