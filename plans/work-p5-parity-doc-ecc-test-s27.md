# C15 doc update for the new ECC contract test (s27)

**Task:** add `tests/test_ecc_decode_contract.py` to `PARITY.md` §4 Claimed Test Targets after
`tests/test_parity_native_locator.py`; re-run the exact c15 set-equality command before/after.
**Mode:** one file edited (`PARITY.md`) plus this report. No other file touched; no Git mutation,
no commit, no test run of the new suite.
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Inputs and a size discrepancy

| Item | Live value |
|---|---|
| `tests/test_ecc_decode_contract.py` | **11,579 B · 293 L** · sha256 `2c1127cc5bfeffc2382e96f1ba8572e6736c8ba35cb07981c2f2112eb8ff22dd` · `??` untracked · mtime 2026-12-18 09:09 |
| `tests/__pycache__/test_ecc_decode_contract.cpython-311-pytest-9.2.0.pyc` | present (the file has been imported/run at some point) |
| `plans/work-p5-parity-doc-new-test-plan-s27.md` | 77 L, the planning note under review |

**Discrepancy:** the task described the test as **3,419 B**; the live file is **11,579 B**. No
second copy exists (`find . -name '*ecc_decode_contract*'` returns only the test, its `.pyc`, and
snapshot trees excluded). The edit below is independent of the byte count, but the stated size
should be corrected in any later record.

## 2. The plan's set-equality logic error

The plan quotes the c15 command correctly (`work-p5-parity-doc-new-test-plan-s27.md:10-28`) but
then misreads it (`:45-56`):

```python
actual = set(glob.glob('tests/test_*parity*.py'))
missing = actual - listed          # actual -> listed
extra = listed_parity - actual     # listed∩parity-glob -> actual
```

- `actual` is the glob `tests/test_*parity*.py`. `tests/test_ecc_decode_contract.py` does **not**
  match `*parity*`, so it can never enter `actual`, hence can never enter `missing`.
- Adding the test alone therefore does **not** fail the check. The plan's claim at `:50-51` that
  `missing = {'tests/test_ecc_decode_contract.py'}` → FAIL (and the verdict at `:56`) contradicts
  its own quoted code.
- The `extra` direction is also safe: `listed_parity` is filtered by the same `*parity*` glob, so a
  non-parity bullet in `PARITY.md` is excluded from `extra` too.
- Confirmed live: the pre-edit run in §3 already prints `SET EQUALITY: PASS`. The plan's own
  §Conclusion (`:74-77`) is right that the edit is a truthfulness fix, but its impact section is
  wrong about the gate failing.

## 3. Before the edit

`PARITY.md`: 204 L · 14,688 B · sha256
`bc324e92e2c09970e26d7817e853e7879f86b4048a71c488ede4752133e7b1ea`.

§4 at `PARITY.md:145-153` listed five targets ending at
`- \`tests/test_parity_native_locator.py\``.

Exact c15 command (verbatim from `phase5-results/c15-parity-doc-set-equality.txt:2-20`), run with
`.venv/bin/python` (CPython 3.11.2) from `/home/node/work/memdio`:

```bash
.venv/bin/python -c "
import re, sys, glob, fnmatch
from pathlib import Path
md = Path('PARITY.md').read_text()
listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))
actual = set(glob.glob('tests/test_*parity*.py'))
listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}
missing = actual - listed
extra = listed_parity - actual
print('listed (all tests/test_*.py in PARITY.md):', sorted(listed))
print('listed ∩ parity-glob:', sorted(listed_parity))
print('actual (tests/test_*parity*.py on disk):', sorted(actual))
print('missing (actual - listed):', sorted(missing))
print('extra (listed_parity - actual):', sorted(extra))
if missing or extra:
    print('SET EQUALITY: FAIL')
    sys.exit(1)
print('SET EQUALITY: PASS')
"
```

Output (exit 0):

```
listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']
listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
missing (actual - listed): []
extra (listed_parity - actual): []
SET EQUALITY: PASS
```

## 4. The edit

One inserted line after `PARITY.md:153` (old → new):

```diff
 - `tests/test_parity_native_locator.py`
+- `tests/test_ecc_decode_contract.py`
 
 ## §5 Evidence and Decision Register
```

`git diff -- PARITY.md` (the only tracked change in this task):

```diff
@@ -151,6 +151,7 @@ The following test files define the parity test suite:
 - `tests/test_codec_parity_matrix.py`
 - `tests/test_loader_pipeline_parity.py`
 - `tests/test_parity_native_locator.py`
+- `tests/test_ecc_decode_contract.py`
 
 ## §5 Evidence and Decision Register
```

§4 now reads (lines 145-155):

```
- `tests/test_native_python_byte_parity.py`
- `tests/test_codec_determinism.py`
- `tests/test_codec_parity_matrix.py`
- `tests/test_loader_pipeline_parity.py`
- `tests/test_parity_native_locator.py`
- `tests/test_ecc_decode_contract.py`
```

## 5. After the edit

`PARITY.md`: 205 L · 14,726 B · sha256
`92e07106e7b234f534a2e3c825755da5fe3edf1c6e34c83abdcd76cf3071e9e4`
(+1 line, +38 B = the 37-byte bullet + newline).

The same exact command, re-run unchanged, outputs (exit 0):

```
listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_ecc_decode_contract.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']
listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
missing (actual - listed): []
extra (listed_parity - actual): []
SET EQUALITY: PASS
```

Differences vs the pre-edit run: `listed` gains `tests/test_ecc_decode_contract.py`; the
parity-glob intersection, `actual`, `missing`, `extra` and the verdict are unchanged.

Forbidden-wording gate (from the c15 evidence, command 2):
`grep -niE 'approximate[[:space:]]+parity' PARITY.md` → no output, exit 1 (expected no-match).

## 6. Scope and conclusion

- Only `PARITY.md` was edited; this report is the only new file. No source, test, evidence or plan
  file was edited; no `git add`/`commit`; the new test file was not modified.
- Criterion 15 documentation truthfulness is restored: the shipped §4 target list now includes the
  new contract test. Per §2, the c15 set-equality command passed **before** the edit too, so this
  change is not a gate repair — the plan's "adding the test alone breaks c15" claim is incorrect.
- Live facts: test `11,579 B` (not 3,419 B), untracked; `PARITY.md` before `bc324e92…`,
  after `92e07106…`; exact command PASS before and after.