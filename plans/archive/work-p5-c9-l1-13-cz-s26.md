# P5-C9-L1-13-CZ-S26 — All 13 lines (verbatim) of `c9-no-tolerance-grep.txt`

**Task:** Quote all 13 lines of `phase5-results/c9-no-tolerance-grep.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **13 lines / 720 bytes**, SHA-256 `a3e5cb74…09e1d`, tracked and clean (HEAD blob
`b1913955…`). All 13 lines are quoted verbatim below. The file is the criterion-9 "no numeric-tolerance"
evidence record: it states the exact inverted-`grep` command that was run (line 1–2), the tool/versions
and host/environment block (lines 3–5), a blank line (line 6), the scope statement describing the
verbatim criterion-9 file set and the out-of-scope file (lines 7–9), a blank line (line 10), the exit
code and the `Output:` header (lines 11–12), and the result line reporting no matches — which carries an
em dash (—, U+2014, shown `M-bM-^@M-^T` under `cat -A`) on line 13. The window is **not pure ASCII**:
line 13 carries a single em dash. No line carries trailing whitespace.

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
|---:|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | *(blank)* |
| 7 | `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the` |
| 8 | `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py` |
| 9 | `is out of scope and was not scanned.` |
| 10 | *(blank)* |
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

## Notes on the window

- **Lines 1–2** — the exact inverted-`grep` command. Line 2 begins with a 4-space indent and a `!`
  (a bash history-expansion marker indicating the command was run via history), then
  `grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'` over the test file set
  `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, and
  `memdio-rs/tests/byte_parity.rs`. The regex uses a literal dot (`\.approx`) and alternation.
- **Lines 3–5** — tool/versions and host/environment: GNU grep 3.8, GNU bash 5.2.15, Debian
  GNU/Linux 12 (bookworm), and the UTC timestamp `2026-12-16T18:45:09Z`.
- **Line 6** — blank.
- **Lines 7–9** — the scope statement: the verbatim criterion-9 file set per
  `plans/phase5-exit-criteria.md` and the supervisor decision in `decisions.md` (2026-12-13), with
  `tests/test_rust_dsp_cross_language.py` explicitly out of scope and not scanned.
- **Line 10** — blank.
- **Line 11** — `Exit code: 0 (expected: inverted grep found no matches)`.
- **Line 12** — the `Output:` header.
- **Line 13** — the result: `    (no output — empty match set)`, carrying an em dash (U+2014, shown
  `M-bM-^@M-^T` under `cat -A`) after `no output`; the line is indented four spaces.
- Lines 2, 12, 13 use a four-space left indent; the rest are flush-left. No line has trailing whitespace
  (confirmed via `cat -A`).

## Non-ASCII inventory (window L1–13)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 13 |

Under `cat -A` the em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

All 13 lines of `c9-no-tolerance-grep.txt` (720 B / 13 L, tracked and clean, blob `b1913955…`) are
quoted verbatim above. The record states the exact inverted-`grep` command (lines 1–2), the tool/host/
environment block (lines 3–5), the scope statement with the out-of-scope file (lines 7–9), the exit code
and `Output:` header (lines 11–12), and the no-results result line `    (no output — empty match set)`
(line 13, carrying an em dash U+2014). The only non-ASCII character in the file is that em dash on line
13; no line carries trailing whitespace.
