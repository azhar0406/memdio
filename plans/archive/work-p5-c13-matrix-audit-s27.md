# Criterion 13 Parity Matrix Audit

This document audits the parity testing infrastructure defined in the CI workflow and the parity specification.

## 1. Workflow Matrix (`.github/workflows/parity.yml`)

The parity workflow is defined with a matrix-based job structure.

### 1.1 Job and OS Configuration
**Job:** `parity`
- **Operating Systems:** `ubuntu-latest`, `macos-latest`
- **Python Versions:** `3.11`, `3.12`, `3.13`, `3.14`
- **Rust Toggle:** `0` (Disabled/Mocked), `1` (Enabled/Native)
- **Total Matrix Permutations:** $2 (\text{OS}) \times 4 (\text{PyVersion}) \times 2 (\text{Rust}) = 16$ permutations.

### 1.2 Uploaded Artifacts
The workflow uploads the following artifacts for each matrix permutation:

| Artifact Name | Path / Content | Condition |
| :--- | :--- | :--- |
| `parity-failure-{{os}}-py{{py}}-rust{{rust}}` | `tests/parity_vectors/`, `pytest-logs/` | On failure |
| `junit-{{os}}-py{{py}}-rust{{rust}}` | `junit.xml`, `pytest-logs/` | Always |

---

## 2. Parity Test Suite (`PARITY.md`)

The following tests are identified as the parity-critical suite:

| Test File | Purpose |
| :--- | :--- |
| `tests/test_native_python_byte_parity.py` | Byte-exact parity between native Rust and pure Python. |
| `tests/test_codec_parity_matrix.py` | Validates the parity matrix of encoded/decoded blobs. |
| `tests/test_codec_determinism.py` | Ensures consistent results across repeated calls. |
| `tests/test_loader_pipeline_parity.py` | Checks parity of the full loading pipeline. |
| `tests/test_parity_native_locator.py` | Verifies native extension location/loading. |

**Golden Reference Data:**
- `tests/parity_vectors/codec_vectors.json`
- `tests/parity_vectors/signals.bin`

---

## 3. Criterion 13 Missing Evidence

Based on `plans/phase5-exit-criteria.md` and `plans/work-p5-c13-unblock-options-s26.md`, the following evidence is still missing to satisfy Criterion 13:

1. **C13 State Validation:** A documented set of **16 successful job conclusions** (one for each matrix permutation) for the current `HEAD` commit.
2. **Job URLs:** Direct GitHub Action run URLs proving all matrix permutations passed.
3. **Artifact Logs:** Analysis of `junit.xml` or `pytest-logs` for the current `HEAD` to confirm no regressions in the parity suite.
4. **Consistency Proof:** Verification that the parity-matrix-failure artifacts are empty/non-existent for the current state.

---

## 4. Blocking Status and User Action

The GitHub CLI (`gh` tool) is currently unavailable in the agent environment, blocking the ability to poll for run status or download artifacts.

### Required User Actions:
To unblock this audit, the user must manually perform the following:

1. **Dispatch Workflow:** Trigger the parity workflow via the GitHub UI (Actions $\to$ Parity $\to$ Run workflow) or by pushing a tag.
2. **Verify Completion:** Confirm that all 16 matrix cells (Ubuntu/MacOS $\times$ Py 3.11-3.14 $\times$ Rust 0/1) are green.
3. **Report Result:** Provide the Run ID or a screenshot/log confirming the total pass of the parity matrix.
4. **Cancel Stalled Runs:** If any runs are hanging or failing due to timeouts on specific OS/Python versions, manually cancel them and investigate.
