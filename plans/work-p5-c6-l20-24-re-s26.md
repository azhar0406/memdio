# P5-C6-L20-24-RE-S26 — Lines 20–24 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** Quote lines 20–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **24 lines / 1,895 bytes**, SHA-256 `f157e654…0c08c0`, tracked and clean (HEAD blob
`cbcc1814…`). Lines 20–24 (5 lines) are the **tail** of this criterion-6 loader-pipeline-parity evidence
record (session `s24`). The window covers: the pytest summary line `12 passed in 11.59s` (20, no `#`
prefix), the closing `=========================== END FULL TEST OUTPUT ===========================` rule
(21), a blank line (22), the `Exit code: 0` line (23), and the closing `Skip/failure check : 0 skipped, 0
failed` verdict line (24). The window is **pure ASCII** (verified with `grep -P '[^\x00-\x7F]'` and
`cat -A`) and carries no trailing whitespace.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size (bytes) | 1,895 |
| Lines (`wc -l`) | 24 |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c6-loader-pipeline-parity-s24.txt` | 24 |
| Bytes | `wc -c c6-loader-pipeline-parity-s24.txt` | 1,895 |
| SHA-256 | `sha256sum c6-loader-pipeline-parity-s24.txt` | `f157e654…0c08c0` |

## Lines 20–24 (verbatim, with line numbers)

| Line | Content |
|---|---|
| 20 | `12 passed in 11.59s` |
| 21 | `=========================== END FULL TEST OUTPUT ===========================` |
| 22 | `` |
| 23 | `Exit code: 0` |
| 24 | `Skip/failure check       : 0 skipped, 0 failed` |

Raw verbatim (no prefix):

```
12 passed in 11.59s
=========================== END FULL TEST OUTPUT ===========================

Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```
