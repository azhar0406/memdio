# P5-C15-HEADER-CHECK-AN-S26 — First 5 lines (verbatim), size, and SHA-256 of `phase5-results/c15-parity-doc-set-equality.txt`

**Task:** Record the first 5 lines of `phase5-results/c15-parity-doc-set-equality.txt` verbatim, plus the
file's size and SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `head`, `cat` (with `cat -A` for whitespace), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **41 lines / 2,342 bytes**, SHA-256 `5d62a968…`, tracked and clean (HEAD blob `2adfcc8e…`). The
first 5 lines are quoted verbatim below; lines 2–5 are indented 4 spaces (they are the start of a Python
`-c` script embedded in the evidence header).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size (bytes) | 2,342 |
| Lines (`wc -l`) | 41 |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git blob | `2adfcc8ea879b99bab1d6a8c6338ffd5a5ff2078` |
| Tracked / clean | yes / 0 changes |

## First 5 lines (verbatim)

```
Exact command 1 (set-equality check, run from /home/node/work/memdio):
    .venv/bin/python -c "
    import re, sys, glob, fnmatch
    from pathlib import Path
    md = Path('PARITY.md').read_text()
```

Notes:

- Line 1 is an unindented header line describing "command 1 (set-equality check)".
- Lines 2–5 are indented 4 spaces and begin a Python one-liner (`python -c "..."`) whose body imports
  `re`, `sys`, `glob`, `fnmatch`, `Path`, and reads `PARITY.md`.

## Size and hash

| Measure | Value |
|---|---|
| Bytes (`wc -c`) | 2,342 |
| Lines (`wc -l`) | 41 |
| SHA-256 (`sha256sum`) | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`phase5-results/c15-parity-doc-set-equality.txt` is **41 lines / 2,342 bytes**, SHA-256
`5d62a968…`, tracked and clean (blob `2adfcc8e…`). Its first 5 lines are quoted verbatim above: a
set-equality-command header line followed by the opening of an embedded Python `python -c` script
(`import re, sys, glob, fnmatch`; `from pathlib import Path`; `md = Path('PARITY.md').read_text()`).
