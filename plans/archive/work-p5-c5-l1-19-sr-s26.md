# P5-C5-L1-19-SR-S26 — c5-codec-determinism-s24.txt, All 19 Lines Verbatim

**Task:** Quote all 19 lines verbatim of `c5-codec-determinism-s24.txt`; write `plans/work-p5-c5-l1-19-sr-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- Source: `phase5-results/c5-codec-determinism-s24.txt` (tracked; `git ls-files --error-unmatch` succeeded)
- Report path: `plans/work-p5-c5-l1-19-sr-s26.md`
- File sha256: `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`
- 19 lines, 858 bytes total, plain LF (0 CR)
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git log -1 --format='%H %s'` on the file: `dfdef82edec067880cca8b6592adbfaa01eddc3f wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`
- `git status --porcelain --untracked-files=no -- phase5-results/c5-codec-determinism-s24.txt`: empty (clean)

## Per-line breakdown

| Line | Bytes (content) | Abs start | LF at | Notes |
|---|---|---|---|---|
| 1 | 93 | 0 | 93 | ASCII |
| 2 | 26 | 94 | 120 | ASCII |
| 3 | 30 | 121 | 151 | ASCII |
| 4 | 28 | 152 | 180 | ASCII |
| 5 | 45 | 181 | 226 | ASCII |
| 6 | 66 | 227 | 293 | ASCII |
| 7 | 89 | 294 | 383 | ASCII |
| 8 | 15 | 384 | 399 | ASCII |
| 9 | 116 | 400 | 516 | ASCII |
| 10 | 28 | 517 | 545 | ASCII |
| 11 | 27 | 546 | 573 | ASCII |
| 12 | 60 | 574 | 634 | ASCII |
| 13 | 0 | 635 | 635 | empty line |
| 14 | 26 | 636 | 662 | ASCII |
| 15 | 79 | 663 | 742 | ASCII |
| 16 | 17 | 743 | 760 | ASCII |
| 17 | 25 | 761 | 786 | ASCII |
| 18 | 11 | 787 | 798 | ASCII |
| 19 | 58 | 799 | 857 | ASCII |

## Exact Text — all 19 lines, verbatim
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

## Exact Match Check

- The fenced block above is byte-identical to `phase5-results/c5-codec-determinism-s24.txt` (verified by extracting the fenced region and comparing 858 bytes).
- No non-ASCII bytes exist in the file (pure ASCII).
- No CR; plain LF endings throughout. Line 13 is empty (0 content bytes, 1 LF byte).
- `wc -l -c` reports 19 lines / 858 bytes; `sha256sum` reports `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`.

## Status

- All 19 lines quoted verbatim; byte-exact against the live source.
- No source files were modified.
