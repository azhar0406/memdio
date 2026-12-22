# WORK — C15 set-equality command re-run (s26)

**Task:** re-run the C15 set-equality command read-only and record its output.

**Mode:** READ-ONLY. Only this report file was written. No source, test, plan, decision or evidence
file was edited; no Git mutation; no benchmark. The re-run used `PYTHONDONTWRITEBYTECODE=1`, so no
bytecode was written (cache counts stayed at 42 files under `tests/__pycache__` and 3 under
`memdio-rs/tests/__pycache__`).

**Capture:** 2026-12-17T13:43:32Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Source of the command:** the exact command is preserved in
`phase5-results/c15-parity-doc-set-equality.txt:1–20` (tracked, 2,342 B, sha256
`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`), whose stored output is at
lines 27–38. The same command was checked in `plans/work-p5-c10-c15-verify-s26.md:16–19,46`.

## 1. Command re-run (verbatim Python check)

Run from `/home/node/work/memdio`, code passed with `.venv/bin/python -c` exactly as recorded in
the evidence file, with `PYTHONDONTWRITEBYTECODE=1` prefixed:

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

**Output captured (exact):**

```
listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']
listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
missing (actual - listed): []
extra (listed_parity - actual): []
SET EQUALITY: PASS
```

**Exit code: 0.** `stderr` was empty.

## 2. Comparison with the stored evidence

The re-run output is **byte-for-byte identical** to lines 28–33 of
`phase5-results/c15-parity-doc-set-equality.txt`: same six `listed` paths, same four paths in
`listed ∩ parity-glob` and `actual`, both `missing` and `extra` empty, and `SET EQUALITY: PASS`.
The recorded "Exit code 1: 0" (`:34`) reproduces as `EXIT_CODE=0`. Both sets contain the same four
parity modules:

- `tests/test_codec_parity_matrix.py`
- `tests/test_loader_pipeline_parity.py`
- `tests/test_native_python_byte_parity.py`
- `tests/test_parity_native_locator.py`

`tests/test_codec_determinism.py` and `tests/test_rust_dsp_cross_language.py` are listed in
PARITY.md but do not match the `test_*parity*.py` glob; `tests/_parity_native.py` is a helper and
does not match either. These exclusions are exactly what the command's `listed_parity` projection
produces, and match the stored evidence.

## 3. Cross-checks (read-only)

- **Shell diff form** (`plans/work-p5-c10-c15-verify-s26.md:46`):
  `bash -c 'diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) <(grep -oE "test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py" PARITY.md | sort -u)'`
  → no stdout, no stderr, **exit 0**; both sides list the same four basenames.
- **Forbidden-wording gate** (`grep -niE 'approximate[[:space:]]+parity' PARITY.md`): no output,
  **exit 1** — the expected no-match result recorded in `c15-parity-doc-set-equality.txt:36–38`.
- **Tool versions**: Python `3.11.2` (`.venv/bin/python`) and `grep (GNU grep) 3.8`, matching the
  evidence file's `:23`.
- **Scope**: this is the C15 filename-set check only; it does not validate test contents, run
  pytest, or assess criterion acceptance. `PARITY.md` was read, not modified.

## 4. Verdict

The C15 set-equality check **reproduces PASS at the current HEAD**: filenames listed in `PARITY.md`
equal the existing `tests/test_*parity*.py` files in both directions (four files each side), and no
"approximate parity" wording is present. No defect found in the re-run.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c15-doc-set-s26.md` | created (this report) |

No other file was created or changed; the only tracked modification observed is the pre-existing
`M status.md`.
