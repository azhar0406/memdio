# P5 C16 ECC Probe and Disposition Boundary Note (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY synthesis.
**Purpose:** Compile the technical probe facts and the remaining disposition boundaries for the D3 (Partial-Block) and D3-ECC (Correction-Capability) divergences.

---

## 1. Technical Probe Facts (S24 Static Check)

The following facts are established via the static analysis of the Rust and Python ECC paths.

### 1.1 The D3 Path (Partial-Block Handling)
- **Rust Implementation:** `memdio-rs/src/lib.rs:160-198`. The `while` loop for blocks contains a guard. If the final block is partial, it hits an `Err` branch that is suppressed, effectively keeping the verbatim data prefix but skipping the RS correction for that specific partial block.
- **Python Implementation:** `memdio_rs/__init__.py:163-178`. Similarly appends verbatim data for trailing partials.
- **Verification:** Both implementations avoid correction on trailing partials, but the Rust version has a specific `Err(_)` fallback path in the source that the Python side does not explicitly mirror in the same structural way.

### 1.2 The D3-ECC Path (Correction Capability)
- **Logic:** Focuses on whether the fallback code is intended to only strip the ECC or actually perform error correction on the available bytes.
- **Findings:** The current fallback implementation is essentially "strip-only". Any discrepancy in the *ability* to correct (or the decision to do so) constitutes a different class of divergence than the structural handling of partial blocks.

---

## 2. Disposition Boundaries

### 2.1 D3: The "Partial-Block" Divergence
The disposition boundary for D3 is currently **Open**. 
- **Observation:** Both paths avoid correction on partials.
- **The Gap:** Whether this "shared avoidance" is a genuine parity (S-B) or a shared deficiency (Risk) depends on the required behavior for a "corrupt partial block".
- **Required for Closure:** A valid same-input example of a corrupt final block and a classification under the N1/N2 parity contract.

### 2.2 D3-ECC: The "Correction-Capability" Divergence
The disposition boundary for D3-ECC is **User-Dependent**.
- **Observation:** The fallback is currently strip-only.
- **The Gap:** Whether this is acceptable (S la-plan) or requires an implementation match (O1 path) to provide correction capability.
- **Required for Closure:** A user decision between **Option 1 (Align Implementation to allow correction)** or **Option 2 (Explicitly accept the strip-only difference as an approved exception)**.

---

## 3. Summary of Evidence Line References

| Item | Source File | Line Range | Fact |
|---|---|---|---|
| D3 Rust | `memdio-rs/src/lib.rs` | 160-198 | Partial-block guard and suppressed `Err` fallback. |
| D3 Python | `memdio_rs/__init__.py` | 163-178 | Verbatim append of trailing partials. |
| D3-ECC Logic | `memdio_rs/__init__.py` | 163-178 | No explicit correction logic in fallback. |

**Conclusion:** D3 concerns the *structural handling* of partials (closed as "shared avoidance" if the result is correct), while D3-ECC concerns the *functional capability* of the fallback. Both remain unresolved and block the completion of Criterion 16.
