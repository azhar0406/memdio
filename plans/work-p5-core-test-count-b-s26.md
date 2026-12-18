# P5-CORE-TEST-COUNT-B-S26 — test functions in the two codec test modules

**Task:** count, live and read-only, the test functions in `tests/test_codec_determinism.py` and
`tests/test_codec_parity_matrix.py`, and record their names.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build, or test run (`pytest` was deliberately **not**
invoked, to avoid writing `__pycache__`/`.pyc` into the worktree).
**Capture:** 2026-12-17T14:57:36Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Result: 4 + 12 = 16 test functions.**

| File | Test functions |
|---|---:|
| `tests/test_codec_determinism.py` | **4** |
| `tests/test_codec_parity_matrix.py` | **12** |
| **total** | **16** |

Every test is a plain top-level `def test_…()` function: **no** classes, **no**
`@pytest.mark.parametrize`, **no** async tests, **no** nested test functions — so the function count
equals the case count 1:1.

---

## 1. File identity

| Property | `tests/test_codec_determinism.py` | `tests/test_codec_parity_matrix.py` |
|---|---|---|
| Bytes | **7,668** | **22,337** |
| Lines | **222** | **526** |
| SHA-256 | `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` | `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383` |
| Git | tracked, clean (`git status --porcelain` = 0 lines) | tracked, clean |
| Last commit | `dfdef82` 2026-12-17T08:28:07Z | `aa45cb3` 2026-12-13T01:03:17Z |
| Module docstring | "Byte parity and determinism guards for the Python codec implementations." | "Phase 5 P5-C — cross-language codec parity matrix (C0–C6) …" |

## 2. Method and cross-checks

Three independent static readings, all in agreement:

1. `grep -c '^def test_' <file>` → **4** and **12**.
2. `grep -n 'def test_' <file> | wc -l` → **16** across both files (no indented/nested definitions
   exist, so the anchored and unanchored counts are the same).
3. `ast.parse` → top-level `FunctionDef`/`AsyncFunctionDef` bodies whose names start with `test_`:
   **4** and **12**; `ast.walk` finds **0** `parametrize` decorators, **0** classes, and no async test
   functions in either file. `tests/conftest.py` is a fixture module, not a test collector.

The Python **import** of either module was not needed and was not performed.

## 3. `tests/test_codec_determinism.py` — 4 test functions

| # | Function | Lines | Docstring |
|---:|---|---|:---:|
| 1 | `test_ecc_reedsolo_equals_handrolled` | 108–126 | yes |
| 2 | `test_codec_fresh_processes_have_identical_sha256` | 181–186 | yes |
| 3 | `test_bench_ordering_matches_h1_goldens` | 189–202 | yes |
| 4 | `test_native_ecc_matches_both_python_implementations` | 205–222 | no |

The module has 11 top-level functions in total; the other 7 are helpers/fixtures
(no `test_` prefix). File ends at line 222, inside the fourth test's body.

## 4. `tests/test_codec_parity_matrix.py` — 12 test functions

| # | Function | Lines | Docstring |
|---:|---|---|:---:|
| 1 | `test_p_c01_c0_empty` | 287–295 | no |
| 2 | `test_p_c02_c1_single_byte` | 301–304 | no |
| 3 | `test_p_c03_c2_block_aligned` | 310–317 | no |
| 4 | `test_p_c04_c3_random` | 323–329 | no |
| 5 | `test_p_c05_c4_clean` | 335–343 | no |
| 6 | `test_p_c06_c4_corruption` | 349–368 | no |
| 7 | `test_p_c06_c4_malformed_rejected` | 371–381 | no |
| 8 | `test_p_c07_c5_unicode` | 387–391 | no |
| 9 | `test_p_c08_c6_1mib` | 397–403 | no |
| 10 | `test_mc3m_framing_byte_identical` | 409–414 | no |
| 11 | `test_mem3_signal_normalization_pinned` | 453–487 | yes |
| 12 | `test_no_numeric_tolerance_predicates` | 493–526 | yes |

The module has 32 top-level functions in total; the other 20 are helpers/constants accessors
(no `test_` prefix). File ends at line 526, inside the twelfth test's body.

## 5. Corroboration from recorded evidence (not re-executed)

The s24 criterion-7 evidence runs exactly these two files together:

- `phase5-results/c7-optout-leg-s24.txt:1` —
  `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py`
- `:14` — `16 passed in 14.72s`, with `:16` `Exit Code: 0`.

That recorded 16-pass result is consistent with the live 4 + 12 = 16 count. The run was **not**
re-executed here; the agreement is between the static count and a previously recorded run.

## 6. Notes and limits

- This is a count of **test functions**, not of assertions; several tests loop over rows internally
  (e.g. the C0–C6 matrix tests) and assert many times per function.
- Docstrings are present in 3 of 4 determinism tests and 2 of 12 matrix tests; the matrix tests use
  section comments instead. This is a style observation, not a defect for counting.
- No test discovery was triggered (`pytest --collect-only` would import the modules and write byte
  code into the worktree, so it was avoided in this read-only task).

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `stat`, `grep`, `git ls-files`, `git status`, `git log` and an in-memory `ast.parse`
with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T14:57:36Z; values are capture-time.*