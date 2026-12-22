# P5-TESTS-CLI-M-S26 — test functions in `tests/test_cli.py`

**Task:** count, live and read-only, the test functions in `tests/test_cli.py`, and record the file
size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. `pytest` was deliberately **not**
invoked in this task (no import, no `--collect-only`), so no byte code was written.
**Capture:** 2026-12-17T15:28:16Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **12** |
| **Pytest cases once collected** | **12** (no parametrization) |
| Test classes | 0 |
| `@pytest.mark.parametrize` decorators | 0 |
| Async tests | 0 |
| **File size** | **3,862 bytes** / **117 lines** |
| Module-level fixtures | 1 — `mock_storage` (`@pytest.fixture(autouse=True)`, `:9–16`) |
| Module-level non-test helper | 1 — `_encode(text, tags=None)` at `:19–26` |
| `assert` statements | 32 (static count, including the 2 inside the `_encode` helper) |

Function count equals case count 1:1: twelve plain module-level `def test_…()` functions, no
parametrization, no class-based collection.

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/test_cli.py` |
| **Bytes** | **3,862** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **117** (`wc -l` = 117; `len(bytes.splitlines())` = 117; ends with a newline, LF only, no CR) |
| SHA-256 | `fc17011f611c07a4f43ceb39e12d5fec1f706e1da1bb82605872f012f73a2989` |
| MD5 | `bb1871e721c3857b2ab44502316ed3af` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `dcc461d` 2026-07-06T00:04:03+05:30 `feat: expose recall/remember via CLI, MCP, and REST API` |
| mtime | `2026-12-16 12:27:45.459325762Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.759176207Z` (copy-restore artefact — 59 min after the content mtime) |
| Snapshot copies | three byte-identical copies (3,862 B / `fc17011f…2989`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

No module docstring. The file ends at line 117 (inside `test_create_key_command`) with a trailing
newline — not truncated.

## 3. Counting method (three agreeing static readings)

1. `grep -n 'def test_' <file> | wc -l` → **12**, matches at lines 29, 35, 42, 50, 58, 67, 75, 82,
   89, 100, 106, 111.
2. `grep -c '^def test_' <file>` (anchored) → **12** — same as the unanchored count, so nothing is
   indented or nested (this file is not class-based).
3. `ast.parse` → **12** top-level `FunctionDef` bodies whose name starts with `test_`; module function
   list is `mock_storage`, `_encode`, then exactly the 12 tests; `ast.walk` finds **0** classes,
   **0** parametrize decorators, and no `async def test_`.

Case count = 12. The module was never imported or collected, so no code in it was executed.

## 4. Test inventory (12 functions)

| # | Function | Lines | Args (fixtures) | Decorators | Cases |
|---:|---|---|---|---|---:|
| 1 | `test_encode_command` | 29–32 | — | none | 1 |
| 2 | `test_encode_decode_roundtrip` | 35–39 | — | none | 1 |
| 3 | `test_search_command_finds_content` | 42–47 | — | none | 1 |
| 4 | `test_recall_command_returns_stored_content` | 50–55 | `mock_storage` | none | 1 |
| 5 | `test_remember_no_extract_stores_retrievable_memory` | 58–64 | `mock_storage` | none | 1 |
| 6 | `test_list_command_shows_stored_memory` | 67–72 | — | none | 1 |
| 7 | `test_info_command` | 75–79 | — | none | 1 |
| 8 | `test_stats_command` | 82–86 | — | none | 1 |
| 9 | `test_delete_command` | 89–97 | — | none | 1 |
| 10 | `test_delete_not_found` | 100–103 | — | none | 1 |
| 11 | `test_decode_not_found` | 106–108 | — | none | 1 |
| 12 | `test_create_key_command` | 111–117 | `monkeypatch`, `tmp_path` | none | 1 |

Supporting definitions, none of which is a test:

- `mock_storage` (`:9–16`) is an **autouse** fixture: it patches `memdio.cli.main._get_storage` to a
  `StorageManager` on `tmp_path` for every test, so it adds no cases but applies to all twelve. Tests
  4 and 5 also request it explicitly as an argument.
- `_encode` (`:19–26`) is a helper that invokes the CLI and returns the stored id; its two asserts
  run only when a test calls it.
- `runner = CliRunner()` at `:7` is module state, not a test.

All twelve drive the Typer app through `typer.testing.CliRunner`; none uses class methods and none is
parametrized.

## 5. Corroboration (recorded, not re-executed here)

- `phase5-results/local-evidence.md:150` records `| tests/test_cli.py | 12 |` in its per-file
  collected-case table — the live 12 matches.
- `plans/work-p5-tests-cli-h-s26.md` (earlier s26 report) recorded 3,862 B, sha prefix `fc17011f…`,
  12 functions and 12 collected by `pytest --collect-only -q`. This report **re-measured the file
  live** (size, hash, three static count readings) rather than copying those numbers, and `pytest`
  was **not** run here; the agreement with that recorded collection figure is corroboration only.
- `plans/work-p5-evidence-header-audit-fix-s24.md:839` lists the snapshot copy `tree/tests/test_cli.py`
  with the same sha256 `fc17011f…2989`.

## 6. Notes and limits

- This is a count of **test functions** (12) and of **collected cases** (12); the numbers coincide
  because the file has no parametrization.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it. No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so
  default discovery applies if the file is later collected.
- The `assert` total (32) includes the two inside the `_encode` helper; it is not an
  assertion-per-test figure.

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `sed`, `grep`, `find`, `git ls-files`, `git status`, `git log`,
and an in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:28:16Z; values are capture-time.*