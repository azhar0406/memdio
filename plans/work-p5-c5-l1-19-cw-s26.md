# P5-C5-L1-19-CW-S26 — all 19 lines of `c5-codec-determinism-s24.txt`

**Task:** quote all 19 lines of `phase5-results/c5-codec-determinism-s24.txt` verbatim.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## File identity

| Item | Live value |
|---|---|
| Path | `phase5-results/c5-codec-determinism-s24.txt` |
| Size / lines | 858 B / 19 lines |
| SHA-256 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` |

## All 19 lines (verbatim)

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

L13 is empty. `key=value` lines, no indentation. All lines end with a single LF.

## Result

All 19 lines quoted above: the run header (command, cwd, UTC start/end, HEAD `64fae9b`, snapshot manifest path and sha256, host, uname), pytest version and platform, the full pytest output (`4 passed in 2.42s`), `exit_code=0`, and `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`. Whole file: 858 B, 19 lines, SHA-256 `9e2b1353…17a41`.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-l1-19-cw-s26.md` | created (this report) |
