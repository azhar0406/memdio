# P5-C10-L1-9-FACTS-AZ-S26 — All 9 lines (verbatim) of `c10-no-pymc-grep.txt`

**Task:** Quote all 9 lines of `phase5-results/c10-no-pymc-grep.txt` verbatim, with SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`, `cat -A`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`c10-no-pymc-grep.txt` is **9 lines / 447 bytes**, SHA-256 `311b2b00…07a4c`, tracked and clean (HEAD blob
`d86eb476…`). All 9 lines are quoted verbatim below. The file documents an inverted grep (`! grep -rn
'_PyMC' …`) that found no matches, so the exit code is `0`. Line 9 carries an em dash (—, U+2014).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c10-no-pymc-grep.txt` |
| Size (bytes) | 447 |
| Lines (`wc -l`) | 9 |
| SHA-256 | `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c` |
| Git blob | `d86eb476f42ca6ce5cadf65acb73b4a218fd19fd` |
| Tracked / clean | yes / 0 changes |

## All 9 lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `Exact command (run from /home/node/work/memdio):` |
| 2 | `    ! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'` |
| 3 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| 4 | `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | ``(blank) |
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

## Interpretation

- **Line 2** — the inverted grep: `! grep -rn '_PyMC' …`, whose purpose is to confirm the parity tests and
  `PARITY.md` contain **no** `._PyMC` reference (the `DSP` matches being explicitly excluded).
- **Line 7** — `Exit code: 0`: because the inverted search matched nothing, the exit code is `0`, the
  expected, required outcome.
- **Line 9** — the output is empty (`(no output — empty match set)`), where the em dash is U+2014.

All facts are internally consistent: the inverted grep matched nothing (line 9), so exit code is `0`
(line 7), satisfying the "no PyMC" requirement for this criterion.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

All 9 lines of `c10-no-pymc-grep.txt` (447 B / 9 L, tracked and clean, blob `d86eb476…`) are quoted verbatim
above. The evidence documents an inverted `grep -rn '_PyMC' …` that matched nothing (empty output, line 9),
so the exit code is `0` (line 7) — consistent with the criterion.
