# P5-C8-RED-CONTENT-W-S26 — Last 8 lines of `c8-red-leg-scratch-venv.txt`, verbatim

**Task:** Quote the last 8 lines of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `tail`, `nl`, `od`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`phase5-results/c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 bytes**, tracked and clean (HEAD
blob `5e45c44f…`). Its last 8 lines are absolute lines **627–634**. Line 634 is a trailing blank line
(the file ends with `\n\n` after line 633, confirmed with `od -c`). All 8 lines are quoted verbatim below
with their exact line numbers.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size (bytes) | 35,134 |
| Lines (`wc -l`) | 634 |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git blob | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| Tracked / clean | yes / 0 changes |

## Last 8 lines (verbatim, absolute line numbers 627–634)

```
627:	grep_PASS red-single.log :: ERROR at setup of test_zlib_stream_c0_c5
628:	grep_PASS neg.log :: skipped
629:	grep_PASS green.log :: 11 passed
630:	forbidden_ABSENT red-full.log
631:	forbidden_ABSENT red-single.log
632:	forbidden_ABSENT neg.log
633:	forbidden_ABSENT green.log
634:	
```

(Line 634 is a trailing empty line.)

## What these lines say

The footer of this "red-leg" scratch run is a verification summary:

- **`grep_PASS`** lines (627–629): the expected markers were found — `red-single.log` carries the
  `ERROR at setup of test_zlib_stream_c0_c5` (the red leg), `neg.log` is `skipped`, and `green.log`
  reports `11 passed`.
- **`forbidden_ABSENT`** lines (630–633): the four forbidden red-leg artifacts are confirmed absent
  from the full run logs — `red-full.log`, `red-single.log`, `neg.log`, and `green.log` all correctly
  contain none of the forbidden content.

Line 634 is a blank line; `od -c` of the file tail shows `... en.log\n\n` (the final `green.log` line
633 followed by two newline bytes), so the trailing blank line 634 is the file's terminating newline.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No file under `phase5-results` was created, moved, deleted, or
modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

The last 8 lines of `c8-red-leg-scratch-venv.txt` (absolute lines 627–634, quoted verbatim above) are a
verification footer: the `grep_PASS` markers for the red leg (`test_zlib_stream_c0_c5` ERROR setup), the
skipped negative case, and `11 passed` green tests, followed by the `forbidden_ABSENT` confirmation that
`red-full.log`, `red-single.log`, `neg.log`, and `green.log` contain none of the forbidden content, with
line 634 a trailing blank line.
