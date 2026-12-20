# P5-C7-SELFCHECK-TESTS-C-S26 — test functions in `tests/test_rust_loader_selfcheck.py`

**Task:** count, live and read-only, the test functions in `tests/test_rust_loader_selfcheck.py`.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test run. `pytest` was deliberately **not**
invoked (not even `--collect-only`, which imports modules and writes byte code), so the existing
`tests/__pycache__/…selfcheck…pyc` from 2026-12-16 was not touched.
**Capture:** 2026-12-17T15:01:08Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Result: `tests/test_rust_loader_selfcheck.py` contains 4 test functions.**

| Measure | Value |
|---|---:|
| Test functions | **4** |
| Helper functions (no `test_` prefix) | 1 (`_identity_codec`) |
| Top-level functions total | 5 |
| Test classes / `@pytest.mark.parametrize` / `async def test_` / nested test defs | 0 / 0 / 0 / 0 |

Because there is no parametrization and no class-based collection, the function count equals the
pytest case count 1:1.

---

## 1. File identity

| Property | Live |
|---|---|
| Path | `tests/test_rust_loader_selfcheck.py` |
| Bytes / lines | **1,509 B / 58 lines** |
| SHA-256 | `7511e6ebc06a21a2085cd2f9c4f2ba6d02fdf4a2045663c8c850c6b69cf769ff` |
| MD5 | `efe770f383573ff57394b77ade65a895` |
| Git | tracked, clean (`git status --porcelain` = 0 lines); last commit `a015535` 2026-12-10T18:53:13+05:30 `feat(bindings): add memdio_rs Rust crate + Python bindings, CI workflow, cross-language tests` |
| mtime | `2026-12-16 12:27:45.467325762Z`, mode 644 |
| Snapshot copies | three byte-identical copies (1,509 B / sha `7511e6eb…69ff`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

Module docstring: "Tests for the loader's native-codec self-check and fallback reporting. … the
loader must refuse to activate an extension that imports successfully but does not round-trip
correctly."

## 2. Counting method (three agreeing static readings)

1. `grep -n 'def test_' <file> | wc -l` → **4**, with the four matches at lines 22, 29, 41, 53.
2. `grep -c '^def test_' <file>` (anchored) → **4** — identical to the unanchored count, so no
   indented/nested definitions exist.
3. `ast.parse` → top-level `FunctionDef`/`AsyncFunctionDef` bodies whose name starts with `test_`:
   **4**; `ast.walk` finds **0** `parametrize` calls, **0** classes, and no `async def test_`.

The module was never imported or collected, so no code in it was executed.

## 3. Test inventory (4)

| # | Function | Lines | Decorators | Docstring |
|---:|---|---|---|---|
| 1 | `test_selfcheck_accepts_correct_codec` | 22–26 | none | no |
| 2 | `test_selfcheck_rejects_wrong_roundtrip` | 29–38 | none | no |
| 3 | `test_selfcheck_rejects_raising_codec` | 41–50 | none | no |
| 4 | `test_fallback_reason_matches_backend` | 53–58 | none | no |

What the file's other definitions are:

- `_identity_codec()` at `:12–19` — the single helper; it defines nested `encode`/`decode` closures
  and returns them. Neither nested function starts with `test_`, so neither is a test.
- Tests 2 and 3 define local `encode`/`decode` closures inside the test bodies (`:30–34`, `:42–46`);
  these are ordinary nested functions, not tests and not fixtures.

So 5 top-level functions = 4 tests + 1 helper.

## 4. Corroboration (not re-counted from another report's numbers)

- **Snapshot copies** of the same file are byte-identical (1,509 B / `7511e6eb…69ff`), and
  `plans/e6-staging-integrity.md:45` records the same size (`1509`) and MD5 (`efe770f3…`) as
  `MATCH`.
- An earlier independent live count of this file,
  `plans/work-p5-optout-test-count-b-s26.md` §"Live counts", reports **4** test functions and 1
  helper for the same 58-line / 1,509 B file — consistent with this count (which was re-derived
  from the live file, not copied).
- No file under `phase5-results/` cites `test_rust_loader_selfcheck.py` as part of a recorded run,
  so the only corroboration available for the count is static (file identity + AST/grep), unlike the
  codec test modules that appear in recorded pytest output.

## 5. Notes and limits

- This is a count of **test functions**, not assertions. The four tests make 2–3 assertions each
  (e.g. `:25–26`, `:37–38`, `:49–50`, `:55–58`).
- None of the four tests has a docstring; test names are descriptive instead. Style note only.
- Collection was not performed on purpose; the count is static and does not depend on pytest
  version behaviour.

## 6. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log` and an
in-memory `ast.parse` with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:01:08Z; values are capture-time.*