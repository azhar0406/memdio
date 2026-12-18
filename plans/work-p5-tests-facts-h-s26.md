# P5-TESTS-FACTS-H-S26 — test functions in `tests/test_facts.py`

**Task:** count, live and read-only, the test functions in `tests/test_facts.py`, and record the file
size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test run. `pytest` was deliberately **not**
invoked (not even `--collect-only`, which imports the module and writes byte code), so the existing
`tests/__pycache__/test_facts.cpython-311-pytest-9.2.0.pyc` was not touched.
**Capture:** 2026-12-17T15:14:29Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **8** |
| `@pytest.mark.parametrize` decorators | 1 (`test_recall_routed_without_extracted_facts_uses_raw_memory`, 2 cases) |
| **Pytest cases once collected** | **9** (8 functions: seven × 1 case + one × 2 cases) |
| Test classes | 0 |
| Async tests | 0 |
| Nested test functions | 0 |
| Top-level functions total | 8 (all eight are tests — the file has no helpers at module level) |
| `assert` statements | 17 (static count) |
| **File size** | **3,113 bytes** / **69 lines** |

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/test_facts.py` |
| **Bytes** | **3,113** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **69** (`wc -l` = 69; `len(bytes.splitlines())` = 69; ends with a newline, LF only, no CR) |
| SHA-256 | `110f7c9e17bf24e174d947312f209428a6e391645b5f0a1c5090337f2eb19e3f` |
| MD5 | `685e4191a61aa287bd818543a617856b` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `2eb018b` 2026-12-02T17:19:22+05:30 `feat(benchmark): add V4 protected retrieval, provenance, and preference profile` |
| mtime | `2026-12-16 12:27:45.461325762Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.759554694Z` (copy-restore artefact — 59 min after the content mtime; content and sha are what matter) |
| Snapshot copies | three byte-identical copies (3,113 B / `110f7c9e…9e3f`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

Module docstring: "Tests for the productised memory-intelligence layer (facts + remember/recall)."
Module ends at line 69 with a trailing newline and no truncation.

## 3. Counting method (three agreeing static readings)

1. `grep -n 'def test_' <file> | wc -l` → **8**, matches at lines 7, 17, 24, 30, 43, 49, 56, 67.
2. `grep -c '^def test_' <file>` (anchored) → **8** — same as the unanchored count, so nothing is
   indented/nested.
3. `ast.parse` → top-level `FunctionDef`/`AsyncFunctionDef` bodies whose name starts with `test_`:
   **8**; `ast.walk` finds **0** classes, **0** `async def test_`, and exactly **1** parametrize
   decorator.

Case count: the single parametrize is
`@pytest.mark.parametrize("query", ["How many model kits did I buy?", "When did I buy model kits?"])`
— a literal list of length **2**, so 7 single-case tests + 1 two-case test = **9 collected cases**.
The module was never imported or collected, so no code in it was executed.

## 4. Test inventory (8 functions)

| # | Function | Lines | Args (fixtures) | Decorators | Cases | Docstring |
|---:|---|---|---|---|---:|---|
| 1 | `test_classify_query` | 7–14 | — | none | 1 | no |
| 2 | `test_extract_facts_parses_and_cleans` | 17–21 | — | none | 1 | no |
| 3 | `test_extract_facts_swallows_llm_errors` | 24–27 | — | none | 1 | no |
| 4 | `test_remember_stores_raw_and_facts` | 30–40 | `storage` | none | 1 | no |
| 5 | `test_remember_without_llm_is_plain_store` | 43–46 | `storage` | none | 1 | no |
| 6 | `test_recall_returns_relevant_memories` | 49–53 | `storage` | none | 1 | no |
| 7 | `test_recall_aggregation_prefers_facts` | 56–63 | `storage` | none | 1 | no |
| 8 | `test_recall_routed_without_extracted_facts_uses_raw_memory` | 67–69 | `storage`, `query` | `parametrize("query", [2 values])` at `:66` | **2** | no |

`storage` is the fixture defined at `tests/conftest.py:6–12`
(`@pytest.fixture def storage(tmp_path)` → `StorageManager(base_path=tmp_path/"memdio")`, closed on
teardown), so it contributes no extra cases and resolves for the five tests that request it.

Local closures inside tests (`fake_llm` at `:18`, `:25`, `:31`; `broken_llm` at `:25`) are ordinary
nested functions — none starts with `test_`, so none is a test.

## 5. Notes and limits

- This is a count of **test functions** (8) and of **collected cases** (9); the two differ only
  because of the one parametrized test. A report that says "8 tests" should specify functions, and
  "9" should specify cases.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it.
- No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so default discovery
  applies if the file is later collected.
- Cross-check: `plans/work-p5-evidence-header-audit-fix-s24.md:847` lists the snapshot copy
  `tree/tests/test_facts.py` with the same sha256 `110f7c9e…9e3f`; it records no test count. No
  `phase5-results/` evidence file records a run of this test module, so the count rests on the live
  file (three static readings) plus the byte-identical snapshot copies.

## 6. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log`, and an
in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:14:29Z; values are capture-time.*