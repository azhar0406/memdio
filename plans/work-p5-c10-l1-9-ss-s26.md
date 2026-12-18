# P5-C10-L1-9-SS-S26 — All 9 lines (verbatim) of `c10-no-pymc-grep.txt`

**Task:** Quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **9 lines / 447 bytes**, SHA-256 `311b2b00…07a4c`, tracked and clean (HEAD blob
`d86eb476…`). All 9 lines are quoted verbatim below. The record is the criterion-10 "no PyMC /
`_PyMC` symbol grep" evidence: a single inverted, extended-regex grep (`! grep -rn '_PyMC' …`) over the
committed parity sources plus `PARITY.md`, piped through `grep -v 'DSP'` to filter out legitimate DSP
matches, proving that the forbidden ` _PyMC ` symbol does not appear. Line 1 is the header
`Exact command (run from /home/node/work/memdio)`; line 2 the command itself with a 4-space indent,
carrying the quoted pattern `'_PyMC'`, the parity test globs (`tests/test_*parity*.py`,
`tests/test_codec_parity_matrix.py`), `PARITY.md`, and the pipe `| grep -v 'DSP'`. Line 3 the tool-version
line (`grep (GNU grep) 3.8; GNU bash 5.2.15…`); line 4 the host-OS line
(`Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`); line 5 the UTC timestamp
(`2026-12-16T18:45:09Z`). After a blank line (6) the `Exit code: 0 (expected: inverted grep found no
matches)` line (7) and the `Output:` label (8). Line 9 is the output line
`    (no output — empty match set)`, carrying an em dash — U+2014 after `no output`, with a 4-space
indent. The window is **not pure ASCII**: it carries a single em dash (U+2014, shown `M-bM-^@M-^T` under
`cat -A`) on line 9. No line carries trailing whitespace. Lines 2 and 9 use 4-space indentation.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Size (bytes) | 447 |
| Lines (`wc -l`) | 9 |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c10-no-pymc-grep.txt` | 9 |
| Bytes | `wc -c c10-no-pymc-grep.txt` | 447 |
| SHA-256 | `sha256sum c10-no-pymc-grep.txt` | `311b2b00…07a4c` |

## All 9 lines (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | `` |
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 8 | `Output:` |
| 9 | `    (no output — empty match set)` |

Raw verbatim (no prefix):

```
Exact command (run from /home/node/work/memdio):
    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```
