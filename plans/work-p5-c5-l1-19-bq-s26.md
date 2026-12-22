# P5-C5-L1-19-BQ-S26 — All 19 lines (verbatim) of `c5-codec-determinism-s24.txt`

**Task:** Quote all 19 lines of `phase5-results/c5-codec-determinism-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **19 lines / 858 bytes**, SHA-256 `9e2b1353…7a41`, tracked and clean (HEAD blob
`45398588…`). It is a compact codec-determinism evidence record. Lines 1–9 are the **header metadata**
(the `command`, `cwd`, UTC window, `HEAD`, snapshot manifest + SHA-256, `host`, `uname`); lines
10–12 are the **runtime metadata** (`python_version`, `pytest_version`, `python_platform`); line 13 is
blank; lines 14–17 are the `--- full pytest output ---` … `--- end pytest output ---` block (four dots
to `[100%]`, `4 passed in 2.42s`); line 18 is `exit_code=0`; and line 19 is the final
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` verdict. The whole file is **pure ASCII**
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

## All 19 lines (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 1 | `command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py` |
| 2 | `cwd=/home/node/work/memdio` |
| 3 | `utc_start=2026-12-17T06:50:49Z` |
| 4 | `utc_end=2026-12-17T06:50:52Z` |
| 5 | `HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| 6 | `snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json` |
| 7 | `snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| 8 | `host=a7yr9xquq7` |
| 9 | `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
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
command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
cwd=/home/node/work/memdio
utc_start=2026-12-17T06:50:49Z
utc_end=2026-12-17T06:50:52Z
HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e
snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json
snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
host=a7yr9xquq7
uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri  4 09:10:14 UTC 2026 x86_64 GNU/Linux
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

- **Lines 1–9** — header metadata: `command` (the `MEMDIO_PARITY_REQUIRE=1` pytest run over
  `tests/test_codec_determinism.py`), `cwd`, `utc_start` / `utc_end` (06:50:49Z→06:50:52Z), `HEAD`,
  `snapshot_manifest`, `snapshot_manifest_sha256`, `host`, `uname` (with the double space `Fri  4`
  preserved from the kernel string).
- **Lines 10–12** — runtime metadata: Python 3.11.2, pytest 9.2.0, and the Linux platform string.
- **Line 13** — blank line separating metadata from the pytest output section.
- **Lines 14–17** — the `--- full pytest output ---` … `--- end pytest output ---` block: four dots to
  `[100%]`, then `4 passed in 2.42s`.
- **Line 18** — `exit_code=0`.
- **Line 19** — the final verdict: `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.

## Non-ASCII check

`grep -P '[^\x00-\x7F]' c5-codec-determinism-s24.txt` matched nothing — the whole file is pure ASCII
(confirmed with `cat -A`, which shows a single `$` line-terminator per line and no `M-` escape
sequences).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved,
deleted, or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact
is this report.

## Conclusion

All 19 lines of `c5-codec-determinism-s24.txt` (858 B / 19 L, tracked and clean, blob `45398588…`)
are quoted verbatim above. The file is a compact codec-determinism evidence record: header metadata
(command, cwd, UTC window, HEAD, snapshot manifest + SHA-256, host, uname), runtime metadata (Python
3.11.2, pytest 9.2.0, platform), the `--- full pytest output ---` … `--- end pytest output ---` block
(four dots to `[100%]`, `4 passed in 2.42s`), `exit_code=0`, and the final
`skip_or_failure_check=PASS` verdict (4 passed, 0 skipped, 0 failed). The whole file is pure ASCII.
