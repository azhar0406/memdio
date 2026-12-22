# C15 rerun after the PARITY.md test-list edit — s27 (read-only)

**Task:** re-run the exact criterion-15 set-equality command and the forbidden-wording grep after
`PARITY.md` gained the `tests/test_ecc_decode_contract.py` bullet; save raw output; compare with
the frozen evidence; state whether the c15 evidence needs regeneration in the new freeze or an
addendum.
**Mode:** READ-ONLY. Frozen evidence untouched; only this file and
`plans/work-p5-c15-rerun-s27.txt` were written. No source/test/evidence edit, no Git mutation.
**Capture:** 2026-12-18T09:21:29Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · Debian GNU/Linux 12 (bookworm), x86_64.

## 1. Inputs

| Artifact | Identity |
|---|---|
| Frozen evidence `phase5-results/c15-parity-doc-set-equality.txt` | 41 L · 2,342 B · sha256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` · capture 2026-12-16T18:45:12Z |
| Raw rerun output `plans/work-p5-c15-rerun-s27.txt` | 55 L · 2,964 B · sha256 `00577d9bcca530812650432c21b4a5ba59f7f63e15f7e7bde7d90bfa73f20e77` |
| `PARITY.md` now | 205 L · 14,726 B · sha256 `92e07106e7b234f534a2e3c825755da5fe3edf1c6e34c83abdcd76cf3071e9e4` · ` M` (the s27 bullet; uncommitted) |
| `tests/test_ecc_decode_contract.py` | 11,579 B · `??` untracked (the bullet's subject) |

The frozen file does not record a `PARITY.md` hash, so the pre-edit document state is identified
by the frozen `listed` set (six entries) rather than by a hash.

## 2. The recorded command, and an execution caveat

The frozen file prints the set-equality program indented by four spaces inside the `python -c`
string (`phase5-results/c15-parity-doc-set-equality.txt:2-19`). Run **verbatim**, that text raises
`IndentationError: unexpected indent` at line 1 — verified in the raw record (`plans/work-p5-c15-rerun-s27.txt:7-14`) with exit 1.
The frozen outputs match the **same 17-line program with the top-level indent removed**, so the
recorded block is presentational, not runnable. The de-indented program is what was executed here
and is reproduced in the raw file:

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

Command 2 is executable verbatim: `grep -niE 'approximate[[:space:]]+parity' PARITY.md`.

## 3. Live results

Set equality (`exit 0`):

```
listed (all tests/test_*.py in PARITY.md): ['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_ecc_decode_contract.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']
listed ∩ parity-glob: ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
actual (tests/test_*parity*.py on disk): ['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']
missing (actual - listed): []
extra (listed_parity - actual): []
SET EQUALITY: PASS
```

Forbidden wording: no output, **exit 1** (grep no-match; expected for the gate).

## 4. Frozen vs live comparison

| Element | Frozen 2026-12-16T18:45:12Z | Live 2026-12-18T09:21:29Z | Change |
|---|---|---|---|
| `listed` size | 6 | **7** | +1: `tests/test_ecc_decode_contract.py` |
| `listed ∩ parity-glob` | 4 | 4 | none |
| `actual` | 4 | 4 | none |
| `missing` | `[]` | `[]` | none |
| `extra` | `[]` | `[]` | none |
| Verdict | `SET EQUALITY: PASS` | `SET EQUALITY: PASS` | none |
| Forbidden wording | no match, exit 1 | no match, exit 1 | none |

The only change is the intended one: the documented `listed` set gains the new contract test. The
parity-glob intersection, the on-disk parity set, both difference sets, the verdict and the
forbidden-wording gate are byte-for-byte identical in meaning. This matches the earlier analysis
(`plans/work-p5-parity-doc-ecc-test-s27.md:§2`): the new test is not parity-named, so adding it
cannot fail c15; the bullet only makes the shipped list truthful.

Frozen `listed` (6): `test_codec_determinism.py`, `test_codec_parity_matrix.py`,
`test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`,
`test_parity_native_locator.py`, `test_rust_dsp_cross_language.py`.

## 5. Does criterion-15 evidence need regeneration or an addendum?

**Recommendation: regenerate the c15 evidence in the new freeze (pin-only); do not rely on an
addendum to the frozen file.**

Reasons:

1. The frozen artifact is immutable and now records a `listed` set that no longer matches the
   shipped `PARITY.md`. Its closing verdict text — "filenames listed in PARITY.md equal the
   existing `tests/test_*parity*.py` files" — stays attached to a six-entry `listed` snapshot.
   An addendum would leave two files whose printed `listed` lines contradict each other, with the
   frozen one first in any reader's path.
2. The criterion itself is unaffected (the parity-glob equality is identical and PASS), so
   regeneration is cheap and mechanical: rerun the two commands at the freeze capture, record the
   new `PARITY.md` hash and the tool/host/UTC header, and pin the output. The earlier Phase 5
   re-freeze plan already classifies c15 as **REGENERATE (pin-only)**
   (`plans/work-p5-refreeze-plan-s27.md:78`), so this rerun is the bridge record until that
   freeze runs.
3. Criterion 15 proves the **current** doc/test pair. A document line changed after the evidence
   capture, so the evidence must be re-captured, not annotated; an addendum is acceptable only if
   the acceptance owner explicitly authorizes "frozen file + addendum" as the evidence form, and
   even then the frozen file is not edited.

Suggested regenerated artifact (future freeze, not written here):
`phase5-results/c15-parity-doc-set-equality-refreeze-s27.txt` — header with tool versions, host
OS, UTC, HEAD, `PARITY.md` sha256, the executable (de-indented) command text, both exit codes, the
output above, and the verdict; the old file stays as the historical 2026-12-16 capture.

Interim status: until that regeneration, this rerun record is **supporting evidence, not
acceptance**; the frozen c15 artifact remains the frozen (stale-`listed`) evidence of record.

## 6. Read-only statement

No file under `phase5-results/` was edited; the frozen c15 evidence is byte-unchanged
(`5d62a968…`, 41 L / 2,342 B). No source, test, plan or Git state was modified. The only writes are
`plans/work-p5-c15-rerun-s27.txt` and this file.