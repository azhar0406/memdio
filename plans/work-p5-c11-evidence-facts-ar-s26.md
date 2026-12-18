# P5-C11-EVIDENCE-FACTS-AR-S26 — Size / lines / SHA-256 and exit line of `c11-no-conditional-ecc-grep.txt`

**Task:** Verify the size, line count, SHA-256, and exit line of
`phase5-results/c11-no-conditional-ecc-grep.txt`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `grep`, `nl`/`tail`/`cat -A`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`c11-no-conditional-ecc-grep.txt` is **9 lines / 399 bytes**, SHA-256
`8c002f6e…ad11e`, tracked and clean (HEAD blob `004f8a83…`). The single exit line is quoted verbatim below
with its line number. The evidence records an inverted `grep` (`! grep -n 'except ImportError'
...`) that found **no matches**, so the exit code is `0`.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Size (bytes) | 399 |
| Lines (`wc -l`) | 9 |
| SHA-256 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| Git blob | `004f8a83f6d800016d71de4d8e8e76616075dcbd` |
| Tracked / clean | yes / 0 changes |

## Size / line-count confirmation

| Measure | Command | Result |
|---|---|---:|
| Lines | `wc -l c11-no-conditional-ecc-grep.txt` | 9 |
| Bytes | `wc -c c11-no-conditional-ecc-grep.txt` | 399 |
| SHA-256 | `sha256sum c11-no-conditional-ecc-grep.txt` | `8c002f6e…ad11e` |

## Full content (verbatim, with line numbers)

```
1	Exact command (run from /home/node/work/memdio):
2	    ! grep -n 'except ImportError' memdio/core/encoder.py
3	Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
4	Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5	UTC timestamp: 2026-12-16T18:45:09Z
6	(blank)
7	Exit code: 0 (expected: inverted grep found no matches)
8	Output:
9	    (no output — empty match set)
```

## Exit line (verbatim, with line number)

| Line | Content |
|---:|---|
| 7 | `Exit code: 0 (expected: inverted grep found no matches)` |

## Interpretation

- The evidence documents an inverted grep, `! grep -n 'except ImportError' memdio/core/encoder.py` (line 2),
  whose purpose is to confirm that the encoder contains **no** `except ImportError` guarded branches.
- **Line 7** — `Exit code: 0`: because the inverted search found no matches, the command's exit code is
  `0`, which is the expected, required outcome for this criterion.
- **Lines 8–9** — the output is empty (`(no output — empty match set)`), where line 9 carries an em dash
  (—, U+2014).

All facts are internally consistent: the inverted grep matched nothing (line 9), so exit code is `0`
(line 7), satisfying the "no conditional `except ImportError`" requirement.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`c11-no-conditional-ecc-grep.txt` is **9 lines / 399 bytes**, SHA-256 `8c002f6e…ad11e`, tracked and clean
(blob `004f8a83…`). Its exit line is verbatim: line 7 `Exit code: 0 (expected: inverted grep found no
matches)`. The inverted `grep -n 'except ImportError' memdio/core/encoder.py` matched nothing (empty output,
line 9), so the exit code is `0` — consistent with the criterion.
