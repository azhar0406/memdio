# Work report — criteria 10, 11, 15 independent re-verification (session 24, FIX)

**Task:** re-run the criterion 10, 11 and 15 checks and compare against `phase5-results/` evidence;
revise `plans/work-p5-c10-c11-c15-verify-s23.md` to satisfy the CHANGES_REQUESTED review in
`plans/review-p5-c10-c11-c15-verify-s23.md`.
**Mode:** READ-ONLY on evidence and source (no evidence file edited); no git-mutating commands,
no benchmarks.
**Date (UTC):** 2026-12-17T07:15:06Z · **Branch:** `phase5-parity` @ `64fae9b`.
**Host:** Linux 7.0.0-38-generic x86_64 (Debian 12; host `a7yr9xquq7`) · grep (GNU grep) 3.8 ·
`.venv/bin/python` Python 3.11.2.

**Verdict (corrected):** Criterion 10 — **PASS** (grep); Criterion 15 — **PASS** (filename set
equality + forbidden-wording grep); Criterion 11 — **grep component PASS, full criterion
CONDITIONAL / UNVERIFIED** pending valid parity-test evidence. This is the one change the review
requires: the S23 report's blanket "all three criteria … PASS" overstated C11, which
`plans/phase5-exit-criteria.md:15` defines as the clean ECC grep **and** the parity tests above
passing. The grep and filename results below were re-run on the current tree and reproduce exactly.

---

## Criterion 10 — no `_PyMC` framing authority remains — **PASS (grep)**

`plans/phase5-exit-criteria.md:14`: `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` exits 0.

Exact command run from `/home/node/work/memdio`:

```bash
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
```

Output: *(empty)*. Measured exit of the raw pipeline: **1** (last `grep -v` found nothing), so the
negated form required by the criterion exits **0**.

Evidence file `phase5-results/c10-no-pymc-grep.txt` (2026-12-16T18:45:09Z): same command, same
"no output" result, recorded as "Exit code: 0 (expected: inverted grep found no matches)". The
recorded 0 refers to the negated pipeline; the raw pipeline exits 1. Same semantics, consistent.

---

## Criterion 11 — no conditional ECC wire-format path remains — **grep PASS; full criterion CONDITIONAL / UNVERIFIED**

Criterion: `plans/phase5-exit-criteria.md:15` — `! grep -n 'except ImportError' memdio/core/encoder.py`
exits 0; **"parity tests above pass."** Both conditions are required; the grep alone does not
establish the criterion.

### 11a. ECC grep component — PASS

```bash
grep -n 'except ImportError' memdio/core/encoder.py
```

`memdio/core/encoder.py` exists (11 060 B). Output: *(empty)*. Raw exit: **1** → negated exit **0**.
Evidence file `phase5-results/c11-no-conditional-ecc-grep.txt`: same command, empty output, same
inverted-exit notation. Consistent. **This confirms only the grep half of criterion 11.**

### 11b. Required parity-test half — NOT re-run or verified in this task

"the parity tests above" are the pytest proofs in criteria 3–8 of `plans/phase5-exit-criteria.md`
(lines 7–12). The exact commands required are:

| criterion | exact required command (from `plans/phase5-exit-criteria.md`) |
|---|---|
| 3 (line 7) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` |
| 4 (line 8) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` |
| 5 (line 9) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py` |
| 6 (line 10) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` |
| 7 (line 11) | `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` |
| 8 (line 12) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv **without** the built wheel; require nonzero exit, retained alongside the successful native run |

**Status:** this task re-ran **only** the ECC grep (11a). It did **not** run these pytest commands
and did **not** validate a current, provenance-matched result for them. Provenance-matched evidence
files do exist — `phase5-results/c3-native-python-byte-parity-s24.txt`,
`c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`, `c5-codec-determinism-s24.txt`,
`c6-loader-pipeline-parity-s24.txt`, `c7-optout-leg-s24.txt`, `c8-native-green-run.txt` /
`c8-red-leg-scratch-venv.txt` — several carrying HEAD `64fae9b` and snapshot-manifest SHA-256
`dbaf5a1d4…`. Their presence is noted, **not** accepted here as proof: none was re-executed or
re-checked in this task, and local observations on the current tree are not proof that historical
inputs were identical.

**Disposition:** report C11's ECC-grep component as **PASS** and the **full criterion as
CONDITIONAL / UNVERIFIED pending valid parity-test evidence** (the six commands above, executed or
independently validated against provenance-matched evidence with captured exits). Do not claim
criterion 11 is satisfied from the clean grep alone.

---

## Criterion 15 — shipped parity documentation matches the test suite — **PASS (filename set + wording)**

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

Output (re-run 2026-12-17T07:15Z):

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

- **C11 is not fully proven.** See §11b: the ECC grep passes, but the full criterion requires the
  six parity-test commands above to pass with valid, provenance-matched evidence; this task did
  not run or validate them.
- **Set-equality only (C15).** Criterion 15 compares the *filenames* listed in `PARITY.md` with files
  on disk; it does not validate each test's content, nor anchors inside PARITY.md.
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
- All results are local observations on the current tree, not proof that historical evidence inputs
  were identical.

---

## Summary

| criterion | check re-run here | result | full criterion status |
|---|---|---|---|
| **10** | negated `_PyMC` grep | raw exit 1 → negated exit 0, no matches | **PASS** |
| **11** | negated `except ImportError` grep | raw exit 1 → negated exit 0, no matches | **grep PASS; full criterion CONDITIONAL / UNVERIFIED** — needs the six parity-test commands (§11b) run or independently validated against provenance-matched evidence |
| **15** | filename set equality + forbidden-wording grep | set equality exit 0 (4 files, both directions); wording grep exit 1, no matches | **PASS** |

The S23 blanket "all three criteria PASS" is withdrawn for C11 only; C10 and C15 stand as PASS on
the reproduced grep/filename results.

---

## Reproduction

```bash
cd /home/node/work/memdio
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'; echo "raw=$?"   # C10 -> 1
grep -n 'except ImportError' memdio/core/encoder.py; echo "raw=$?"                                                   # C11 grep -> 1
grep -niE 'approximate[[:space:]]+parity' PARITY.md; echo "raw=$?"                                                    # C15 wording -> 1
```

Full C11 additionally requires the six pytest commands tabulated in §11b.

---

*Prepared for session 24 (fix of the session 23 criteria 10/11/15 verification report). Read-only:
no source or evidence file was edited and no git-mutating command was run.*
