# P5-C5-L1-19-FACTS-BA-S26 — All 19 lines (verbatim) of `c5-codec-determinism-s24.txt`

**Task:** Quote all 19 lines of `phase5-results/c5-codec-determinism-s24.txt` verbatim, with SHA-256.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`, `cat -A`, and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

`c5-codec-determinism-s24.txt` is **19 lines / 858 bytes**, SHA-256 `9e2b1353…7a41`, tracked and clean
(HEAD blob `45398588…`). It is a compact, key=value-style evidence record: run metadata (lines 1–12), a
blank line (13), the pytest output block (14–17), and the exit/skip verdict (18–19). The file is pure ASCII
(no em dashes or other non-ASCII). All 19 lines are quoted verbatim below.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Size (bytes) | 858 |
| Lines (`wc -l`) | 19 |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |
| Git blob | `45398588c2b640dcca17b6580545776a5cc0b0b8` |
| Tracked / clean | yes / 0 changes |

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
| 9 | `uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 10 | `python_version=Python 3.11.2` |
| 11 | `pytest_version=pytest 9.2.0` |
| 12 | `python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36` |
| 13 | ``(blank) |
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
uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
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

- **Lines 1–12** — run metadata: command (`MEMDIO_PARITY_REQUIRE=1 … test_codec_determinism.py`), working
  directory, timestamps, HEAD, snapshot manifest path + its sha256, host (`a7yr9xquq7`), uname, Python
  3.11.2, pytest 9.2.0, and platform string.
- **Line 13** — blank line.
- **Line 14** — `--- full pytest output ---`.
- **Line 15** — the pytest progress line `....` padded with spaces to the `[100%]` marker.
- **Line 16** — `4 passed in 2.42s`.
- **Line 17** — `--- end pytest output ---`.
- **Line 18** — `exit_code=0`.
- **Line 19** — `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

All 19 lines of `c5-codec-determinism-s24.txt` (858 B / 19 L, tracked and clean, blob `45398588…`) are
quoted verbatim above. The evidence is a key=value record with run metadata, the pytest output block
(`4 passed in 2.42s`), and the verdict `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` with
`exit_code=0` — internally consistent for the codec-determinism criterion.
