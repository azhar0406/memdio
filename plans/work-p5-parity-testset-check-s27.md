# P5 Parity Test-Set Check — s27 (read-only)

**Date:** 2026-12-18 · **Tree:** `phase5-parity` @ `e1b9066` + uncommitted working-tree changes.
**Mode:** READ-ONLY — no source/doc/plans files edited, no git stage/commit/revert. Only this file was created.

Objective: enumerate `tests/test_*parity*.py` on disk, compare to `PARITY.md` §4 claimed-target references and the c15 evidence claim; confirm no new parity-named test was added by s27 and that `tests/test_ecc_decode_contract.py` is documented in PARITY.md §4.

## 1. On-disk parity-named test set (tracked at HEAD)

`tests/test_*parity*.py` (4 files, all tracked, 0 untracked):

| File | Lines | Bytes | md5 |
|---|---|---|---|
| `tests/test_codec_parity_matrix.py` | 526 | 22,337 | `9a6996c6...` |
| `tests/test_loader_pipeline_parity.py` | 485 | 18,049 | `3689f0ae...` |
| `tests/test_native_python_byte_parity.py` | 436 | 17,529 | `83800e1f...` |
| `tests/test_parity_native_locator.py` | 147 | 5,247 | `a73b69fe...` |

Total: 1,594 lines / 63,162 B — matches `plans/work-p5-c15-file-ls-s26.md` ("4 parity-named files, 1,594 L / 63,162 B"). Last commits: `dfdef82` (s24) for the parity files and `df4d6f9` for the parity matrix; none carry s27 provenance.

Note: `tests/test_codec_determinism.py` is deliberately **NOT** matched by the `test_*parity*.py` glob (C5 determinism file) and is likewise tracked at HEAD. Likewise `tests/_parity_native.py` (helper) and `tests/parity_vectors/` are tracked but are not `tests/test_*parity*.py`-form test files.

## 2. PARITY.md §4 Claimed Test Targets

`PARITY.md` §4 (lines 147–155, live read): one line per bullet, plus a `### §5.1` heading at line ~157. Full text of the §4 list:

```
## §4 Claimed Test Targets

The following test files define the parity test suite:

- `tests/test_native_python_byte_parity.py`          (line 149)
- `tests/test_codec_determinism.py`                  (line 150)
- `tests/test_codec_parity_matrix.py`                (line 151)
- `tests/test_loader_pipeline_parity.py`             (line 152)
- `tests/test_parity_native_locator.py`              (line 153)
- `tests/test_ecc_decode_contract.py`                (line 154)
```

The regex-based `PARITY.md` scan (`tests/test_[A-Za-z0-9_]+\.py`) additionally catches `tests/test_rust_dsp_cross_language.py`, which appears elsewhere in the doc (L20, §N5 table L46) as a non-parity DSP cross-check — it is NOT in the §4 Claimed Test Targets list and is not a `test_*parity*.py`-named file.

## 3. Set-equality re-run (the exact c15 command, live)

```
.venv/bin/python -c "
import re, sys, glob, fnmatch
from pathlib import Path
md = Path('PARITY.md').read_text()
listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))
actual = set(glob.glob('tests/test_*parity*.py'))
listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}
missing = actual - listed
extra = listed_parity - actual
print('listed (all):', sorted(listed))
print('listed ∩ parity-glob:', sorted(listed_parity))
print('actual (parity-glob):', sorted(actual))
print('missing (actual - listed):', sorted(missing))
print('extra (listed_parity - actual):', sorted(extra))
print('SET EQUALITY:', 'FAIL' if (missing or extra) else 'PASS')
"
```

Output:
- listed (all): `['tests/test_codec_determinism.py', 'tests/test_codec_parity_matrix.py', 'tests/test_ecc_decode_contract.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py', 'tests/test_rust_dsp_cross_language.py']`
- listed ∩ parity-glob: `['tests/test_codec_parity_matrix.py', 'tests/test_loader_pipeline_parity.py', 'tests/test_native_python_byte_parity.py', 'tests/test_parity_native_locator.py']`
- actual (parity-glob): same 4, in the same order
- missing: `[]`
- extra: `[]`
- **SET EQUALITY: PASS**

## 4. s27 additions — is anything new?

Working-tree status (`git status --short`), scoped to `tests/` and the doc:

