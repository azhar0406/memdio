# Work report — criteria 10, 11, 15 independent re-verification (session 23)

**Task:** re-run the criterion 10, 11 and 15 checks and compare against `phase5-results/` evidence.
**Mode:** read-only on evidence (no evidence file edited); no git-mutating commands.
**Date (UTC):** 2026-12-17T04:06Z · **Branch:** `phase5-parity`
**Host:** Linux 7.0.0-38-generic x86_64 (Debian 12) · grep (GNU grep) 3.8 · `.venv/bin/python` Python 3.11.2

Verdict: **all three criteria re-produce the recorded result (PASS)**. Caveats are listed per criterion.

---

## Criterion 10 — no `_PyMC` framing authority remains

`plans/phase5-exit-criteria.md`: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0.

Exact command run (from `/home/node/work/memdio`):

```bash
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
```

Output: *(empty)*. Measured exit of the raw pipeline: **1** (last `grep -v` found nothing), so the
negated form required by the criterion exits **0**.

Evidence file `phase5-results/c10-no-pymc-grep.txt` (2026-12-16T18:45:09Z): same command, same
"no output" result, recorded as "Exit code: 0 (expected: inverted grep found no matches)". The
recorded 0 refers to the negated pipeline; the raw pipeline exits 1. Same semantics, consistent.

## Criterion 11 — no conditional ECC wire-format path remains

Criterion: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0.

```bash
grep -n 'except ImportError' memdio/core/encoder.py
```

`memdio/core/encoder.py` exists (11 060 B). Output: *(empty)*. Raw exit: **1** → negated exit **0**.

Evidence file `phase5-results/c11-no-conditional-ecc-grep.txt`: same command, empty output, same
inverted-exit notation. Consistent.

## Criterion 15 — shipped parity documentation matches the test suite

Two commands, both from `plans/phase5-exit-criteria.md` / the evidence file.

### Command 1: set equality (PARITY.md filenames vs `tests/test_*parity*.py`)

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
    print('SET EQUALITY: FAIL'); sys.exit(1)
print('SET EQUALITY: PASS')
"
```

Output (2026-12-17):

```
listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']
listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
missing (actual - listed): []
extra (listed_parity - actual): []
SET EQUALITY: PASS
```

Exit: **0**. Evidence `phase5-results/c15-parity-doc-set-equality.txt` has identical output lines
(`missing`/`extra` empty, PASS). Consistent.

### Command 2: forbidden wording

```bash
grep -niE 'approximate[[:space:]]+parity' PARITY.md
```

Output: *(empty)*. Exit **1** (grep no-match, the expected outcome). Evidence file records the same.

---

## Caveats

- **Set-equality only.** Criterion 15 compares the *filenames* listed in `PARITY.md` with files on
  disk; it does not validate each test's content, nor anchors inside PARITY.md.
- `tests/test_loader_pipeline_parity.py` and `tests/test_parity_native_locator.py` have a newer
  mtime (2026-12-17 03:27Z) than the evidence capture (2026-12-16 18:45Z). The file *set* is
  unchanged so the criterion still passes, but a content review of those edits is outside this
  check.
- `tests/test_codec_determinism.py` and `tests/test_rust_dsp_cross_language.py` are listed in
  PARITY.md but are not matched by the `*parity*` glob; the check intentionally restricts the
  comparison to the glob (`listed ∩ parity-glob`), so they do not count as `extra`.
- Host is Linux x86_64 with GNU grep 3.8, identical to the evidence header; no host-dependent
  behaviour is expected (plain grep, Python stdlib only).
- Scanned markdown counts drift with concurrent agent writes; these checks do not depend on them.

## Reproduction

```bash
cd /home/node/work/memdio
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'; echo "raw=$?"
grep -n 'except ImportError' memdio/core/encoder.py; echo "raw=$?"
grep -niE 'approximate[[:space:]]+parity' PARITY.md; echo "raw=$?"
```
