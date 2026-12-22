# WORK — all 19 lines verbatim of c5-codec-determinism-s24.txt (s26-DB)

**Task:** quote all 19 lines (the whole file) of `phase5-results/c5-codec-determinism-s24.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, byte comparison of copies). No source, test, evidence, plan, decision
or review file was edited; no Git-mutating command; no test, build, benchmark or network run (the
pytest command and result quoted below are evidence text, not a check executed here).

**Capture:** 2026-12-17T20:44:50Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). This whole file was quoted earlier as tasks
`-bj/-bq/-cp/-cs/-ct/-cu/-cv/-cw/-cz`; the live source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c5-codec-determinism-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **858 B** (= 839 B of line content + 19 LF) |
| Lines | **19 lines** (`wc -l` = 19 = `splitlines()` = newline count; newline-terminated) |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** |
| MD5 | `4b1b60b2f0515390b8c22dfe2790d6cd` |
| Git blob / commit / mtime / mode | `45398588c2b640dcca17b6580545776a5cc0b0b8` / `dfdef82` / 2026-12-17T06:50:58Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, **0 non-ASCII bytes** — the whole file is pure ASCII |
| Copies | 2 byte-identical copies: the live file plus one snapshot-tree copy (`source-snapshot-final-s24`) |

## L1–19 — verbatim, whole file (line number + `|` prefix added only for display)

```
1|command=MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
2|cwd=/home/node/work/memdio
3|utc_start=2026-12-17T06:50:49Z
4|utc_end=2026-12-17T06:50:52Z
5|HEAD=64fae9be3e4e729893fcbe87dc66d3e42e71062e
6|snapshot_manifest=phase5-results/source-snapshot-s24/manifest.json
7|snapshot_manifest_sha256=dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
8|host=a7yr9xquq7
9|uname=Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux
10|python_version=Python 3.11.2
11|pytest_version=pytest 9.2.0
12|python_platform=Linux-7.0.0-38-generic-x86_64-with-glibc2.36
13|
14|--- full pytest output ---
15|....                                                                     [100%]
16|4 passed in 2.42s
17|--- end pytest output ---
18|exit_code=0
19|skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)
```

All 19 lines' content bytes (UTF-8, excluding LF) sum to **839 B**; with the 19 line-feed
bytes the file is 858 B. L13 is an empty line; all other lines are at column 0. The `|` prefixes are
display-only additions.

The file is the C5 codec-determinism evidence record in `key=value` format: L1 the exact pytest
command (`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`);
L2–L4 cwd and UTC start/end window (06:50:49Z→06:50:52Z); L5 the run HEAD
`64fae9be3e4e729893fcbe87dc66d3e42e71062e`; L6–L7 the source-snapshot manifest path and its SHA-256;
L8–L9 the host `a7yr9xquq7` and full uname string (containing `Fri Sep  4` with a **double space**, and
`Ubuntu SMP` only in the kernel build string — quoted verbatim as evidence text only; no connection,
command or operation was performed against any host); L10–L12 Python 3.11.2 / pytest 9.2.0 versions
and platform; L13 empty; L14–L17 the `--- full pytest output ---` banner, the 4-dot `[100%]` progress
line, `4 passed in 2.42s` and the `--- end pytest output ---` banner; L18 `exit_code=0`; L19 the
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)` verdict. Note that this s24 evidence
contains no pytest-asyncio warning line (consistent with `review-work-p5-c5-review-status-check-s26.md:9`,
which contrasts it with the later s25 report).

## Byte-exact verification

A programmatic diff of all 19 quoted lines against the source `splitlines()` confirms **L1–L19 are
byte-exact**, including the exact pytest command (L1), the full 40-hex HEAD and manifest SHA-256
(L5/L7), the host/uname text with the `Fri Sep  4` double space (L8/L9), the empty line (L13), the
banner pair and 4-dot progress/result lines (L14–L17), and the verdict (L19). Line count confirmed three
ways: `wc -l` = 19, newline count = 19 and `splitlines()` = 19 (newline-terminated). Content = 839 B
(whole file 858 B). The file is pure ASCII (0 non-ASCII bytes). Both copies are byte-identical.

## Consistency with existing reports

- Identity (858 B / 19 lines / SHA `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` / MD5 `4b1b60b2f0515390b8c22dfe2790d6cd` / blob `45398588c2b640dcca17b6580545776a5cc0b0b8` / `dfdef82` / mtime
  06:50:58Z) matches `review-work-p5-c5-approval-status-s26.md:14`,
  `review-work-p5-c5-determinism-facts-s26.md:7`,
  `review-work-p5-c5-evidence-facts-check-s26.md:8`,
  `review-work-p5-c5-evidence-facts-s26.md:9`, `review-work-p5-c5-latest-facts-s26.md:8`,
  `review-work-p5-c5-review-status-check-s26.md:9`, `review-work-p5-ev-c5-identity-s26.md:11`,
  `review-work-p5-index-c5-row-s26.md:10`, `work-p5-c4567-recheck-fix-s26.md:23`,
  `work-p5-c4567-recheck-s26.md:28`, and the earlier whole-file quote reports
  `work-p5-c5-l1-19-bj/bq/cp/cs/ct/cu/cv/cw/cz-s26.md` plus the `l19` and `facts-ba` companions.
- Quoted content matches prior line-level quotes (the command, HEAD, manifest, host/uname, `4 passed
  in 2.42s`, `exit_code=0` and the PASS verdict appear in those companions and C5 reviews). No
  conflicting quote found.
- Context note: C5 is the codec-determinism evidence (4 passed, 0 skipped, exit 0); this report merely
  quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

All 19 lines of `phase5-results/c5-codec-determinism-s24.txt` are quoted verbatim above and verified
byte-exact (839 B content / 858 B file). Source file: 19 lines / 858 B / SHA-256 `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`
(MD5 `4b1b60b2f0515390b8c22dfe2790d6cd`) / blob `45398588c2b640dcca17b6580545776a5cc0b0b8`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:50:58Z. This was a
read-only quote and identity check — no pytest, build, benchmark, network call or host operation, and
no file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-l1-19-db-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
