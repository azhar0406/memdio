# P5-TESTS-ENCODER-N-S26 — test functions in `tests/test_encoder.py`

**Task:** count, live and read-only, the test functions in `tests/test_encoder.py`, and record the
file size.
**Mode:** READ-ONLY. Only this report was written. No source, test, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test. `pytest` was deliberately **not**
invoked (no import, no `--collect-only`), so no byte code was written.
**Capture:** 2026-12-17T15:29:47Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Result

| Measure | Value |
|---|---:|
| **Test functions** | **9** (all test *methods*, across two classes) |
| **Pytest cases once collected** | **9** (no parametrization) |
| Test classes | **2** — `TestSimpleEncoder` (2 tests), `TestBinaryEncoder` (7 tests) |
| `@pytest.mark.parametrize` decorators | 0 |
| Async tests | 0 |
| **Module-level test functions** | **0** — class-based file, so `grep -c '^def test_'` returns 0 and only the unanchored count sees the tests |
| Module-level non-test functions | 0 |
| Module-level test helpers | 0 |
| `assert` statements | 7 plain asserts + 2 `pytest.raises` blocks = 9 assertion sites (static count) |
| **File size** | **2,531 bytes** / **81 lines** |

Function count equals case count 1:1. CAUTION for this file: an anchored `^def test_` grep alone would
report **0** tests and be wrong — every test is a 4-space-indented method of a `Test*` class (2 + 7).

## 2. File identity

| Property | Live |
|---|---|
| Path | `tests/test_encoder.py` |
| **Bytes** | **2,531** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **81** (`wc -l` = 81; `len(bytes.splitlines())` = 81; ends with a newline, LF only, no CR) |
| SHA-256 | `60397ea7b11c82ab58fd4f22b82bd074a9ecaf23a363e01c3380dcc6f91312d9` |
| MD5 | `73a354dfa3233c07bc3727aa1a5acfb4` |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines); last commit `b9eeb0a` 2026-07-05T15:09:38+05:30 `test: expand coverage 52->90 (api, auth, dates, cli, storage)` |
| mtime | `2026-12-16 12:27:45.459325762Z`, mode 644 |
| birth time | `2026-12-16 13:26:51.759363469Z` (copy-restore artefact — 59 min after the content mtime) |
| Snapshot copies | three byte-identical copies (2,531 B / `60397ea7…12d9`) under `source-snapshot-final-s24/tree/tests/`, `source-snapshot-s24/tree/tests/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/tests/` |

No module docstring. The file ends at line 81 inside `test_corrupt_blob_raises_decode_error` with a
trailing newline — not truncated.

## 3. Counting method (three static readings, plus the class caveat)

1. `grep -n 'def test_' <file> | wc -l` (unanchored) → **9**, at lines 18, 25 (class 1) and 32, 37,
   42, 49, 54, 67, 74 (class 2).
2. `grep -c '^def test_' <file>` (anchored) → **0** — expected, since all tests are class methods.
3. `ast.parse` → 2 module-level `ClassDef`s with **2 + 7 = 9** test methods and **0** module-level
   `test_*` functions; no parametrize, no async, no non-test module-level functions.

Case count = 9. The module was never imported or collected, so no code in it was executed.

## 4. Test inventory (9 methods)

| # | Class | Function | Lines | Args after `self` | Assertion style |
|---:|---|---|---|---|---|
| 1 | `TestSimpleEncoder` | `test_round_trip` | 18–23 | — | `assert decoded == text` |
| 2 | `TestSimpleEncoder` | `test_unknown_char_fallback` | 25–28 | — | `assert min_freq <= freq <= max_freq` |
| 3 | `TestBinaryEncoder` | `test_ascii_round_trip` | 32–35 | — | `assert decode(encode(text)) == text` |
| 4 | `TestBinaryEncoder` | `test_unicode_round_trip` | 37–40 | — | same, non-ASCII text |
| 5 | `TestBinaryEncoder` | `test_empty_string_rejected` | 42–47 | — | `assert decode(sig) == ""` |
| 6 | `TestBinaryEncoder` | `test_large_text` | 49–52 | — | same, ~10 KB input |
| 7 | `TestBinaryEncoder` | `test_corruption_recovery` | 54–65 | — | same, after 5 % RS-recoverable corruption |
| 8 | `TestBinaryEncoder` | `test_truncated_data_raises` | 67–72 | — | `pytest.raises(ValueError)` |
| 9 | `TestBinaryEncoder` | `test_corrupt_blob_raises_decode_error` | 74–81 | — | `pytest.raises(DecodeError, match="corrupt memory blob")` |

Notes on the inventory:

- Neither class defines fixtures or `__init__`; each test instantiates `SimpleEncoder()` /
  `BinaryEncoder()` itself, so no fixture contributes extra cases.
- Test 5's name says "rejected" but its body asserts the encoder round-trips the empty string
  (`assert enc.decode(sig) == ""`), with a comment that validation-level rejection is out of the
  encoder's scope. That is a naming/behaviour mismatch in the test, **not** a counting issue — it is
  still one test function.
- Module imports (`struct`, `zlib`, `numpy`, `pytest`, and six names from `memdio.core.encoder`)
  define no tests.

## 5. Corroboration (recorded, not re-executed here)

- `phase5-results/local-evidence.md:155` records `| tests/test_encoder.py | 9 |` in its per-file
  collected-case table — the live 9 matches.
- No snippet under `phase5-results/` cites a run of this module, so the count rests on the live file
  (three static readings) plus that recorded table; both agree at 9.
- Snapshot copies are byte-identical (2,531 B / `60397ea7…12d9`), so the count would be the same from
  any preserved copy.

## 6. Notes and limits

- This is a count of **test functions** (9) and of **collected cases** (9); identical here because
  there is no parametrization.
- The count is static: no `pytest` collection or import was performed, so pytest version behaviour
  cannot change it. No `pyproject.toml` `testpaths`/`python_files`/`addopts` override exists, so
  default discovery (which collects `Test*` classes) applies if the file is later collected.
- Assertion-site count (9) mixes 7 plain `assert`s with 2 `pytest.raises` context managers; it is not
  a count of logical checks.

## 7. Read-only statement

Only this report was written. No source, test, evidence, plan or INDEX file was edited; no
Git-mutating command; no network call; no `pytest`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `find`, `git ls-files`, `git status`, `git log`, and an
in-memory `ast.parse`/byte read with `.venv/bin/python`.

---

*Read-only count at HEAD `e1b9066` on 2026-12-17T15:29:47Z; values are capture-time.*