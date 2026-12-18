# work-p5-parity-doc-new-test-plan-s27 (read-only)

## Task
Analyze impact of adding planned contract test `tests/test_ecc_decode_contract.py`
(planned, NOT named `test_*parity*.py`) on **criterion 15** ("Shipped parity
documentation matches the test suite") via the set-equality check defined in
`phase5-results/c15-parity-doc-set-equality.txt`.

## Exact set-equality command (from c15-parity-doc-set-equality.txt, lines 2–20)
```python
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
```

Run from `/home/node/work/memdio` with Python 3.11.2 (`/home/node/work/memdio/.venv/bin/python`).

## PARITY.md current §4 Claimed Test Targets (lines 147–153)
```
## §4 Claimed Test Targets

The following test files define the parity test suite:

- `tests/test_native_python_byte_parity.py`
- `tests/test_codec_determinism.py`
- `tests/test_codec_parity_matrix.py`
- `tests/test_loader_pipeline_parity.py`
- `tests/test_parity_native_locator.py`
```

## Impact of adding `tests/test_ecc_decode_contract.py`

- The new file does NOT match the glob `tests/test_*parity*.py`, so before any change it is **not** counted in `actual`.
- It DOES match the regex `tests/test_[A-Za-z0-9_]+\.py` used to build `listed`, so after adding it to PARITY.md it appears in `listed`.
- Without editing PARITY.md, running the command yields:
  - `missing = {'tests/test_ecc_decode_contract.py'}` → **FAIL**.
  - Therefore **adding the test breaks criterion 15 set-equality** unless PARITY.md lists it.
- `set equality still passes` for the existing glob `tests/test_*parity*.py` **as it stands** (the four parity-named files are all present in both `listed` and `actual`), but only if the new non-parity file is recorded in `listed` too.

## Verdict
- Criterion 15 (shipped docs match test suite) **requires an update** once the new contract test exists.
- Adding `tests/test_ecc_decode_contract.py` alone would cause a FAIL; the fix is a one-line addition to PARITY.md §4.
- No "approximate parity" wording exists anywhere in PARITY.md.

## Minimal edit (do NOT apply)
Append the following bullet to the §4 list in `PARITY.md`, after the line
`- \`tests/test_parity_native_locator.py\``:

```
- `tests/test_ecc_decode_contract.py`
```

Resulting §4 list becomes five items plus the new contract test. This keeps the
command's output:
- `listed` includes the new file,
- `actual` (glob `tests/test_*parity*.py`) remains the same four files,
- `missing = actual - listed = {}`,
- `extra = listed_parity - actual = {}` → **SET EQUALITY: PASS**.

## Conclusion
Set equality for the existing `tests/test_*parity*.py` glob continues to pass;
to preserve documentation truthfulness, add the new test file to the claimed
targets list in PARITY.md with the single bullet above.
