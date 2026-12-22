# P5-C5-L1-19-TA-S26 - all 19 lines of `c5-codec-determinism-s24.txt`

**Task:** quote lines 1-19 verbatim of `phase5-results/c5-codec-determinism-s24.txt`.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-18, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Size / lines | 858 B / 19 lines |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |

## L1-19 (verbatim)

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

Empty lines: L13. All lines end with a single LF.

## Result

L1-19 quoted above (the whole file): the determinism command, cwd, UTC window, HEAD, snapshot manifest path and sha256, host/uname, Python/pytest versions, platform, the pytest output (4 dots, `4 passed in 2.42s`), `exit_code=0`, and `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`. Whole file: 858 B, 19 lines, SHA-256 `9e2b1353...7a41`.
