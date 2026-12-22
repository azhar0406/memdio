# P5-C5-L1-19-SW-S26 — Lines 1–19 (verbatim) of `c5-codec-determinism-s24.txt`

**Task:** Quote lines 1–19 of `phase5-results/c5-codec-determinism-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-18 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **19 lines / 858 bytes**, SHA-256 `9e2b1353…17a41`, tracked and clean (HEAD blob
`45398588…`). Lines 1–19 (all of the non-empty body) are the **header-and-output block** of the
criterion-5 "codec determinism" record (session `s24`). It is a single-line-per-key run manifest proving
that a pytest invocation of `tests/test_codec_determinism.py` under `MEMDIO_PARITY_REQUIRE=1` passes
deterministically. Line 1 gives the `command=` string
(`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`); lines 2–12 give
the metadata keys: `cwd` (line 2, `/home/node/work/memdio`), `utc_start` (3, `2026-12-17T06:50:49Z`),
`utc_end` (4, `2026-12-17T06:50:52Z`), `HEAD` (5, `64fae9be…`), `snapshot_manifest` (6, the `s24`
manifest path), `snapshot_manifest_sha256` (7, `dbaf5a1d…`), `host` (8, `a7yr9xquq7` — this is the CI
host, *not* the protected instance), `uname` (9), `python_version` (10, 3.11.2), `pytest_version` (11,
9.2.0), and `python_platform` (12). Line 13 is blank, line 14 the
`--- full pytest output ---` divider, line 15 the progress line
(`....` followed by `[100%]`), line 16 the `4 passed in 2.42s` result, line 17 the
`--- end pytest output ---` divider, line 18 `exit_code=0`, and line 19 the
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` verdict. The window is **pure ASCII**
(verified with `grep -P '[^\x00-\x7F]'` and `cat -A`) and carries **no trailing whitespace**. Every line
uses `key=value` syntax; the only line with leading whitespace is line 15 (the pytest progress line, whose
body is padded right to `[100%]` with spaces).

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
| SHA-256 | `sha256sum c5-codec-determinism-s24.txt` | `9e2b1353…17a41` |

## Lines 1–19 (verbatim, with line numbers)

| Line | Content |
|---|---|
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
| 13 | `` |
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
