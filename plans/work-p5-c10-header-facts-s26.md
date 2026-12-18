# P5-C10 Header Facts (s26)

**Task:** Verify the C10 evidence header fields against the 4-field requirement, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:0xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Evidence file

`phase5-results/c10-no-pymc-grep.txt` — 447 B, SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, tracked (yes), unmodified (empty `git status --porcelain`).

## 2. The 4-field requirement

The repo's own acceptance check (`plans/phase5-ci-capture-recipe-fix-s24.md:346`) asserts that a header contains exactly these four labels: `Exact command:`, `Tool versions:`, `Host OS:`, `UTC timestamp:`.

| Required field | Present in the C10 header? | Value |
|---|---|---|
| `Exact command:` | YES | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` (run from `/home/node/work/memdio`) |
| `Tool versions:` | YES | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release` |
| `Host OS:` | YES | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| `UTC timestamp:` | YES | `2026-12-16T18:45:09Z` |

All **4/4** fields are present (the header spells the second one `Tool version:` singular; same field). It additionally records exit code 0 and the empty output.

## 3. INDEX disagreement

`phase5-results/INDEX.md:20` still says C10 is "PRESENT, INCOMPLETE HEADER … Missing tool version/host/UTC header per plan S3", repeated at `:41` and `:51`. That is stale: the live file contains all four required fields. (The file's mtime is 2026-12-16 18:45, while the INDEX was written on 2026-12-17, so the header was added after the INDEX row's basis.)

## 4. Content check

Re-running the recorded command today gives inverted-grep exit 0 and zero remaining lines (two raw `_PyMC` matches are filtered by the `DSP` exclusion), matching the file's "Output: (no output — empty match set)". This is a current-HEAD observation, not proof the 2026-12-16 run saw the same tree.

## 5. Verdict

The C10 evidence header meets the 4-field requirement (4/4). The INDEX entries calling it incomplete-header are stale and should be corrected by their owner; no defect in the evidence file itself.
