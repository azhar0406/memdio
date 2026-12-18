# P5-TESTS-rerank-H-S26 — test functions in `tests/test_rerank.py`

**Task:** count, live and read-only, the test functions in `tests/test_rerank.py`, and record the file
size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test run. `pytest` was deliberately **not**
invoked (not even `--collect-only`, which imports the module and writes byte code).
**Capture:** 2026-12-17T15:16:49Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **6** |
| **Pytest cases once collected** | **6** (no parametrization) |
| `@pytest.mark.parametrize` decorators | 0 |
| Test classes | 0 (one helper class `FakeEncoder` is nested *inside* a test, not collected) |
| Async tests | 0 |
| Nested test functions | 0 |
| Top-level functions total | 6 (all six are tests; the module has no module-level helpers) |
| `assert` statements | 9 (static count, including the one inside the nested `FakeEncoder.rerank`) |
| **File size** | **1,935 bytes** / **59 lines** |

Because there is no parametrization and no class-based collection, the function count equals the case
count 1:1.

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/test_rerank.py` |
| **Bytes** | **1,935** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **59** (`wc -l` = 59; `len(bytes.splitlines())` = 59; ends with a newline, LF only, no CR) |
| SHA-256 | `5f3ded43be5e30386835bb82fa56b2132d97d133260911be8cfdce9976a1f04d` |
| MD5 | `d4f6fd1974848a64d4fbe86d942b9902` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `04c131c` 2026-07-05T17:55:19+05:30 `fix(core): surface session dates in search results + rerank/embedder infra` |
| mtime | `2026-12-16 12:27:45.464325762Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.760025565Z` (copy-restore artefact — 59 min after the content mtime) |
| Snapshot copies | three byte-identical copies (1,935 B / `5f3ded43…f04d`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |
| Imports | `memdio.core.rerank`, `cross_encoder_rerank`, `reciprocal_rank_fusion` — all resolvable from the live tree (`memdio/core/rerank.py` exists, 2,611 B) |

There is no module docstring; the file starts directly with imports. It ends at line 59 with a
trailing newline, no truncation.

## 3. Counting method (three agreeing static readings)

1. `grep -n 'def test_' <file> | wc -l` → **6**, matches at lines 5, 11, 19, 24, 30, 52.
2. `grep -c '^def test_' <file>` (anchored) → **6** — identical to the unanchored count, so nothing
   is indented/nested.
3. `ast.parse` → top-level `FunctionDef`/`AsyncFunctionDef` bodies whose name starts with `test_`:
   **6**; `ast.walk` finds **0** classes at module level, **0** parametrize decorators, and no
   `async def test_`.

Case count = 6 (each test contributes exactly one case). The module was never imported or collected,
so no code in it was executed.

## 4. Test inventory (6 functions)

| # | Function | Lines | Args (fixtures) | Decorators | Cases | Docstring |
|---:|---|---|---|---|---:|---|
| 1 | `test_rrf_prefers_document_ranked_in_multiple_lists` | 5–8 | — | none | 1 | no |
| 2 | `test_rrf_score_math_matches_known_example` | 11–16 | — | none | 1 | no |
| 3 | `test_rrf_empty_input_returns_empty_list` | 19–21 | — | none | 1 | no |
| 4 | `test_rrf_single_list_preserves_rank_order` | 24–27 | — | none | 1 | no |
| 5 | `test_cross_encoder_rerank_returns_top_n_by_score` | 30–49 | `monkeypatch` | none | 1 | no |
| 6 | `test_cross_encoder_rerank_falls_back_when_encoder_unavailable` | 52–59 | `monkeypatch` | none | 1 | no |

Grouping: four tests cover `reciprocal_rank_fusion` (RRF), two cover `cross_encoder_rerank` using
`monkeypatch.setattr(rerank, "_get_cross_encoder", …)` — one with a working fake encoder, one where
the encoder factory raises `ImportError` so the fallback path runs.

The `class FakeEncoder` at `:31–38` is declared **inside** test 5; its `rerank` method holds an
`assert` on the candidate pairs. It is a test-local stub, not a collected test class (module-level
class count = 0). The closures/lambdas at `:40` and `:53` are monkeypatch stubs, not tests.

## 5. Corroboration

`phase5-results/local-evidence.md:170` records `| tests/test_rerank.py | 6 |` in its per-file
collected-case table (the same table lists `test_facts.py` as 9 cases — i.e. it counts cases, not
functions). The live result matches that recorded 6, and since this module has no parametrization the
function count and the case count coincide. That recorded table was **not** re-executed here; the
agreement is between the live static count and the earlier recorded run.

## 6. Notes and limits

- This is a count of **test functions** (6) and of **collected cases** (6); for this module the two
  numbers are identical.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it. No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so
  default discovery applies if the file is later collected.
- Style note only: none of the six tests has a docstring, and the file has no module docstring; the
  test names are descriptive instead.

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log`, and an
in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:16:49Z; values are capture-time.*