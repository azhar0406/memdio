# P5-TESTS-RECALL-L-S26 — test functions in `tests/test_recall_resilience.py`

**Task:** count, live and read-only, the test functions in `tests/test_recall_resilience.py`, and
record the file size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. `pytest` was deliberately **not**
invoked (not even `--collect-only`, which imports the module and writes byte code).
**Capture:** 2026-12-17T15:27:05Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **5** (all test *methods* of one class) |
| **Pytest cases once collected** | **5** (no parametrization) |
| Test classes | **1** — `TestRecallResilience` (`:9`) |
| `@pytest.mark.parametrize` decorators | 0 |
| Async tests | 0 |
| **Module-level test functions** | **0** — this file is class-based, so `grep -c '^def test_'` returns 0 and only the unanchored count sees the tests |
| Module-level non-test helper | 1 — `_store(storage, content, tags="session")` at `:5–6` |
| `assert` statements | 6 (static count) |
| **File size** | **3,359 bytes** / **85 lines** |

Function count equals case count 1:1 (five single-case methods, no parametrization). This is the one
CAUTION for this file: an anchored `^def test_` grep alone would report **0** tests and be wrong —
the tests are class methods with 4-space indentation.

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/test_recall_resilience.py` |
| **Bytes** | **3,359** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **85** (`wc -l` = 85; `len(bytes.splitlines())` = 85; ends with a newline, LF only, no CR) |
| SHA-256 | `8f9b4511258d8098f7b60dde01579dfb4a5cc9359fa796a7a2d6a521c7684089` |
| MD5 | `8e4588228e869041a820e43c6f7c40c4` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `0c4d921` 2026-12-12T15:55:26+05:30 `fix(core): stop recall() silently swallowing retrieval failures` |
| mtime | `2026-12-16 12:27:45.464325762Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.759953701Z` (copy-restore artefact — 59 min after the content mtime) |
| Snapshot copies | three byte-identical copies (3,359 B / `8f9b4511…4089`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

There is no module docstring. The file ends at line 85 (inside the fifth test's body, after its last
assertion) with a trailing newline — not truncated.

## 3. Counting method (three static readings, plus the class caveat)

1. `grep -n 'def test_' <file> | wc -l` (unanchored) → **5**, at lines 10, 17, 32, 48, 64.
2. `grep -c '^def test_' <file>` (anchored) → **0** — expected, because every test is a method of
   `class TestRecallResilience`. This is why the anchored-only reading must not be used here.
3. `ast.parse` → one module-level `ClassDef` (`TestRecallResilience`) with **5** test methods, and
   **0** module-level `test_*` functions; 0 parametrize decorators, no `async def test_`.
   Module-level function list: `['_store']` only.

Case count = 5. The module was never imported or collected, so no code in it was executed.

## 4. Test inventory (5 methods of `TestRecallResilience`)

| # | Function | Lines | Args (after `self`) | Decorators | Cases | Docstring |
|---:|---|---|---|---|---:|---|
| 1 | `test_recall_happy_path` | 10–15 | `storage` | none | 1 | no |
| 2 | `test_recall_raises_when_both_retrievals_fail` | 17–30 | `storage`, `monkeypatch` | none | 1 | no |
| 3 | `test_recall_returns_results_when_only_fts_fails` | 32–46 | `storage`, `monkeypatch` | none | 1 | no |
| 4 | `test_recall_returns_results_when_only_semantic_fails` | 48–62 | `storage`, `monkeypatch` | none | 1 | no |
| 5 | `test_recall_retries_once_on_database_locked` | 64–85 | `storage`, `monkeypatch` | none | 1 | no |

All five take the `storage` fixture (`tests/conftest.py:6–12`, a `StorageManager` on `tmp_path`);
four also take `monkeypatch` to force FTS/semantic failures. The local `boom_search` /
`boom_semantic` / `semantic_hits` / `fts_hits` / `flaky_search` / `no_semantic` definitions inside
these methods are ordinary nested closures, not tests.

What the five cover: happy path; both retrievals failing → `RuntimeError`; only FTS failing → semantic
results still returned; only semantic failing → FTS results still returned; one-shot retry on
`sqlite3.OperationalError("database is locked")` with `attempts["n"] == 2`.

## 5. Corroboration

- `phase5-results/local-evidence.md:167` records `| tests/test_recall_resilience.py | 5 |` in its
  per-file collected-case table — the live 5 matches.
- `plans/review-recall-silent-failure-20261212.md:3–5,18,38` describes the file as "the 5 new tests",
  "85 insertions", "85 lines", and cites `:64–80` for the retry test — consistent with the live
  5 tests / 85 lines. The recorded run was not re-executed here.

## 6. Notes and limits

- This is a count of **test functions** (5) and of **collected cases** (5); for this module the two
  numbers are identical.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it. No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so
  default discovery (which does collect `Test*` classes) applies if the file is later collected.
- Naming style note only: the class name `TestRecallResilience` is pytest-collectable, and none of
  the five tests or the module carries a docstring.

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log`, and an
in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:27:05Z; values are capture-time.*