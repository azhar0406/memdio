# P5 C16 user-brief status — corrected fact refresh (s25)

**Purpose:** Correct `plans/work-p5-c16-user-brief-status-s25.md` against
`plans/review-work-p5-c16-user-brief-status-s25.md` (CHANGES_REQUESTED), preserving a neutral
decision boundary and distinguishing live source facts, installed-pair observations, and review
scope.

**Status and authority:** This is a proposed fact-bearing correction, not an approved brief or an
independent review. The original user brief is CHANGES_REQUESTED. The existing brief FIX is the
current proposed correction, but no independent review of `plans/work-p5-c16-user-brief-fix-s24.md`
was located in the reviewed `plans/` inventory; its verify-prep is not a review. This report does
not close all review comments by author assertion, select a route, or make a user decision.

**Read-only scope:** Only this report is written. No source, evidence, decision, or other plan was
edited; no Git mutation, test, build, probe, or benchmark was run. The cited source and artifact
facts are bounded to the reviewed files and captures; absence claims below state their search scope.

## 1. Decision boundary and approval/version attribution

Criterion 16 remains **PENDING/BLOCKED**, not PASS. No route is selected or preferred here.

- **O1 / Option A — code-fix route:** Align fallback `ecc_decode` behavior with the native
  contract. The strip-only-versus-correction contract decision belongs to the user. A developer
  may implement only after the decision; O1 does not create an exception. Its matrix, tests, rebuild,
  and probe are path-specific evidence and do not alone establish D3, D4, D5, D1 reconciliation, or
  C16 PASS (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:126–147`).
- **O2 / Option B — explicit exception route:** A new, explicit user-approved `decisions.md`
  exception must state exact scope and evidence. `E7`/`E8` are proposed identifiers only; neither
  identifier itself constitutes a ruling. A supervisor or implementer cannot approve this route
  unilaterally (`plans/work-p5-c16-decision-options-note-s24.md:28–37`;
  `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:152–169`).
- **Option C — defer:** Keep C16 pending with a defined re-check gate; deferral is not resolution
  (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:177–205`).
- **Separate reviewed no-divergence finding:** The approved scope fix restores this as another
  possible outcome, not merely an aspect of O1/O2. It requires a reviewer-supported finding for the
  relevant shipped path; absence of evidence alone is not a finding
  (`plans/work-p5-c16-completion-plan-s24.md:194–204`;
  `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:208–223`). Preserve the distinction between
  resolving a particular caller path and disproving the separately observed installed-pair helper
  discrepancy.

**Approval is version-scoped:** `plans/review-p5-c16-decision-options-s24.md:3–4` records APPROVED
for a 134-line version of `plans/work-p5-c16-decision-options-s24.md`. The current file is 206
content lines (205 newline-terminated), 9,079 bytes; the approved scope-fix review explicitly notes
this mismatch (`plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:10–11`). Do not attribute
approval of the current 206-line file to that 134-line review. The current file lists A/B/C but does
not explicitly state the reviewed no-divergence route; cite the completion plan and the separately
approved scope fix for that route instead. The current options draft's D3 caller-rejection passage
at `:130–133` is erroneous; the approved corrected scope fix supersedes it
(`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:26–33,231–268`).

## 2. D3 control flow: all caller failure paths and the open question

In the live Rust caller `decode_bytes_with_header` (`memdio-rs/src/lib.rs:541–556`):

1. Bad header parsing returns `None` (`:542–545`).
2. A short buffer returns `None` (`:546–548`).
3. Payload CRC mismatch returns `None` (`:549–552`).
4. Only after the CRC check does it call ECC decode. An ECC `Err` is swallowed by
   `ecc.unwrap_or_else(|_| payload.to_vec())`; this is **not** itself an immediate `None`
   (`:553–554`).
5. The resulting bytes are zlib-decompressed with `.ok()?`; decompression failure can return
   `None` (`:555`). Invalid UTF-8 can also return `None` via `String::from_utf8(...).ok()`
   (`:556`).

