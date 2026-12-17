# Phase 6 Execution Sequence Audit (session 23)

**Date:** 2026-12-17 · **Mode:** READ-ONLY audit.
**Purpose:** Produce a dependency-ordered execution sequence for Phase 6 C1–C6, based on current plans, readiness, and prep docs.

---

## 1. Execution Sequence (DAG)

The sequence follows a hybrid model: a parallel "bootstrap" round followed by sequential verification gates.

### Round 1: Parallel Bootstrap
These chunks are independent and modify disjoint file sets. They can be executed in any order or concurrently.

| Chunk | Owner | Target File Set | Blockers / Prerequisites |
|---|---|---|---|
| **C1** | Dev A | `docs/README.md` (new), `docs/history/legacy-plans/*` | None (Ready). |
| **C2** | Dev B | `GEMINI.md` (muted), `memdio-issues.md`, `README.md` (perf table) | User rulings on Q2 (`memdio-issues`) and Q5 (`README` sourcing). |
| **C3** | Dev C | `plans/README.md` (new), `plans/archive/*` (leaf moves) | Manifest refresh (Current count: 236 files). |

### Round 2: State Correction
Gated on the completion of the root and plans restructuring.

| Chunk | Owner | Target File Set | Blockers / Prerequisites |
|---|---|---|---|
| **C4** | Dev D | `plans/phase-plan.md` (supersession addendum), stale-claim docs | **Completion of C1, C2, C3.** Must verify new live tree layout before applying claim fixes. |

### Round 3: Audit Trail
Gated on all intended moves and content fixes.

| Chunk | Owner | Target File Set | Blockers / Prerequisites |
|---|---|---|---|
| **C5** | Dev E | `plans/reference-manifest.txt`, `plans/archive/CONSOLIDATION-SUMMARY.md` | **Completion of C1, C2, C3, C4.** Needs the final `git mv` list to produce the manifest. |

### Round 4: Final Verification
The terminal gate for the consolidation phase.

| Chunk | Owner | Dev F | Blockers / Prerequisites |
|---|---|---|---|
| **C6** | Dev F | Read-only runs of §3 acceptance checks. | **Completion of C1–C5.** Must prove `FAIL delta = 0` against the 86-failure baseline. |

### Deferred: Ops Docs
| Chunk | Owner | Target File Set | Blockers / Prerequisites |
|---|---|---|---|
| **C7** | Dev G | `docs/release/*`, `scripts/doc_drift_sweep.py` | **External Gate:** Phase 1 release + D-001 resolution + plan approval. |

---

## 2. Critical Blockers Summary

| Blocker ID | Associated Chunk | Description | Status |
|---|---|---|---|
| **B-C2-RULING** | C2 | Missing user rulings for `memdio-issues.md` (Keep vs Archive) and `README.md` performance table sourcing. | **BLOCKING** |
| **B-C3-MANIFEST** | C3 | The C3 move-list has drifted from ~90 files to 236 files. Requires a fresh dynamic regen and human verification. | **BLOCKING** |
| **B-C4-SOP** | C4 | Edit policy for `phase-plan.md` D5 row shifted from in-place rewrite to supersession addendum. | **RESOLVED** (in plan) |
| **B-C6-BASELINE** | C6 | Baseline shifted from 5 FAILs to 86 FAILs. C6 must now verify "no new failures" rather than "absolute zero". | **RESOLVED** (in plan) |
| **B-C7-GATE** | C7 | D-009/E6 release is not a generic gate; requires actual Phase 1 release and D-001 resolution. | **RESOLVED** (in plan) |

---

## 3. Verification Path

To sign off on the consolidation, the following path must be traversed:
`C1, C2, C3` $\rightarrow$ `C4` $\rightarrow$ `C5` $\rightarrow$ `C6` $\rightarrow$ **Sign-off**.

Any failure in C4 (claim correction) or C5 (audit trail) prevents C6 from starting. C7 remains as a separate, gated branch of the project.
