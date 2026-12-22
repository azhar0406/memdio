# P5-C9-GREP-QUICK-S25 — s25 (criterion 9 / 10 grep sub-criteria read-only)

**Mode:** READ-ONLY. Only this file was written. No source or evidence files edited, no git mutations.

## Criterion 9 — "No numeric tolerance" (grep sub-criterion)
- File: `phase5-results/c9-no-tolerance-grep.txt`
- Exact command (run from `/home/node/work/memdio`):
  ```
  ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
  ```
- Tool version: `grep (GNU grep) 3.8`; `bash 5.2.15(1)-release x86_64-pc-linux-gnu`.
- Host OS: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`.
- UTC timestamp: `2026-12-16T18:45:09Z`.
- **Inner grep exit code**: `1` (no matches found).
- Negated (`! grep ...`) exit code: **`0`** (expected: inverted grep finds no matches → green).
- Output: `(no output — empty match set)`.
- Verdict: **PASS** (exit 0 after inversion). Header present but marked "needs redo/header" in INDEX §Present but needs redo/header (c9).

## Criterion 10 — "No `_PyMC` authority" (grep sub-criterion)
- File: `phase5-results/c10-no-pymc-grep.txt`
- Exact command (run from `/home/node/work/memdio`):
  ```
  ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
  ```
- Inner grep exit code: `1` (no matches found).
- Negated (`! grep ... | grep -v 'DSP'`) exit code: **`0`** (expected: inverted grep finds no matches → green).
- Output: `(no output — empty match set)`.
- Verdict: **PASS** (exit 0 after inversion). Header incomplete per plan S3 (missing tool version/host/UTC header block).

## Summary

| Criterion | File | Inner grep exit | Negated exit | Result |
|---|---|---|---|---|
| 9 | c9-no-tolerance-grep.txt | 1 | 0 | PASS |
| 10 | c10-no-pymc-grep.txt | 1 | 0 | PASS |

Both sub-criteria produce exit code 0 when negated, matching the documented expected behavior ("inverted grep found no matches"). The only open items are the missing/incomplete headers on these files (per plan S3) and the earlier note that c9's command uses a wrong file set (`grep -r -v ... plans/phase5-exit-criteria.md` vs. intended inverted grep over the parity test file set).
