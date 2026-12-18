# P5-TESTS-RECALL-P-S26 — test functions in `tests/test_recall_resilience.py`

**Task:** count, live and read-only, the test functions in `tests/test_recall_resilience.py`, and
record the file size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. `pytest` was deliberately **not**
invoked in this task (no import, no `--collect-only`), so no byte code was written.
**Capture:** 2026-12-17T15:30:35Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **5** (all test *methods* of one class) |
| **Pytest cases once collected** | **5** (no parametrization) |
| Test classes | **1** — `TestRecallResilience` (`:9`) |
| `@pytest.mark.parametrize` decorators | 0 |
| Async tests | 0 |
| **Module-level test functions** | **0** — class-based file; `grep -c '^def test_'` returns **0** |
| Module-level non-test helper | 1 — `_store(storage, content, tags="session")` at `:5–6` |
| `assert` statements | 6 (static count) |
| **File size** | **3,359 bytes** / **85 lines** |

Function count equals case count 1:1. CAUTION for this file: an anchored `^def test_` grep alone
would report **0** tests and be wrong — the five tests are indented methods of a `Test*` class.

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

No module docstring. The file ends at line 85 inside the fifth test's body, after its last assertion,
with a trailing newline — not truncated.

## 3. Counting method (three static readings, plus the class caveat)

1. `grep -n 'def test_' <file> | wc -l` (unanchored) → **5**, at lines 10, 17, 32, 48, 64.
2. `grep -c '^def test_' <file>` (anchored) → **0** — expected, since all tests are class methods.
3. `ast.parse` → one module-level `ClassDef` (`TestRecallResilience`) with **5** test methods and
   **0** module-level `test_*` functions; module function list is `['_store']`; 0 parametrize
   decorators, no `async def test_`.

Case count = 5. The module was never imported or collected, so no code in it was executed.

## 4. Test inventory (5 methods of `TestRecallResilience`)

| # | Function | Lines | Args (after `self`) | Behaviour covered |
|---:|---|---|---|---|
| 1 | `test_recall_happy_path` | 10–15 | `storage` | recall returns the stored memory (content + id) |
| 2 | `test_recall_raises_when_both_retrievals_fail` | 17–30 | `storage`, `monkeypatch` | FTS **and** semantic both raise → `RuntimeError` |
| 3 | `test_recall_returns_results_when_only_fts_fails` | 32–46 | `storage`, `monkeypatch` | FTS raises, semantic returns hits → results still returned |
| 4 | `test_recall_returns_results_when_only_semantic_fails` | 48–62 | `storage`, `monkeypatch` | semantic raises, FTS returns hits → results still returned |
| 5 | `test_recall_retries_once_on_database_locked` | 64–85 | `storage`, `monkeypatch` | first `sqlite3.OperationalError("database is locked")` is retried once (`attempts["n"] == 2`) |

None has a decorator or docstring. All five take the `storage` fixture (`tests/conftest.py:6–12`, a
`StorageManager` on `tmp_path`); four also take `monkeypatch` to substitute `storage.search` /
`storage.semantic_search`. The nested `boom_search`, `boom_semantic`, `semantic_hits`, `fts_hits`,
`flaky_search` and `no_semantic` definitions inside the methods are ordinary closures, not tests.

## 5. Corroboration (recorded, not re-executed here)

- `phase5-results/local-evidence.md:167` records `| tests/test_recall_resilience.py | 5 |` in its
  per-file collected-case table — the live 5 matches.
- `plans/review-recall-silent-failure-20261212.md:3–5,18,38` describes "the 5 new tests", "85
  insertions"/"85 lines", and cites `:64–80` for the retry test — consistent with the live 5 tests /
  85 lines. That recorded run was not re-executed.
- Three byte-identical snapshot copies (3,359 B / `8f9b4511…4089`) mean the count is the same from
  any preserved copy.
- An earlier report in this session, `plans/work-p5-tests-recall-l-s26.md`, reached the same 5 / 3,359
  B / `8f9b4511…4089` figures. This report **re-measured** size, hash and the three static counts
  live rather than copying that file's numbers; the agreement is real, not borrowed.

## 6. Notes and limits

- This is a count of **test functions** (5) and of **collected cases** (5); identical here because
  there is no parametrization.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it. No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so
  default discovery (which does collect `Test*` classes) applies if the file is later collected.
- Style note only: neither the module nor any of the five tests carries a docstring; the class and
  method names are descriptive.

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log`, and an
in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:30:35Z; values are capture-time.*