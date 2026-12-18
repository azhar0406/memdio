# P5-TESTS-RUNFILTER-P-S26 — test functions in `tests/test_run_filter.py`

**Task:** count, live and read-only, the test functions in `tests/test_run_filter.py`, and record the
file size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. `pytest` was deliberately **not**
invoked in this task (no import, no `--collect-only`), so no byte code was written.
**Capture:** 2026-12-17T15:31:45Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **6** (all top-level module functions) |
| **Pytest cases once collected** | **11** (6 functions, 3 of them parametrized) |
| Test classes | 0 |
| `@pytest.mark.parametrize` decorators | **3** |
| Async tests | 0 |
| **File size** | **3,670 bytes** / **77 lines** |
| Module-level fixtures | 1 — `dataset` (plain `@pytest.fixture`, `:8–15`) |
| Module docstring | 1 — `"Targeted benchmark selection and CLI wiring without LLM calls."` (`:1`) |
| `assert` statements | 14 (static count) |

This file is the one case where **function count ≠ case count**: 6 functions collect to **11** cases
because three functions carry `parametrize` decorators (2 + 2 + 4 extra cases). Both figures are
reported so neither is mistaken for the other.

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/test_run_filter.py` |
| **Bytes** | **3,670** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **77** (`wc -l` = 77; `len(bytes.splitlines())` = 77; ends with a newline, LF only, no CR) |
| SHA-256 | `4a6b427037a97086e35429c63cbaef87837180733254c75119a2e2a3f61da64a` |
| MD5 | `413775b6063c1875d21ba91c832888e7` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `38e8784` 2026-09-10T19:07:23+05:30 `feat(benchmark): add question-type filtering and explicit run IDs` |
| mtime | `2026-12-16 12:27:45.466325762Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.760102388Z` (copy-restore artefact — 59 min after the content mtime) |
| Snapshot copies | three byte-identical copies (3,670 B / `4a6b4270…a64a`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

The file ends at line 77 (`test_cli_parses_type_list`) with a trailing newline — not truncated.

## 3. Counting method (three static readings)

1. `grep -n 'def test_' <file>` → **6** matches, at lines 19, 23, 32, 42, 61, 71.
2. `grep -c '^def test_' <file>` (anchored) → **6** — identical to the unanchored count, so every test
   is top-level (this file is not class-based; contrast `tests/test_encoder.py` and
   `tests/test_recall_resilience.py`, where the anchored count is 0).
3. `ast.parse` → **6** top-level `FunctionDef`s whose name starts with `test_`; **0** classes;
   **3** `parametrize` calls; no `async def test_`. Expanding the three parametrized decorators gives
   2 + 1 + 1 + 2 + 4 + 1 = **11** cases.

The module was never imported or collected, so no code in it was executed.

## 4. Test inventory (6 functions → 11 cases)

| # | Function | Lines | Args (fixtures / params) | Parametrize values | Cases |
|---:|---|---|---|---|---:|
| 1 | `test_filter_noop` | 19–20 | `dataset`, `types` | `[None, []]` | **2** |
| 2 | `test_filter_exact_types_preserves_order` | 23–29 | `dataset` | none | 1 |
| 3 | `test_stratified_sample_after_filter` | 32–38 | `dataset` | none | 1 |
| 4 | `test_runner_filters_before_selection` | 42–54 | `dataset`, `monkeypatch`, `capsys`, `selection` | `[{"limit": 1}, {"stratified": 1, "seed": 123}]` | **2** |
| 5 | `test_cli_run_id_precedence` | 61–68 | `monkeypatch`, `flags`, `expected` | `[([], "12345678"), (["--resume","old"], "old"), (["--run-id","new"], "new"), (["--resume","old","--run-id","new"], "new")]` | **4** |
| 6 | `test_cli_parses_type_list` | 71–77 | `monkeypatch` | none | 1 |
| | **totals** | | | | **11** |

- The `dataset` fixture (`:8–15`) returns a fixed four-item list (`question_id` 3, 1, 4, 2 with mixed
  `question_type` values); it contributes no cases of its own but is requested by four tests.
- `test_cli_run_id_precedence` has a **multi-line** decorator (`:57–60`), which is why its function
  line (61) does not follow the previous test's end (54) in strict sequence.
- No test class, no `__init__`, no nested test functions; all helpers live in the imported
  `benchmarks.longmemeval.run` module, not here.

## 5. Corroboration (recorded, not re-executed here)

- `phase5-results/local-evidence.md:171` records `| tests/test_run_filter.py | 11 |` in its per-file
  collected-case table — the live **11 cases** matches (the table counts cases, not functions).
- An earlier report in this session, `plans/work-p5-tests-runfilter-i-s26.md`, recorded 3,670 B, the
  same sha256 prefix `4a6b4270…`, 6 functions and 11 collected (it ran `pytest --collect-only -q`,
  exit 0). This report **re-measured the file live** (size, hash, anchored/unanchored grep, AST with
  decorator expansion) and `pytest` was **not** run here; the agreement is corroboration, not a copy.
- `plans/work-p5-evidence-header-audit-fix-s24.md:860` lists the snapshot copy
  `tree/tests/test_run_filter.py` with the same sha256 `4a6b4270…a64a`.
- Three byte-identical snapshot copies mean the count is the same from any preserved copy.

## 6. Notes and limits

- **Functions = 6; collected cases = 11.** Both are true; the task asks for functions, and the case
  figure is included because `local-evidence.md` and `--collect-only` report 11. A report that says
  only "11 tests" would overstate the function count by five; one that says only "6 tests" would
  contradict the recorded collection.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it. No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so
  default discovery applies if the file is later collected.
- The module docstring and the single `dataset` fixture are not tests and are excluded from the
  function count.
- `assert` total is 14 static occurrences (some tests assert several times per case), not a
  per-case figure.

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log`, and an
in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:31:45Z; values are capture-time.*