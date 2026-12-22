# P5-TESTS-PREF-COMP-Q-S26 — test functions in `tests/test_pref_comparison.py`

**Task:** count, live and read-only, the test functions in `tests/test_pref_comparison.py`, and record
the file size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. `pytest` was deliberately **not**
invoked in this task (no import, no `--collect-only`), so no byte code was written.
**Capture:** 2026-12-17T15:34:04Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **3** (all top-level module functions) |
| **Pytest cases once collected** | **4** (3 functions, one of them parametrized ×2) |
| Test classes | 0 |
| `@pytest.mark.parametrize` decorators | **1** (`test_main_reports_unmatched_ids`) |
| Async tests | 0 |
| **File size** | **2,283 bytes** / **54 lines** |
| Module-level non-test helper | 1 — `record(qid, label, **extra)` at `:10–12` |
| Module docstring | 1 — `"Regression coverage for paired benchmark comparisons."` (`:1`) |
| `assert` statements | 12 (static count) |

**Functions = 3; collected cases = 4.** Both are true: `test_main_reports_unmatched_ids` expands over
its single `parametrize` list of two `(gate_args, verdict)` tuples, so 1 + 1 + 2 = 4.

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/test_pref_comparison.py` |
| **Bytes** | **2,283** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **54** (`wc -l` = 54; `len(bytes.splitlines())` = 54; ends with a newline, LF only, no CR) |
| SHA-256 | `22756acb2967ea2a37ad24194a62a9c62368fc8de5e28fd9c0cde6b6c1ecd1d4` |
| MD5 | `2ed9dc4ba6f7879954a44b68331ff8df` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `771296c` 2026-09-10T19:05:54+05:30 `chore: ignore codebase-memory index, add pref_comparison tool under benchmarks/tools` |
| mtime | `2026-12-16 12:27:45.463325762Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.759744019Z` (copy-restore artefact — 59 min after the content mtime) |
| Snapshot copies | three byte-identical copies (2,283 B / `22756acb…6d1d4`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

The file ends at line 54 (`test_main_reports_unmatched_ids`) with a trailing newline — not truncated.

## 3. Counting method (three static readings)

1. `grep -n 'def test_' <file>` → **3** matches, at lines 15, 27, 41.
2. `grep -c '^def test_' <file>` (anchored) → **3** — identical to the unanchored count, so every test
   is top-level (not class-based; contrast the class-based `tests/test_encoder.py` and
   `tests/test_recall_resilience.py`, where the anchored count is 0).
3. `ast.parse` → **3** top-level `FunctionDef`s whose name starts with `test_`; **0** classes;
   **1** `parametrize` call; no `async def test_`. Module function list is
   `record`, `test_flips_join_by_id_with_duplicate_question_text`,
   `test_error_records_without_question_or_memory_count`, `test_main_reports_unmatched_ids`.
   Expanding the one parametrized decorator gives 1 + 1 + 2 = **4** cases.

The module was never imported or collected, so no code in it was executed.

## 4. Test inventory (3 functions → 4 cases)

| # | Function | Lines | Args (fixtures / params) | Parametrize values | Cases |
|---:|---|---|---|---|---:|
| 1 | `test_flips_join_by_id_with_duplicate_question_text` | 15–24 | — | none | 1 |
| 2 | `test_error_records_without_question_or_memory_count` | 27–36 | — | none | 1 |
| 3 | `test_main_reports_unmatched_ids` | 41–54 | `monkeypatch`, `capsys`, `gate_args`, `verdict` | `[([], "target>=85%  FAIL"), (["--gate","0.5"], "target>=50%  PASS")]` | **2** |
| | **totals** | | | | **4** |

What the three cover:

1. `question_flips` joins paired records **by id** (not by question text), so two records carrying the
   same `question` string but different ids still produce exactly one flip (`a`).
2. Records without a question / without `num_memories_found` are handled: `question_flips` falls back
   to the id, `memories_delta` reports `prefctl_mean = 20`, `prefctl_missing = 1`,
   `delta_mean = -10`, and an all-missing control yields `NaN` (`math.isnan`).
3. `main()` prints unmatched-id counts (`prefctl=1  prefv3=2`) and missing counts
   (`prefctl=2  prefv3=3`) and applies the gate verdict, exercised over both `[]` (85 % gate, FAIL)
   and `["--gate", "0.5"]` (50 % gate, PASS).

The multi-line decorator (`:39–40`) explains why function line 41 does not follow the previous test's
end (36) in strict sequence. The helper `record` (`:10–12`) builds fixtures dictionaries and is not a
test.

## 5. Corroboration (recorded, not re-executed here)

- `phase5-results/local-evidence.md:165` records `| tests/test_pref_comparison.py | 4 |` in its
  per-file table — the live **4 collected cases** matches (the table counts cases, not functions).
- `plans/work-p5-tests-pref-l-s26.md` (earlier s26 report) recorded 54 lines / 2,283 B / sha prefix
  `22756acb…`, **3 test functions** and 4 cases, with a recorded `pytest --collect-only -q` = 4.
  This report **re-measured the file live** (size, hash, anchored/unanchored grep, AST with decorator
  expansion) rather than copying it, and `pytest` was **not** run here; the agreement is
  corroboration, not borrowing.
- `plans/work-p5-tests-pref_comparison-h-s26.md` similarly lists 4 collected test items
  (3 functions after parametrize), consistent with this count.
- `plans/work-p5-evidence-header-audit-fix-s24.md:854` lists the snapshot copy
  `tree/tests/test_pref_comparison.py` with the same sha256 `22756acb…6d1d4`.
- Three byte-identical snapshot copies mean the count is the same from any preserved copy.

## 6. Notes and limits

- **Functions = 3; collected cases = 4.** A report saying only "4 tests" would overstate the function
  count by one; one saying only "3 tests" would not match the recorded collection figure. Both are
  given here.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it. No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so
  default discovery applies if the file is later collected.
- The module docstring and the `record` helper are not tests and are excluded from the function count.
- The `assert` total (12) is a static occurrence count — several tests assert multiple times per case
  (`:21–24`, `:31–36`, `:52–54`) — not a per-case figure; the one parametrized test re-executes its
  three asserts under each of its two cases.

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log`, and an
in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:34:04Z; values are capture-time.*