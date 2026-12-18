# P5-C10-L1-9-FF-S26 — All 9 lines (verbatim) of `c10-no-pymc-grep.txt`

**Task:** Quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **9 lines / 447 bytes**, SHA-256 `311b2b00…a4c`, tracked and clean (HEAD blob
`d86eb476…`). All 9 lines are quoted verbatim below. The file is the criterion-10 "no PyMC symbol"
evidence record: it states the exact `grep` command that was run (line 1–2), the tool/versions and
host/environment block (lines 3–5), a blank line (line 6), the exit code line (line 7), the `Output:`
header (line 8), and the result line reporting no matches — which carries an em dash (—, U+2014,
shown `M-bM-^@M-^T` under `cat -A`) on line 9. The window is **not pure ASCII**: line 9 carries a single
em dash. No line carries trailing whitespace.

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
| SHA-256 | `sha256sum c10-no-pymc-grep.txt` | `311b2b00…a4c` |

## All 9 lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | *(blank)* |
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

## Notes on the window

- **Lines 1–2** — the exact `grep` command. Line 1 is the header (`Exact command …`); line 2 begins
  with a 4-space indent and a `!` (a bash history-expansion marker), then
  `grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'`.
  The pattern is `_PyMC`; the second `grep -v 'DSP'` removes any DSP-related lines.
- **Lines 3–5** — tool/versions and host/environment: GNU grep 3.8, GNU bash 5.2.15,
  Debian GNU/Linux 12 (bookworm), and the UTC timestamp `2026-12-16T18:45:09Z`.
- **Line 6** — blank.
- **Line 7** — `Exit code: 0 (expected: inverted grep found no matches)`.
- **Line 8** — the `Output:` header.
- **Line 9** — the result: `    (no output — empty match set)`, carrying an em dash (—, U+2014, shown
  `M-bM-^@M-^T` under `cat -A`) after `no output`; the line is indented four spaces.
- Lines 2 and 9 use a four-space left indent; the rest are flush-left. No line has trailing whitespace
  (confirmed via `cat -A`).

## Non-ASCII inventory (window L1–9)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 9 |

Under `cat -A` the em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

All 9 lines of `c10-no-pymc-grep.txt` (447 B / 9 L, tracked and clean, blob `d86eb476…`) are quoted
verbatim above. The record states the exact `grep` command (line 2: `grep -rn '_PyMC' … | grep -v 'DSP'`
over the parity/test files and `PARITY.md`), the tool/host/environment block (lines 3–5), the blank line
(6), the exit-code line (7), the `Output:` header (8), and the no-results line `    (no output — empty
match set)` (line 9, carrying an em dash U+2014). The only non-ASCII character in the file is that em
dash on line 9; no line carries trailing whitespace.