- `tests/`: only **one** untracked file — `tests/test_ecc_decode_contract.py` (`??`). No other untracked test file; all 4 parity-named files and `tests/test_codec_determinism.py` are tracked at HEAD.
- `PARITY.md`: `M` (modified) — single-line insertion `tests/test_ecc_decode_contract.py` into §4 (`git diff`: 1 insertion, 0 deletions; index `ff9e3e8..fbd7ce9`).

`git log --follow -- tests/test_ecc_decode_contract.py` → **no history** (untracked at HEAD, mtime 2026-12-18 09:09). No parity-named file is untracked or newer than s27. s27's doc change does not touch the parity-glob set.

`tests/test_ecc_decode_contract.py` is NOT parity-named (name does not match `test_*parity*.py`), so per the c15 set-equality definition it is not an s27 addition to the parity test set. It also is not the `tests/test_*parity*.py`-glob member; it is a C16 contract file documented in PARITY.md §4 by the same s27 edit.

## 5. Verdicts

| Check | Verdict |
|---|---|
| (a) Set equality: PARITY.md §4 parity-glob list == `tests/test_*parity*.py` on disk | **PASS** — `listed ∩ actual` = 4/4; `missing` and `extra` both empty. PASS holds even with the s27 doc line added. |
| (b) No new parity-named test added by s27 | **PASS** — the only s27-new untracked test file is `tests/test_ecc_decode_contract.py`, which is not parity-named; all parity-glob files are tracked at HEAD with unchanged content. |
| (c) `tests/test_ecc_decode_contract.py` documented in PARITY.md §4 | **YES** — added as the 6th bullet at line 154; `git diff` shows exactly this 1-line insertion (`+- tests/test_ecc_decode_contract.py`). |

Note on (a): the §4 claimed-targets list is a **superset** of the parity glob by design (determinism and ECC-contract files are C5/C16 files also listed as claimed targets, and are not parity-named). The c15 criterion itself only checks the glob-intersection, so the s27 doc line does not affect c15's verdict — the PASS is preserved with or without the bullet.

## 6. Evidence citations

- `PARITY.md` §4 lines 144–155 (live read): full claimed-targets list, including the s27-added bullet at line 154.
- `plans/work-p5-c15-file-ls-s26.md`: c15 "4 parity-named files, 1,594 L / 63,162 B" (matches live `ls`/`md5sum`).
- `plans/work-p5-c15-rerun-s27.md`: s27-time rerun of the exact set-equality command at 2026-12-18, both pre-edit and post-edit runs report `SET EQUALITY: PASS` — verbatim stdout lines `missing = []` / `extra = []` / `SET EQUALITY: PASS`.
- `plans/work-p5-c15-evidence-verify-cb-s26.md`: c15 evidence identity/INDEX row 15 verbatim `PRESENT`.
- `status.md` 2026-12-18 09:13 (two entries): s27 doc edit ("before sha `bc324e92…`, after `92e07106…`") and s27 ECC contract +42 green — consistent with the untracked file at hand.
- Live `sha256sum PARITY.md`: `92e07106e7b234f534a2e3c825755da5fe3edf1c6e34c83abdcd76cf3071e9e4` (205 L, working-tree, modified at HEAD `e1b9066`).
- Live `git status --short`: `?? tests/test_ecc_decode_contract.py` (the only untracked test file); `git diff PARITY.md` → 1 insertion.
- Live `md5sum` (this session): `9a6996c6…` (codec_parity_matrix), `3689f0ae…` (loader_pipeline_parity), `83800e1f…` (native_python_byte_parity), `a73b69fe…` (parity_native_locator), `982b7fd0…` (ecc_decode_contract).

## 7. Untracked / caveats

- `tests/test_ecc_decode_contract.py` is untracked (s27 C16 work, not this check); it is NOT staged by this check. Its content is not re-verified here; only its presence/absence against the glob and against PARITY.md §4 is.
- PARITY.md is modified in the working tree (1-line addition). This is exactly the s27 state the check is scoped to; it is NOT reverted or committed.
- The 6th §4 bullet does not participate in the c15 set-equality check (it is not parity-named) and is documented in this file as such, not as a defect.

## 8. Read-only statement

No files other than this plan were written. No `git add`, `commit`, `revert`, `checkout`, `stash`, or `rm` was run. No network access. No benchmarks.
