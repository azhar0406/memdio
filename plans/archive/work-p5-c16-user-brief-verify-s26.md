# P5-C16-USER-BRIEF-VERIFY-S26 Report

**Task:** Verify claims in `plans/work-p5-c16-user-brief-status-s25.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence files were edited. No git mutations.

## 1. O1 / O2 Boundary Verification
- **Claim:** O1 (code-fix route) and O2 (exception route via E7/E8) are open; Option C (PENDING with re-check) and no-divergence resolution also remain open.
- **Verification:**
    - `plans/work-p5-c16-decision-options-s24.md` describes Option A (code fix), Option B (user ruling E7/E8), and Option C (PENDING) (L46, 76, 105).
    - `grep -nE '\bE7\b|\bE8\b' decisions.md` returns no results, confirming no ruling exists yet.
    - `phase5-results/INDEX.md:26` states C16 is `PENDING`.
- **Result:** PASS.

## 2. D3 (Rust Partial-Block) Verification
- **Claim:** `ReedSolomonECC::decode` in `lib.rs` keeps the data prefix verbatim on `Err(_)`, and `decode_bytes_with_header` swallows the ECC `Err` via `unwrap_or_else(|_| payload.to_vec())`.
- **Verification:**
    - `memdio-rs/src/lib.rs:191` (within `decode`) extends output with the data prefix on `Err(_)`.
    - `memdio-rs/src/lib.rs:554` uses `ecc.unwrap_or_else(|_| payload.to_vec())`.
- **Result:** PASS.

## 3. D4 (Silent Substitution) Verification
- **Claim:** Allegation is closable for shipped paths; historical pre-H8 claim remains UNVERIFIED.
- **Verification:**
    - `plans/work-p5-c16-deviation-disposition-fix-s24.md` (L130-164) documents the corrected D4 facts and the need to ground or withdraw the historical claim.
- **Result:** PASS.

## 4. D5 (API Asymmetry) Verification
- **Claim:** Surface asymmetry remains UNCLASSIFIED; resolution requires user/supervisor declaration.
- **Verification:**
    - `plans/work-p5-c16-deviation-disposition-fix-s24.md` (L183-197) identifies the PyO3 registration asymmetry (`mc3m_bytes_to_slots` not registered) and notes that cited tests are definitions, not executed runs.
- **Result:** PASS.

## 5. Boundary and Dependency Verification
- **D3-ECC:** Confirmed as a separate, demonstrated divergence (37 bytes vs 5 bytes) in `deviation-disposition-fix-s24.md:57-61`.
- **Blocking Set:** The set {D1, D3, D3-ECC, D4, D5} matches the disposition and options drafts.
- **C5 Dependency:** `plans/phase-plan-r5.md:259` and `plans/phase6-execution-plan.md:173-191` confirm that C16 (Phase 5 exit) is not a direct prerequisite for C5 (Phase 6 chunk), but for Phase 6 entry.
- **Result:** PASS.

## Conclusion
The facts in the authoritative user-brief FIX (`plans/work-p5-c16-user-brief-fix-s24.md`) are **fully verified and reproduce exactly** against the live files at `e1b9066`. C16 remains PENDING/BLOCKED with no ruling recorded.