The trailing partial-block `Err` arm in `ReedSolomonECC::decode` is correctly described as keeping
the data prefix and returning `Ok`, not rejecting through the caller (`memdio-rs/src/lib.rs:157–198`,
especially `:186–197`). Thus ECC `Err` is not an immediate caller rejection, but later zlib or UTF-8
failure remains a caller failure path. The same-input, CRC-valid D3 outcome remains **open**; do not
say the caller returns `None` only for header/length/CRC, and do not say CRC rejects a CRC-valid
frame. The corrected scope fix requires a CRC-scope check, an actual same-input CRC-valid example,
and N1/N2 classification (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:231–268`).

## 3. D3-ECC, D4, D5, and provenance limits

- **D3-ECC installed-pair observation:** A clean 37-byte partial codeword yielded 37 bytes in the
  Python fallback and 5 bytes native. This demonstrates a public-helper difference for that
  installed pair; it is **not** a source-matched build claim. The `.so` source attribution remains
  unbound without a source-matched rebuild. Clean full-frame examples do not establish corrupt
  full-frame behavior; a CRC-valid same-input end-to-end result remains unshown
  (`plans/work-p5-c16-deviation-disposition-fix-s24.md:31–61`;
  `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:83–120`). Separately, a review of the
  truncation companion draft states that helper corruption does not demonstrate rejection of a
  corrupt full frame; keep that distinction (`plans/review-phase5-c16-truncation-companion-draft-s24.md:3–8`).
- **D4:** The shipped-path silent-substitution allegation is corrected/closable only within its
  checked scope. The current `except ImportError` followed by `raise` is fail-loud; it does not
  establish the historical pre-H8 behavior. Keep that historical claim unverified unless grounded
  in source/commit evidence. Do not use the encoder-only C11 grep or H7/H8 authorization as proof
  about every path (`plans/work-p5-c16-deviation-disposition-fix-s24.md:130–165,208`).
- **D5:** The cited disposition establishes the slot helpers and the limitation that cited tests
  are definitions, not executed output. For actual registered exports, cite
  `memdio-rs/src/lib.rs:712–718` alongside `plans/work-p5-c16-deviation-disposition-fix-s24.md:188–200`.
  Whether native-only helpers are harness utilities or shipped API still needs the relevant
  owner/supervisor declaration and evidence matching that scope. “No current executed run cited” is
  limited to the reviewed evidence; it is not a claim that no such run exists anywhere.

## 4. Decision provenance: bounded search, not a global absence claim

A read-only case-insensitive search of `decisions.md` for `C16`, `D3-ECC`, `D3 ECC`, `ECC`,
`Reed-Solomon`, `partial codeword`, `strip-only`, `E7`, `E8`, `N1`, and `N2` found no C16/ECC
exception or user ruling. The visible `e7c6946a` hit is an unrelated hash/ruling under
`v1797096405` (the parity-predicate wording decision, `decisions.md:127–139`); it is not C16 E7.
This is a bounded search of `decisions.md`, not proof that no differently labelled user ruling
exists in any other record. Therefore say **“no C16 E7/E8 ruling found in this bounded decisions.md
search”**, not “no ruling exists” or “there is no C16 ruling” globally. If making a governance-wide
absence claim later, search and cite the relevant additional decision/vote records with a capture
time. E7/E8 remain proposed identifiers, not accepted decisions.

## 5. Phase 6 gate and C5 dependency

Phase 6 entry requires **both** Phase 1 ending at the release cut *or* the release scope being
explicitly declined, **and** Phase 5 being complete (`plans/phase-plan-r5.md:259,289`). Since C16 is
a Phase 5 exit criterion, unresolved C16 is an **indirect prerequisite** to Phase 6 entry through
Phase 5 completion. However, the Phase 6 chunk DAG has no direct C16→C5 edge: C5 depends on C1–C4,
and C4→C5→C6 (`plans/phase6-execution-plan.md:173–191`). State both facts; do not imply either
that C16 directly gates Phase 6 C5 or that C16 has no Phase 6 relationship.

## 6. Current bounded disposition

- `phase5-results/INDEX.md:26` marks C16 PENDING. The primary `phase5-results/c16-divergence-review.md`
  remains truncated; preserve it byte-exact. A separately authorized companion is required rather
  than writing into that primary file (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:177–205,333–335`).
- Unresolved items include D1 reconciliation, same-input CRC-valid D3 classification, D3-ECC's
  authorized route/evidence or reviewed no-divergence outcome, D4 historical claim grounding or
  withdrawal, and D5 scope declaration with matching evidence. No single path-specific test, O2
  exception, or deferral alone closes the whole criterion
  (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:286–315`).
- No option or scope is chosen here. The C16 status and decision remain pending until the applicable
  evidence is reviewed and any required user ruling is explicitly recorded.

**Required corrections applied:** corrected caller fall-throughs for decompression and UTF-8;
version-bound the options approval and attributed the no-divergence path to the completion plan and
approved scope fix; qualified the unreviewed brief FIX's authority; bounded the decisions search and
separated proposal identifiers from accepted rulings; limited the 37-vs-5 observation to the
installed pair; distinguished helper corruption from unproven corrupt full-frame behavior; and
clarified the indirect Phase 6 gate versus the absence of a direct C16→C5 edge.
