# P5 C16 User Decision Brief (s24)

**Date:** 2026-12-17 UTC
**Mode:** Neutral decision briefing. No recommendation provided.
**Purpose:** Present the two primary governance paths (O1 and O2) for resolving Phase 5 Criterion 16 (No divergent shipped path or unapproved exception remains) and the associated required decisions for D3, D4, and D5.

---

## 1. Governance Paths for C16 Resolution

### Option 1 (O1): Align Implementation (Code Change)
This path focuses on eliminating the behavioral difference between the native Rust implementation and the Python fallback.

- **Action:** Modify the fallback `ecc_decode` logic to match native behavior for short/partial Reed–Solomon blocks.
- **Key Decision:** The user must decide if the fallback should also provide error correction capability or remain a "strip-only" implementation.
- **Requirement:** If correction is added, the result must be verified against the native path to ensure matching rejection behavior for unrepairable inputs.
- **Evidence:** Requires a source-matched native build with preserved commit and binary hash.

### Option 2 (O2): Explicit Acceptance (Documentation)
This path focuses on documenting and authorizing the existing behavioral difference as an accepted exception.

- **Action:** No code changes are made to the fallback implementation.
- **Key Decision:** The user must explicitly approve an exception record in `decisions.md` (e.g., E7/E8).
- **Requirement:** The exception must clearly describe the difference, its public API scope, and its classification (N1/N2).
- **Evidence:** The a-priori length matrix must be used as the final specification for the accepted behavior.

---

## 2. Required Decisions for Divergences (D3, D4, D5)

Regardless of whether O1 or O2 is chosen, the following technical gaps must be resolved to satisfy Criterion 16:

### D3 — Reed-Solomon Partial-Block Behavior
- **Status:** Unresolved.
- **Requirement:** Establish a CRC scope for the full-frame path and provide a same-input example of a short corrupt final block. The resulting behavior must be classified under the N1/N2 parity contract.

### D4 — Silent Substitution
- **Status:** Under Review.
- **Requirement:** Ground the historical claims regarding silent substitution or withdraw them. Confirm that no silent substitution occurs in the shipped paths.

### D5 — PyO3 Exports
- **Status:** Pending User Declaration.
- **Requirement:** The user or supervisor must declare whether the native-only PyO3 exports are intended as internal harness utilities or as shipped public API. 
- **Evidence:** Provide equivalence evidence if they are public API, or an explicit scope decision if they are utilities.

---

## 3. Consequences and Blocking Factors

- **C16 Status:** Currently **PENDING**. Criterion 16 cannot be marked as PASS until all intentional deviations (including D3, D4, and D5) have approved entries in `decisions.md` or are explicitly closed as non-deviations.
- **C5 Dependency:** The resolution of C16 is a prerequisite for the final completion of C5.
- **User Action:** User intervention is required to select between O1 (Code Change) and O2 (Exception Acceptance) and to provide the necessary declarations for D5.
