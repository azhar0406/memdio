# P5-C3-EVIDENCE-EXIT-LINES-AO-S26 — Exit-code / verdict lines of `c3-native-python-byte-parity-final-s24.txt` with line numbers

**Task:** Quote all exit-code / verdict lines of
`phase5-results/c3-native-python-byte-parity-final-s24.txt`, with their line numbers.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `nl`, `head`/`sed`, and `grep`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file has **73 lines / 5,516 bytes**, tracked and clean (HEAD blob `c26f0384…`). Six lines carry an
exit-code or verdict token. All are quoted verbatim below with their line numbers.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size (bytes) | 5,516 |
| Lines (`wc -l`) | 73 |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| Tracked / clean | yes / 0 changes |

## Exit-code / verdict lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 14 | `#   snapshot self-verification: RESULT: PASS` |
| 61 | `exit code: 0` |
| 68 | `11 passed in 1.29s` |
| 71 | `VERIFY SUMMARY:` |
| 72 | `  run 1: exit code 0; output_bytes=793` |
| 73 | `  C3-VERDICT=PASS` |

Full verbatim reproduction of the affected lines (from `nl -ba`):

```
14:#   snapshot self-verification: RESULT: PASS
61:exit code: 0
68:11 passed in 1.29s
71:VERIFY SUMMARY:
72:  run 1: exit code 0; output_bytes=793
73:  C3-VERDICT=PASS
```

## Interpretation

- **Line 14** — the snapshot self-verification verdict: `RESULT: PASS` (a comment line, `#`-prefixed).
- **Line 61** — exit code of RUN 1's pytest invocation: `0` (success).
- **Line 68** — pytest pass summary: `11 passed in 1.29s` (the run's pass verdict).
- **Lines 71–73** — the verification summary block: line 72 records `run 1: exit code 0; output_bytes=793`
  and line 73 states the final verdict `C3-VERDICT=PASS`.

All verdict/exit-code tokens are internally consistent: exit code `0` on both line 61 and line 72, and the
run produced 11 passing tests with a `PASS` self-verification (line 14) and a final `C3-VERDICT=PASS`
(line 73).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

The exit-code / verdict lines of
`phase5-results/c3-native-python-byte-parity-final-s24.txt` (73 lines / 5,516 B, tracked and clean, blob
`c26f0384…`) are, verbatim with line numbers: line 14 `#   snapshot self-verification: RESULT: PASS`; line
61 `exit code: 0`; line 68 `11 passed in 1.29s`; line 71 `VERIFY SUMMARY:`; line 72
`  run 1: exit code 0; output_bytes=793`; and line 73 `  C3-VERDICT=PASS`. The run's exit code is 0 and the
final verdict is `PASS`.
