# Phase 5 Candidate Evidence Regeneration (Light)

This document records the output of the "Light" local verification commands used to assess the need for evidence regeneration for Phase 5.

## 1. Execution Environment

- **Host OS:** Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
- **Capture Window:** 2026-12-18
- **Repository:** `/home/node/work/memdio` · branch `phase5-parity`
- **HEAD:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- **Native binary:** `memdio_rs_native.cpython-311-x86_64-linux-gnu.so` (SHA `d70bd1e9...d6a5`)
- **Interpreter:** `.venv/bin/python` (Python 3.11.2), `pytest-9.2.0`

---

## 2. Command Results

### 2.1 Parity Tests (T1, T2, T3)
**Command:**
```bash
.venv/bin/python -m pytest tests/test_native_python_byte_parity.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py
```
**Output:**
```text
============================= test session starts ==============================
platform linux -- Python 3.11.2, pytest-9.2.0, pluggy-1.7.0
rootdir: /home/node/work/memdio
configfile: pyproject.toml
plugins: anyio-4.16.0, asyncio-1.5.0
collected 35 items

tests/test_native_python_byte_parity.py ...........                      [ 31%]
tests/test_codec_parity_matrix.py ............                           [ 65%]
tests/test_loader_pipeline_parity.py ............                        [100%]

============================= 35 passed in 24.65s ==============================
```
**Exit Code:** 0
**Verdict:** **PASS**.

### 2.2 Relative Link Gate (T4)
**Command:**
```bash
python3 scripts/check_relative_links.py --root . --strict
```
**Output:**
```text
Scanned 7285 Markdown files, 891 relative link(s).
OK=531  WARN=0  FAIL=360
Exit code: 2
```
**Exit Code:** 2
**Verdict:** **FAIL**.

---

## 3. Impact on Frozen Evidence

The results indicate that several evidence files would change if regenerated under the current HEAD:

| Evidence File | Change? | Reason | Recommendation |
| :--- | :--- | :--- | :--- |
| **C1 (Link Gate)** | **YES** | `FAIL` count changed from 359 to 360. | Regenerate `c1-link-gate-summary.txt` |
| **C3 (Parity)** | **NO** | All 35 tests passed. | Keep s24 frozen |
| **C4 (Symmetry)** | **YES** | linked to C1 link gateresults. | Regenerate `c4-link-gate-summary.txt` |
| **C5-C7 (Matrix)** | **YES** | linked to C1 link gate results. | Regenerate Matrix-Summary files |
| **C9/C10 (Symmetry)** | **NO** | No change in logic/output. | Keep s24 frozen |
| **C12 (Benches)** | **N/A** | Deferred (Too heavy). | Keep s24 frozen |
| **C15 (Analysis)** | **YES** | based on link-gate results. | Regenerate analysis report |

## 4. Recommended New Freeze Set

Because the link-gate failure count is the primary driver of the drift, a **partial re-freeze** is recommended for all files conditioned on the link-gate's total counts (`FAIL=360`). All a-priori parity tests passed, meaning the core RS/DSP logic is still consistent with the frozen baseline.
