# P5-C13 Workflow Audit (s25)

**Objective:** Re-audit `parity.yml` matrix, artifacts, and steps against the live workflow file.
**Status:** Read-only audit.

## 1. Matrix Analysis
The live `.github/workflows/parity.yml` defines the following matrix:

| Dimension | Values |
| :--- | :--- |
| **OS** | `ubuntu-latest`, `macos-latest` |
| **Python Version** | `3.11`, `3.12`, `3.13`, `3.14` |
| **Rust** | `0`, `1` |

**Total Combinations:** $2 \times 4 \times 2 = 16$ combinations.

## 2. Artifact Uploads
The workflow uses `actions/upload-artifact@v4` with two specific upload steps:

### 2.1 Failure Artifacts (`if: failure()`)
- **Name:** `parity-failure-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`
- **Paths:**
    - `tests/parity_vectors/`
    - `pytest-logs/`
- **Retention:** 7 days.

### 2.2 Result Artifacts (`if: always()`)
- **Name:** `junit-${{ matrix.os }}-py${{ matrix.python-version }}-rust${{ matrix.rust }}`
- **Paths:**
    - `junit.xml`
    - `pytest-logs/`
- **Retention:** 7 days.

## 3. Critical Path Steps (Last-Mile Controls)
The workflow includes specific controls for the "red-leg" (Rust-absent) scenario:
- **Positive Control:** Verifies that the `native-present` control passes when `MEMDIO_USE_RUST=0` is NOT set and `MEMDIO_PARITY_REQUIRE=1` is set.
- **Negative Control:** Verifies that the `red-leg-negative-control` log does not contain "ERROR collecting" or "ModuleNotFoundError", ensuring tests are actually executed and not skipped due to missing modules.

## 4. Conclusion
The live `.github/workflows/parity.yml` remains consistent with the required parity matrix. All artifacts are correctly named using matrix identifiers, and the a-posteriori evidence paths (`junit.xml`, `pytest-logs/`) are correctly specified for retrospective audit.
