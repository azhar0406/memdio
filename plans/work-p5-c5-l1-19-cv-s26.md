# WORK — all 19 lines verbatim of c5-codec-determinism-s24.txt (s26-CV)

**Task:** quote all 19 lines (the whole file) of `phase5-results/c5-codec-determinism-s24.txt`
verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `find` and in-memory Python
(`splitlines`, UTF-8 byte counts, code-point inspection, byte comparison of copies). No source, test,
evidence, plan, decision or review file was edited; no Git-mutating command; no test or benchmark run
(the pytest command quoted below is evidence text, not a check executed here).

**Capture:** 2026-12-17T20:20:31Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). This whole file was quoted earlier as tasks
`-bj/-bq/-cp/-cs/-ct/-cu`; the live source file is unchanged (same SHA-256, size and mtime as at the
`-cu` capture).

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
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | 2 byte-identical copies: the live file and `source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` |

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

All 19 lines' content bytes (UTF-8, excluding LF) sum to **839 B**; with the 19 line-feed bytes the
file is 858 B. L13 is an empty line; every other line is at column 0 with a `key=value` structure
(L14/L17 are `--- ... ---` output banners, L15 is the pytest progress line). The `|` prefixes are
display-only additions. L9 contains the literal `Fri Sep  4` with **two spaces** between `Sep` and `4`
and a hostname string — quoted verbatim as evidence text only; no connection, command or operation was
performed against any host.

The file is the C5 codec-determinism evidence: L1 the exact command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`; L2 the
working directory; L3–L4 the run window `2026-12-17T06:50:49Z` → `2026-12-17T06:50:52Z`; L5 HEAD
`64fae9be…`; L6–L7 the snapshot manifest path `phase5-results/source-snapshot-s24/manifest.json` and
its sha256 `dbaf5a1d…cd91`; L8–L9 host and `uname`; L10–L12 Python 3.11.2, pytest 9.2.0 and platform;
L13 empty; L14 `--- full pytest output ---`; L15 the 4-dot progress line `[100%]`; L16
`4 passed in 2.42s`; L17 `--- end pytest output ---`; L18 `exit_code=0`; L19
`skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`.

## Byte-exact verification

A programmatic diff of all 19 quoted lines against the source `splitlines()` confirms **L1–L19 are
byte-exact**, including the exact command on L1, the 40-hex HEAD and manifest hashes (L5/L7), the
`Fri Sep  4` double space and hostname on L9, the empty line (L13), the output banners (L14/L17), the
4-dot progress line (L15), and the `4 passed in 2.42s` / `exit_code=0` / skip-failure result (L16/L18/
L19). Line count confirmed three ways: `wc -l` = 19, newline count = 19 and `splitlines()` = 19
(newline-terminated). Slice content = 839 B (whole file = 858 B).

## Consistency with existing reports

- Identity (858 B / 19 lines / SHA `9e2b1353…7a41` / MD5 `4b1b60b2…d6cd` / blob `45398588…0b8` /
  `dfdef82` / mtime 06:50:58Z) matches `review-work-p5-c5-approval-status-s26.md:14`,
  `review-work-p5-c5-determinism-facts-s26.md:7`,
  `review-work-p5-c5-evidence-facts-check-s26.md:8`, `review-work-p5-c5-evidence-facts-s26.md:9`,
  `review-work-p5-c5-latest-facts-s26.md:8`, `review-work-p5-ev-c5-identity-s26.md:11`,
  `review-work-p5-index-c5-row-s26.md:10`, and the earlier exact-range reports
  `work-p5-c5-l1-19-bj/bq/cp/cs/ct/cu-s26.md` and `work-p5-c5-l1-19-facts-ba-s26.md`. The final-s24
  copy is byte-identical.
- Quoted content matches prior line-level quotes: the exact command, HEAD `64fae9b`, manifest hash,
  `4 passed in 2.42s`, `exit_code=0` and `skip_or_failure_check=PASS (4 passed, 0 skipped, 0 failed)`
  appear in the cited review reports and sibling whole-file quotes. Note
  `review-work-p5-c5-review-status-check-s26.md:9` records that this s24 file has no warning line (only
  `4 passed in 2.42s`) — consistent with L15–L16 above; no warning is asserted here.
- Context note: C5 is the codec-determinism evidence (4 passed, exit 0 at HEAD `64fae9b`); this report
  quotes the whole file. It makes no criterion-status claim.

No discrepancy found.

## Verdict

All 19 lines of `phase5-results/c5-codec-determinism-s24.txt` are quoted verbatim above and verified
byte-exact (839 B content / 858 B file). Source file: 19 lines / 858 B / SHA-256 `9e2b1353…7a41` (MD5
`4b1b60b2…d6cd`) / blob `45398588…0b8`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:50:58Z. This
was a read-only quote and identity check — no test, build, benchmark, network call or host operation,
and no file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-l1-19-cv-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
