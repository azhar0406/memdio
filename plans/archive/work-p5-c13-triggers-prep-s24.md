# P5 C13 CI Triggers and Matrix Review Prep (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY.
**Purpose:** Provide verifiable facts about the GitHub Actions `parity.yml` workflow to support the review of Criterion 13.

---

## 1. Workflow Triggers

The `.github/workflows/parity.yml` workflow is triggered by the following events:
- `push`: Every push to the repository.
- `pull_request`: Every pull request created or updated.
- `workflow_dispatch`: Manual triggers via the GitHub Actions UI or API.

**Implication:** Any push to the `phase5-parity` branch automatically initiates a new run of the parity matrix.

---

## 2. Parity Matrix Dimensions

The workflow uses a matrix strategy to verify parity across multiple operating systems, Python versions, and Rust implementations.

### 2.1 Matrix Axes
| Axis | Values | Total Permutations |
|---|---|---|
| **OS** | `ubuntu-latest`, `macos-latest` | 2 |
| **Python Version** | `3.11`, `3.12`, `3.13`, `3.14` | 4 |
| **Rust Implementation** | `0` (Python-only), `1` (Rust-native) | 2 |
| **TOTAL** | | **16 cells** |

### 2.2 Toolchain Requirements
- **Rust:** Locked to version `1.85.0` via `dtolnay/rust-toolchain@stable`.
- **Python:** Dynamic based on the `python-version` matrix axis.

---

## 3. Artifact Retention and Evidence

Based on the workflow definition and the `work-p5-c13-ci-triggers-audit-s24.md` analysis:

- **Runs:** A single `workflow_run` is identified by a unique Run ID.
- **Jobs:** Each of the 16 matrix cells corresponds to a unique job within that run.
- **Artifacts:** Evidence is gathered by querying the GitHub REST API for the run's `conclusion` and the status of its 16 constituent jobs.
- **Missing Evidence:** The `c13-parity-ci-run.json` file and its associated `ci/<run-id>/matrix-jobs.json` are the required durable evidence for C13. Their absence in `phase5-results/` means C13 is currently unproven.

---

## 4. Summary for Reviewer

1. **Triggers:** Push/PR/Dispatch $\rightarrow$ Verified.
2. **Complexity:** 16 cells (2 OS $\times$ 4 Py $\times$ 2 Rust) $\rightarrow$ Verified.
3. **Toolchain:** Rust 1.85.0 $\rightarrow$ Verified.
4. **Artifacts:** Required JSONs (Run + Jobs) are missing from the results directory $\rightarrow$ Verified.
