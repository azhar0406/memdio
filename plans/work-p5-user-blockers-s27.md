# Phase 5 User-Blocker Brief

This document compiles all outstanding items in Phase 5 that require a **USER decision or action** to proceed. Worker agents are blocked from performing these tasks as they involve mutating remote state (GitHub), handling credentials, or establishing normative specifications (votes/rulings).

---

## 1. Criterion 13: Parity Matrix Validation
**What is Blocked:** The final "PASS" for Criterion 13. Success requires evidence of 16/16 successful job conclusions (Ubuntu/MacOS $\times$ Py 3.11-3.14 $\times$ Rust 0/1) for the current `HEAD` blob.

**Current Status:** **BLOCKED**. The `gh` CLI is unavailable to worker agents (`plans/work-p5-c13-poll-s27.md`), preventing the agent from dispatching runs or polling for completions.

**User Action Options (per `plans/work-p5-c13-unblock-options-s26.md`):**
- **[O2] Queue Management:** Manually cancel stale queued runs to allow the latest Parity run to reach the head of the queue.
- **[O3] Credential Grant:** Grant the read-only Actions credential (A8) to the agent environment.
- **[O4] Workflow Dispatch:** Manually `workflow_dispatch` a fresh Parity run at the approved SHA.
- **[O5] Infrastructure:** Register a self-hosted macOS runner to bypass the hosted runner backlog.
- **[O6] Exception:** Approve a recorded exception for missing matrix cells (reserved for extreme cases).

**Worker Capability:** Workers can only perform **[O1]** (wait/poll for existing runs), but this is currently ineffective without the provided credentials or working `gh` CLI.

---

## 2. Criterion 16: Divergence Resolution (D3-ECC)
**What is Blocked:** Closure of the D3-ECC deviation (divergent control-flow between Rust and Python RS decoding).

**Current Status:** **PENDING**. Awaiting the outcome of Vote `v1797581928` to determine the resolution route.

**User Action Options (per `plans/work-p5-c16-unblock-options-s26.md` $\S$2):**
- **[R1] Code Fix:** Route to align the fallback `ecc_decode` with native semantics. This requires a secondary USER decision (**U2**):
    - **O1-s (Strip-only):** Correct length only; fallback remains strip-only.
    - **O1-c (Add correction):** Fallback performs RS error correction.
- **[R2] Exception:** Authorize a `decisions.md` entry accepting the difference as part of the specification.
- **[R3] Defer:** Explicitly defer the decision to a later phase.
- **[R4] No-Divergence:** Approve a reviewer's finding that the item is not a shipped divergence.

**Worker Capability:** Workers can produce the evidence required for these routes (e.g., the 14-row matrix, malformed-tail cases) once a route is selected and a task is authorized by the supervisor.

---

## 3. Criterion 16: Divergence Resolution (D5)
**What is Blocked:** Closure of the D5 deviation (surface asymmetry).

**Current Status:** **OPEN**. The a-priori scope of the exported functions is unestablished.

**User Action Options (per `plans/work-p5-c16-unblock-options-s26.md` $\S$1, U6):**
- **Declaration:** Explicitly declare whether the functions in question are:
    - **D5-h:** Harness-only (not part of the shipped public API).
    - **D5-s:** Shipped public API (requiring documentation/evidence).
    - **D5-e:** A documented scope decision.

**Worker Capability:** Workers can gather and report "surface facts" (current PyO3 exports) to assist the USER in making this declaration.

---

## 4. Citation Summary

| Item | Primary Reference | Secondary Reference |
| :--- | :--- | :--- |
| **C13 Block** | `plans/phase5-exit-criteria.md` | `plans/work-p5-c13-poll-s27.md` |
| **C13 Options**| `plans/work-p5-c13-unblock-options-s26.md` | $\text{N/A}$ |
| **C16 D3 Route**| `plans/work-p5-c16-unblock-options-s26.md` | Vote `v1797581928` |
| **C16 D5 Scope**| `plans/work-p5-c16-unblock-options-s26.md` | `decisions.md` |
| **General C16** | `plans/phase5-exit-criteria.md` | `plans/work-p5-c16-completion-plan-s24.md` |
