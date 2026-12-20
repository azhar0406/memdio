# P5-C5-L10-19-BV-S26 — Lines 10–19 (verbatim) of `c5-codec-determinism-s24.txt`

**Task:** Quote lines 10–19 of `phase5-results/c5-codec-determinism-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **19 lines / 858 bytes**, SHA-256 `9e2b1353…7a41`, tracked and clean (HEAD blob
`45398588…`). Lines 10–19 (10 lines) are the **runtime metadata block**, the **pytest output** block, and
the closing **verdict** of the codec-determinism evidence record. Lines 10–12 are the runtime metadata
(`python_version`, `pytest_version`, `python_platform`); line 13 is blank; lines 14–17 are the
`--- full pytest output ---` … `--- end pytest output ---` block (four dots to `[100%]`, then
`4 passed in 2.42s`); line 18 is `exit_code=0`; and line 19 is the final
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` verdict. The window is **pure ASCII**
(verified with `grep -P '[^\x00-\x7F]'` and `cat -A`).

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Size (bytes) | 858 |
| Lines (`wc -l`) | 19 |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c5-codec-determinism-s24.txt` | 19 |
| Bytes | `wc -c c5-codec-determinism-s24.txt` | 858 |
| SHA-256 | `sha256sum c5-codec-determinism-s24.txt` | `9e2b1353…7a41` |

## Lines 10–19 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 10 | `python_version=Python 3.11.2` |
| 11 | `pytest_version=pytest 9.2.0` |
| 12 | `python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| 13 | *(blank)* |
| 14 | `--- full pytest output ---` |
| 15 | `....                                                                     [100%]` |
| 16 | `4 passed in 2.42s` |
| 17 | `--- end pytest output ---` |
| 18 | `exit_code=0` |
| 19 | `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` |

Raw verbatim (no prefix):

```
python_version=Python 3.11.2
pytest_version=pytest 9.2.0
python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36

--- full pytest output ---
....                                                                     [100%]
4 passed in 2.42s
--- end pytest output ---
exit_code=0
skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

## Notes on the window

- **Lines 10–12** — runtime metadata: `python_version=Python 3.11.2`, `pytest_version=pytest 9.2.0`, and
  the `python_platform` string (`Linux-7.0.0-38-generic-x86_64-with-glibc2.36`).
- **Line 13** — blank line separating metadata from the pytest output section.
- **Lines 14–17** — the `--- full pytest output ---` … `--- end pytest output ---` block: four dots
  (`....`) padded to `[100%]`, then the summary `4 passed in 2.42s`.
- **Line 18** — `exit_code=0`.
- **Line 19** — the final verdict: `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.

## Non-ASCII check

`sed -n '10,19p' c5-codec-determinism-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the window is
pure ASCII (confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-`
escape sequences).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

Lines 10–19 of `c5-codec-determinism-s24.txt` (858 B / 19 L, tracked and clean, blob `45398588…`) are
quoted verbatim above. This 10-line window is the runtime metadata block (`python_version`,
`pytest_version`, `python_platform`), the blank separator line, the `--- full pytest output ---` …
`--- end pytest output ---` block (four dots to `[100%]`, `4 passed in 2.42s`), `exit_code=0`, and the
final `skip_or_failure_check=PASS` verdict (4 passed, 0 skipped, 0 failed). The window is pure ASCII.
