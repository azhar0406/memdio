# P5-C2-EVIDENCE-FACTS-AP-S26 — Size / lines / SHA-256 and exit lines of `c2-byte-parity-final-s24.txt`

**Task:** Verify the size, line count, SHA-256, and exit / verdict lines of
`phase5-results/c2-byte-parity-final-s24.txt`.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `grep`, `sed`/`nl`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`c2-byte-parity-final-s24.txt` is **148 lines / 7,551 bytes**, SHA-256
`b3edf050…d757`, tracked and clean (HEAD blob `bf78e7d4…`). Its exit / verdict lines are quoted verbatim
below with line numbers. All are consistent: the run exited 0, the test result reported 72 passed / 0
failed, and the final verdict is `PASS`.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c2-byte-parity-final-s24.txt` |
| Size (bytes) | 7,551 |
| Lines (`wc -l`) | 148 |
| SHA-256 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` |
| Git blob | `bf78e7d409387e350768268e9ac3d8dbc4a811c3` |
| Tracked / clean | yes / 0 changes |

## Size / line-count confirmation

| Measure | Command | Result |
|---|---|---:|
| Lines | `wc -l c2-byte-parity-final-s24.txt` | 148 |
| Bytes | `wc -c c2-byte-parity-final-s24.txt` | 7,551 |
| SHA-256 | `sha256sum c2-byte-parity-final-s24.txt` | `b3edf050…d757` |

## Exit / verdict lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 14 | `#   snapshot self-verification: RESULT: PASS` |
| 60 | `exit code: 0` |
| 142 | `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s` |
| 147 | `  run 1: exit code 0; output_bytes=3010` |
| 148 | `  C2-VERDICT=PASS` |

Full verbatim reproduction (from `nl -ba`, exact lines):

```
14:#   snapshot self-verification: RESULT: PASS
60:exit code: 0
142:test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s
147:  run 1: exit code 0; output_bytes=3010
148:  C2-VERDICT=PASS
```

## Interpretation

- **Line 14** — the snapshot self-verification verdict, recorded as a comment: `RESULT: PASS`.
- **Line 60** — exit code of the run: `0` (success).
- **Line 142** — the pytest-style test result summary: `72 passed; 0 failed` (0 ignored / measured /
  filtered out), finished in 0.04 s.
- **Line 147** — verification summary for run 1: exit code `0`, `output_bytes=3010`.
- **Line 148** — the final verdict: `C2-VERDICT=PASS`.

All tokens are internally consistent: exit code `0` (line 60 and line 147) and a clean test result
(line 142) yield the overall `PASS` on line 148, matching the self-verification verdict on line 14.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

`c2-byte-parity-final-s24.txt` is **148 lines / 7,551 bytes**, SHA-256 `b3edf050…d757`, tracked and clean
(blob `bf78e7d4…`). Its exit / verdict lines are verbatim: line 14 `#   snapshot self-verification:
RESULT: PASS`; line 60 `exit code: 0`; line 142 `test result: ok. 72 passed; 0 failed; 0 ignored; 0
measured; 0 filtered out; finished in 0.04s`; line 147 `  run 1: exit code 0; output_bytes=3010`; and line
148 `  C2-VERDICT=PASS`. The run exited 0 and the final verdict is `PASS`.
