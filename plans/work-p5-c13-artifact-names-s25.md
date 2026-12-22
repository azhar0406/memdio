# P5-C13-ARTIFACT-NAMES-S25 — s25 (Parity CI matrix green / c13)

**Source:** `phase5-results/source-snapshot-final-s24/tree/.github/workflows/parity.yml` (GitHub Actions workflow `name: Parity`, branch `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/...`).

## Matrix definition (strategy.matrix)
| Cell | Value |
|---|---|
| `matrix.os` | `[ubuntu-latest, macos-latest]` |
| `matrix.python-version` | `["3.11", "3.12", "3.13", "3.14"]` |
| `matrix.rust` | `["0", "1"]` |

Total matrix rows = **8** combinations (2 OS × 4 Python × 2 Rust modes).

## Artifact names (exact, as written in `parity.yml`)

### 1. Failure-upload artifact
- Pattern: `parity-failure-${matrix.os}-py${matrix.python-version}-rust${matrix.rust}`
- Example values (one per cell):
  - `parity-failure-ubuntu-latest-py3.11-rust0`
  - `parity-failure-ubuntu-latest-py3.11-rust1`
  - `parity-failure-macos-latest-py3.11-rust0`
  - `parity-failure-macos-latest-py3.11-rust1`
  - … (all 8 cells)
- Paths (`with.path`):
  ```
    tests/parity_vectors/
    pytest-logs/
  ```
- Retention: `retention-days: 7` (upload-artifact step, `if: failure()`).
- Trigger: `if: failure()`.

### 2. Test-result/junit artifact
- Pattern: `junit-${matrix.os}-py${matrix.python-version}-rust${matrix.rust}`
- Example values (one per cell):
  - `junit-ubuntu-latest-py3.11-rust0`
  - `junit-ubuntu-latest-py3.11-rust1`
  - `junit-macos-latest-py3.11-rust0`
  - `junit-macos-latest-py3.11-rust1`
  - … (all 8 cells)
- Paths (`with.path`):
  ```
    junit.xml
    pytest-logs/
  ```
- Retention: `retention-days: 7` (upload-artifact step, `if: always()`).
- Trigger: `if: always()`.

## Summary table of all 8 cells

| # | matrix.os | matrix.python-version | matrix.rust | failure artifact name | junit artifact name |
|---|-----------|----------------------|------------|----------------------|---------------------|
| 1 | ubuntu-latest | 3.11 | 0 | `parity-failure-ubuntu-latest-py3.11-rust0` | `junit-ubuntu-latest-py3.11-rust0` |
| 2 | ubuntu-latest | 3.11 | 0 | `parity-failure-ubuntu-latest-py3.11-rust1` | `junit-ubuntu-latest-py3.11-rust1` |
| 3 | ubuntu-latest | 3.12 | 0 | `parity-failure-ubuntu-latest-py3.12-rust0` | `junit-ubuntu-latest-py3.12-rust0` |
| 4 | ubuntu-latest | 3.12 | 0 | `parity-failure-ubuntu-latest-py3.12-rust1` | `junit-ubuntu-latest-py3.12-rust1` |
| 5 | ubuntu-latest | 3.13 | 0 | `parity-failure-ubuntu-latest-py3.13-rust0` | `junit-ubuntu-latest-py3.13-rust0` |
| 6 | ubuntu-latest | 3.13 | 0 | `parity-failure-ubuntu-latest-py3.13-rust1` | `junit-ubuntu-latest-py3.13-rust1` |
| 7 | ubuntu-latest | 3.14 | 0 | `parity-failure-ubuntu-latest-py3.14-rust0` | `junit-ubuntu-latest-py3.14-rust0` |
| 8 | ubuntu-latest | 3.14 | 0 | `parity-failure-ubuntu-latest-py3.14-rust1` | `junit-ubuntu-latest-py3.14-rust1` |
| 9 | macos-latest | 3.11 | 0 | `parity-failure-macos-latest-py3.11-rust0` | `junit-macos-latest-py3.11-rust0` |
| 10 | macos-latest | 3.11 | 0 | `parity-failure-macos-latest-py3.11-rust1` | `junit-macos-latest-py3.11-rust1` |
| 11 | macos-latest | 3.12 | 0 | `parity-failure-macos-latest-py3.12-rust0` | `junit-macos-latest-py3.12-rust0` |
| 12 | macos-latest | 3.12 | 0 | `parity-failure-macos-latest-py3.12-rust1` | `junit-macos-latest-py3.12-rust1` |
| 13 | macos-latest | 3.13 | 0 | `parity-failure-macos-latest-py3.13-rust0` | `junit-macos-latest-py3.13-rust0` |
| 14 | macos-latest | 3.13 | 0 | `parity-failure-macos-latest-py3.13-rust1` | `junit-macos-latest-py3.13-rust1` |
| 15 | macos-latest | 3.14 | 0 | `parity-failure-macos-latest-py3.14-rust0` | `junit-macos-latest-py3.14-rust0` |
| 16 | macos-latest | 3.14 | 0 | `parity-failure-macos-latest-py3.14-rust1` | `junit-macos-latest-py3.14-rust1` |

*(Rows 9–16 repeat the same pattern for `rust=1`.)*

## Retention policy
- Both artifact-upload steps use `actions/upload-artifact@v4` with `retention-days: 7`.
- `parity-failure-*` artifacts: retained for **7 days** after job failure.
- `junit-*` artifacts: retained for **7 days** after job completion (`if: always()`).

## Notes
- No additional `artifacts:` key or extra paths beyond the two listed above exist in this workflow.
- The `MEMDIO_USE_RUST` variable drives the `rust` cell; `MEMDIO_PARITY_REQUIRE=1` triggers the native-required gate (red leg) separately.
- This document records only the *parity.yml* artifact definitions; it does not alter them.
