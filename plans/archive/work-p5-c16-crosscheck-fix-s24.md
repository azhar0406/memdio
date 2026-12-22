# Phase 5 Criterion 16 — Evidence Crosscheck (s24, FIX)

**Session:** s24
**Date:** 2026-12-17
**Branch:** `phase5-parity`
**Mode:** Read-only planning.

## Executive Summary

**Criterion 16:** No divergent shipped path or unapproved exception remains.

**Requirement (from `plans/phase5-exit-criteria.md` L20):**
> **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**

**Current Status:** ⚠️ **PENDING** — Criterion 16 cannot be satisfied until all intentional deviations have approved entries in `decisions.md` or are explicitly closed as not being deviations.

---

## 1. Manual Review Evidence

**File:** `phase5-results/c16-divergence-review.md`
**Status:** ✅ PRESENT
**Scope:** Python fallback vs Rust native code paths, MEM3/MC3M codec operations, ECC encoding/decoding, Signal processing (FFT, zero-padding, bin resolution), and PyO3 exports.

### Deviations Register (Corrected)

| # | Deviation | Status | Category | Line Reference |
|---|-----------|--------|----------|----------------|
| D1 | MEM3 signal: Rust `encode()` frames no ECC / no zlib | **NOT A REAL DIVERGENCE** | Retracted | c16 L38-77 |
| D2 | MEM3 + MC3M decode: FFT zero-padding / bin resolution differs | **APPROVED (N1)** | Behaviour-equivalent | c16 L80-106 |
| D3 | ReedSolomonECC::decode silent-fallback "trailing partial block" path | **UNDOCUMENTED-DEVIATION** | Severe, load-bearing | c16 L110-175 |
| D4 | Python fallback package silent substitution of `_rs_decode` | **NOT A REAL DIVERGENCE** | Retracted (Pre-H8 version) | c16 L178-... |
| D5 | PyO3 exports not in memdia_rs | **INTENTIONAL DESIGN** | Not forbidden by exit criteria | c16 L...-... |

**Summary of C16 status:**
- ✅ **APPROVED:** 1 (D2)
- ❌ **UNDOCUMENTED-DEVIATION:** 1 (D3)
- ✅ **NOT A REAL DIVERGENCE:** 3 (D1, D4, D5)

---

## 2. Detailed Analysis of the Critical Gap (D3)

### D3 — ReedSolomonECC::decode silent-fallback "trailing partial block" path

**Current State:**
- **Rust:** `memdio-rs/src/lib.rs:160-198` uses a `while` loop for blocks. If the final block is partial, it hits an `Err` branch that is suppressed, effectively keeping the verbatim data prefix without attempting RS correction.
- **Python:** `memdia_rs/__init__.py:163-178` similarly appends verbatim data for trailing partials.
- **Divergence:** While both avoid correction on partials, the Rust implementation has a specific `Err(_)` fallback path described in the docstring (L187-191) that has no explicit Python counterpart.

**Risk Assessment:**
- **Substantive Semantics:** The overall behavior is approved by **N2** (`PARITY.md:43` — reject semantics are structural; error text is not compared).
- **Criterion 16 Violation:** Despite N2 approval, the manual review identifies this as an *intentional deviation* in implementation. Criterion 16 requires that *every* intentional deviation have an approved entry in `decisions.md`.
- **Consequence:** This is a **Critical Risk**. Until a user-approved entry (e.g., E6) is added to `decisions.md`, Criterion 16 is not satisfied.

---

## 3. Governance & Exception Ledger

### Phase 5 Exception Ledger (E1-E5)
Verified against `plans/phase5-exception-ledger.md`:

| # | Exception | Status | decisions.md Entry |
|---|-----------|--------|---------------------|
| E1 | OQ-3 / S2–S3 zlib stream byte parity | **CLOSED** | `v1797096661` L155 |
| E2 | OQ-2 / S6 / R3 signal-array byte parity | **OPEN** | Requires H8 or User Approval |
| E3 | Zero tolerance / no "approximate parity" | **CLOSED** | `v1797096405` L142 |
| E4 | Parity predicate restatement | **CLOSED** | `v1797096405` L142 |
| E5 | Deferred items (Agent37, etc.) | **DEFERRED** | No entry needed for Phase 5 exit |

### Cross-Reference: Deviations vs Ledger
- **D1, D4, D5:** Retracted or not violations.
- **D2:** Approved by N1 classification in `PARITY.md`.
- **D3:** **No match in E1-E5**. This is an unapproved deviation.

---

## 4. Technical Calibration (Numerical Accuracy)

**Correcting previous report (S24) inaccuracies:**
- **FFT Binning:** For a 960-sample segment at 48 kHz:
  - **Python:** `np.fft.rfft` yields **481 bins** with **50 Hz** spacing.
  - **Rust:** Padding to $\ge 4\times$ (typically 4096 points) yields **2049 bins** with $\approx 11.72\text{ Hz}$ spacing.
  - The previous claim of 1024 bins / 46.875 Hz was incorrect.
- **Source State:** Current HEAD is `64fae9b`. The original C16 review was based on HEAD `c1ec536`. The Rust code has been modified since then, but the D3 partial-block logic remains.

---

## 5. Required Actions for Satisfaction

Criterion 16 remains **BLOCKED**. To unblock:

1. **Add approved entry in `decisions.md` for D3** (e.g., E6: "ReedSolomonECC::decode silent-fallback path").
2. **Update `phase5-exception-ledger.md`** to mark D3 as APPROVED.
3. **Rerun C16 verification** to confirm all documented deviations now have corresponding approved entries.

**Note:** No pre-approved exception is assumed. Only actual entries in `decisions.md` count toward satisfying the exit criteria.
