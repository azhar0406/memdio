# P5-C9-L1-13-LM-S26 — All 13 lines (verbatim) of `c9-no-tolerance-grep.txt`

**Task:** Quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **13 lines / 720 bytes**, SHA-256 `a3e5cb74…09e1d`, tracked and clean (HEAD blob
`b1913955…`). All 13 lines are quoted verbatim below. The file is the criterion-9 "zero-tolerance grep"
evidence record. It states the inverted, no-tolerance grep command (line 2) that searches the
criterion-9 file set for any of the forbidden tolerance predicates — `pytest.approx`, a `max_diff`
assignment, or a `1e-<digits>` float literal — and asserts that the command found **no matches** (exit
code 0). The record covers: the command header (line 1); the inverted `grep` command itself (line 2,
an inverted `! grep -rnE` over `tests/test_*parity*.py`,
`tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, and `memdio-rs/tests/byte_parity.rs`,
carrying `pytest\.approx`, `max_diff *<`, and `1e-[0-9]` in its pattern); the tool-version line
(line 3, GNU grep 3.8); the host-OS line (line 4, Debian bookworm, Linux 7.0.0-38-generic); the UTC
timestamp (line 5); a blank line (line 6); the scope paragraph (lines 7–9, citing `plans/phase5-exit-criteria.md`
and the `decisions.md` 2026-12-13 supervisor decision, and excluding
`tests/test_rust_dsp_cross_language.py`); a blank line (line 10); the exit-code line (line 11, `Exit code: 0`
with the note that the inverted grep found no matches); the `Output:` line (line 12); and the closing
`no output — empty match set` line (line 13, carrying an em dash — U+2014). The window is **not pure
ASCII**: it carries a single em dash (U+2014, shown `M-bM-^@M-^T` under `cat -A`) on line 13. No line
carries trailing whitespace.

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
| SHA-256 | `sha256sum c9-no-tolerance-grep.txt` | `a3e5cb74…09e1d` |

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
