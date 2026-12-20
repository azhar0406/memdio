# P5-C5-L1-19-SD-S26 — c5-codec-determinism-s24.txt 19-Line Verbatim Quote

**Task:** Quote all 19 lines verbatim of `phase5-results/c5-codec-determinism-s24.txt`; write `plans/work-p5-c5-l1-19-sd-s26.md`.

**Mode:** Read-only; only this report file was written.

## Source Facts

- `phase5-results/c5-codec-determinism-s24.txt` — tracked (`git ls-files --error-unmatch` succeeded)
- File sha256: `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`
- 19 lines, 858 bytes, plain LF, no CR, no trailing spaces (verified with `cat -A`: plain `$` endings)
- All bytes are pure ASCII (no non-ASCII bytes)
- Branch: `phase5-parity`; HEAD: `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
- `git log -1 --format='%H %s'` on the file: `dfdef82edec067880cca8b6592adbfaa01eddc3f wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans`
- `git status --porcelain --untracked-files=no -- phase5-results/c5-codec-determinism-s24.txt`: empty (clean)

## Line Identification

The source file contains exactly 19 LF-terminated lines (last LF at offset 857; total 858 bytes). Per-line byte counts:

| Line | Bytes | Offset start |
|------|--------|-------------|
| 1    | 93     | 0           |
| 2    | 26     | 94          |
| 3    | 30     | 121        |
| 4    | 28     | 152        |
| 5    | 45     | 181        |
| 6    | 66     | 227        |
| 7    | 89     | 294        |
| 8    | 15     | 384        |
| 9    | 116    | 400        |
| 10   | 28     | 517        |
| 11   | 27     | 546        |
| 12   | 60     | 574        |
| 13   | 0      | 635        |
| 14   | 26     | 636        |
| 15   | 79     | 663        |
| 16   | 17     | 743        |
| 17   | 25     | 761        |
| 18   | 11     | 787        |
| 19   | 58     | 799        |

(content bytes: 93+26+30+28+45+66+89+15+116+28+27+60+0+26+79+17+25+11+58 = 849, plus 19 LF bytes = 858 total bytes.)

## Exact Text — every line, verbatim

Line-numbered view:

```
1: command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
2: cwd=/home/node/work/memdio
3: utc_start=2026-12-17T06:50:49Z
4: utc_end=2026-12-17T06:50:52Z
5: HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e
6: snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json
7: snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
8: host=a7yr9xquq7
9: uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
10: python_version=Python 3.11.2
11: pytest_version=pytest 9.2.0
12: python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36
13: (empty line)
14: --- full pytest output ---
15: ....                                                                     [100%]
16: 4 passed in 2.42s
17: --- end pytest output ---
18: exit_code=0
19: skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

Byte-exact verbatim block (byte-identical to the source content — verified with `cmp` after extracting):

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

- `git ls-files --error-unmatch phase5-results/c5-codec-determinism-s24.txt` → `phase5-results/c5-codec-determinism-s24.txt` (tracked)
- `git status --porcelain --untracked-files=no -- phase5-results/c5-codec-determinism-s24.txt` → empty (clean)
- File sha256: `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` (matches `wc -l` = 19 and `wc -c` = 858)
- `cat -A` line-by-line: plain LF `$` endings, line 13 empty (`$`), no trailing spaces, no CR
- No non-ASCII bytes anywhere in the file (pure ASCII)
- Verbatim block extracted from the report and compared to the live file with `cmp` → byte-identical (0 differences)

## Status

- The 19 lines of `c5-codec-determinism-s24.txt` are quoted verbatim and verified byte-exact against the live source.
- No source files were modified.
