# C16 Final Gate Checklist

This document provides a concise checklist of the requirements for the final approval of Criterion 16 (C16).

## 1. Technical Resolution State

| Requirement | Primary Reference | SHA-256 | Status / Verdict |
| :--- | :--- | :--- | :--- |
| **D3-ECC Fix** | `plans/work-p5-c16-status-s27.md` | `b362f650...` | **PENDING** (Vote v1797581928 A chosen; fix and rebuild required). |
| **D3 Divergence** | `plans/work-p5-c16-d3-controlflow-analysis-s27.md` | `6a43afa7...` | **PENDING** (Same-input a-priori example needed). |
| **D4 Grounding** | `plans/work-p5-c16-status-s27.md` | `b362f650...` | **PENDING** (Historical grounding or withdrawal needed). |
| **D5 Scope Fix** | `plans/work-p5-d5-env-probe-s27.md` | `2bfc51dc...` | **PENDING** (Export scope declaration needed). |
| **D5 README Fix** | `plans/work-p5-c16-status-s27.md` | `b362f650...` | **PENDING** (Symmetry fix required). |
| **Parity Quotes** | `plans/work-p5-parity-clauses-quote-s27.md` | `058006ca...` | **DONE** (Verbatim quotes extracted). |

---

## 2. Governance and Documentation

| Requirement | Primary Reference | SHA-256 | Status / Verdict |
| :--- | :--- | :--- | :--- |
| **Decisions / Votes** | `decisions.md` | `ca76a497...` | **DONE** (Vote v1797581928 recorded). |
| **Exception Ledger** | `plans/phase5-exception-ledger.md` | `4d4b97d3...` | **DONE** (E2 status noted). |
| **Companion Report** | `plans/work-p5-c16-completion-plan-s24.md` | `S-N/A` | **PENDING** (Review `plans/review-work-p5-c16-final-approval-s26.md` is CHANGES_REQUESTED). |
| **Original Evidence** | `phase5-results/c16-divergence-review.md` | `f8c77bdc...` | **DONE** (Invariant verified in `plans/work-p5-c16-orig-identity-fix2-s27.md`). |
| **Verification Pre-check**| `plans/work-p5-c16-companion-precheck-s27.md` | `50341257...` | **DONE** (All baseline checks PASS). |

---

## 3. Final Closure Checklist

C16 is not approved until all "PENDING" items are resolved:

- [ ] **Fix and Verify D3-ECC:** Apply code fix $\to$ rebuild `.so` $\to$ verify 14-row matrix and malformed-tail cases.
- [ ] **Classify D3:** Provide same-input a-priori example a-priori or prove no-divergence.
- [ ] **Close D4:** Ground historical claim in commit history or withdraw it.
- [ ] **Settle D5:** Declare and verify the exported scope of `mc3m` functions.
- [ ] **Finalize Companion:** Author and review the completion report for `phase5-results/c16-divergence-review.md`.
- [ ] **Sign-off:** Shift `plans/review-work-p5-c16-final-approval-s26.md` (or successor) to **APPROVED**.
