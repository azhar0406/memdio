# P5-C10-L1-9-BU-S26 — All 9 lines (verbatim) of `c10-no-pymc-grep.txt`

**Task:** Quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **9 lines / 447 bytes**, SHA-256 `311b2b00…7a4c`, tracked and clean (HEAD blob
`d86eb476…`). It is a complete, short grep-evidence record for criterion-10 (no `_PyMC` reference): a
command label (line 1), the exact `grep -rn '_PyMC'` command over the parity test files and `PARITY.md`
(line 2), the tool versions (line 3), the host OS (line 4), the UTC timestamp (line 5), a blank line
(line 6), the exit-code line (line 7), an `Output:` header (line 8), and the closing
`(no output — empty match set)` line (line 9). The window contains **one non-ASCII character**: an em
dash (—, U+2014) on line 9.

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
| SHA-256 | `sha256sum c10-no-pymc-grep.txt` | `311b2b00…7a4c` |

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

- **Line 1** — the command label (`Exact command (run from /home/node/work/memdio):`).
- **Line 2** — the exact `grep -rn '_PyMC'` command over `tests/test_*parity*.py`,
  `tests/test_codec_parity_matrix.py`, and `PARITY.md`, piped to `grep -v 'DSP'`. The line begins with
  a literal `!` marker (a shell history-expansion marker preserved in the record).
- **Line 3** — tool versions: GNU grep 3.8, GNU bash 5.2.15(1).
- **Line 4** — host OS: Debian GNU/Linux 12 (bookworm), kernel 7.0.0-38-generic x86_64.
- **Line 5** — UTC timestamp: 2026-12-16T18:45:09Z.
- **Line 6** — blank.
- **Line 7** — exit code: 0, with the note that the inverted grep found no matches.
- **Line 8** — `Output:` header.
- **Line 9** — the closing result: `(no output — empty match set)`, containing an em dash (—, U+2014).

## Non-ASCII inventory (whole file)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 9 |

This is the only non-ASCII character in the file.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

All 9 lines of `c10-no-pymc-grep.txt` (447 B / 9 L, tracked and clean, blob `d86eb476…`) are quoted
verbatim above. This complete record is the criterion-10 grep evidence: the command label, the exact
`grep -rn '_PyMC'` command over the parity test files plus `PARITY.md` (piped to `grep -v 'DSP'`), GNU
grep 3.8 / bash 5.2.15, Debian 12 bookworm, the 2026-12-16T18:45:09Z timestamp, the exit-code line (0, no
matches), and the `Output:` block ending in `(no output — empty match set)`. The only non-ASCII character
is an em dash (U+2014) on line 9.
