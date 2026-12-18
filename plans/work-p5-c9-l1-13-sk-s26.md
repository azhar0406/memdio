# P5-C9-L1-13-SK-S26 — All 13 lines (verbatim) of `c9-no-tolerance-grep.txt`

**Task:** Quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **13 lines / 720 bytes**, SHA-256 `a3e5cb74…e1d`, tracked and clean (HEAD blob
`b1913955…`). All 13 lines are quoted verbatim below. The record is the criterion-9 "no tolerance for
approximate / differential / float-comparison parity" evidence: a single inverted, extended-regex grep
(`! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …`) over the committed parity test sources proving that
none of the forbidden tolerance patterns appear anywhere in them. Line 1 is the header
`Exact command (run from /home/node/work/memdio):`; line 2 the command itself with a 4-space indent,
carrying the escaped `\.` in `pytest\.approx`, the `*` in `max_diff *<`, and the `1e-[0-9]` scientific
notation alternation over five target paths. Line 3 the tool-version line
(`grep (GNU grep) 3.8; GNU bash 5.2.15…`); line 4 the host-OS line (`Debian GNU/Linux 12 (bookworm),
Linux 7.0.0-38-generic x86_64`); line 5 the UTC timestamp (`2026-12-16T18:45:09Z`). After a blank line
(6) the `Scope:` block (7–9): line 7 names the verbatim file set
(`plans/phase5-exit-criteria.md` and the supervisor decision), line 8 the full path
`supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py`, and line 9 the
out-of-scope note (`is out of scope and was not scanned.`). After a blank line (10) the `Exit code: 0
(expected: inverted grep found no matches)` line (11) and the `Output:` label (12). Line 13 is the output
line `    (no output — empty match set)`, carrying an em dash — U+2014 after `no output`, with a 4-space
indent. The window is **not pure ASCII**: it carries a single em dash (U+2014, shown `M-bM-^@M-^T` under
`cat -A`) on line 13. No line carries trailing whitespace. Lines 2 and 13 use 4-space indentation.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Size (bytes) | 720 |
| Lines (`wc -l`) | 13 |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c9-no-tolerance-grep.txt` | 13 |
| Bytes | `wc -c c9-no-tolerance-grep.txt` | 720 |
| SHA-256 | `sha256sum c9-no-tolerance-grep.txt` | `a3e5cb74…e1d` |

## All 13 lines (verbatim, with line numbers)

| Line | Content |
|---|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rnE 'pytest\\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | `` |
| 7 | `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the` |
| 8 | `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py` |
| 9 | `is out of scope and was not scanned.` |
| 10 | `` |
| 11 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 12 | `Output:` |
| 13 | `    (no output — empty match set)` |

Raw verbatim (no prefix):

```
Exact command (run from /home/node/work/memdio):
    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the
supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py
is out of scope and was not scanned.

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```
