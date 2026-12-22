# WORK — L1–10 verbatim of c5-codec-determinism-s24.txt (s26-CO)

**Task:** quote lines 1–10 verbatim of `phase5-results/c5-codec-determinism-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, `ls` and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run (the pytest command quoted below
is evidence text, not a check executed here).

**Capture:** 2026-12-17T19:56:55Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). The same file's L1–9 was quoted earlier as task
`-cf`; the source file is unchanged.

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c5-codec-determinism-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **858 B** |
| Lines | **19 lines** (`wc -l` = 19 = `splitlines()`; newline-terminated) — L1–10 is the header/metadata slice |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** |
| MD5 | `4b1b60b2f0515390b8c22dfe2790d6cd` |
| Git blob / commit / mtime / mode | `45398588c2b640dcca17b6580545776a5cc0b0b8` / `dfdef82` / 2026-12-17T06:50:58Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | 2 byte-identical copies: the live file and `source-snapshot-final-s24/tree/phase5-results/c5-codec-determinism-s24.txt` |

## L1–10 — verbatim (line number + `|` prefix added only for display)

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
```

All 10 lines' content bytes (UTF-8, excluding LF) sum to **536 B**. Every line is at column 0 (no
leading whitespace); the format is `key=value` metadata. L9 contains the literal `Fri Sep  4` with
**two spaces** between `Sep` and `4` (as in the live `uname` output) — preserved byte-exact. L8/L9
contain a hostname string; it is quoted verbatim as evidence text only — no connection, command or
operation was performed against any host. The `|` prefixes are display-only additions.

The slice is the C5 codec-determinism evidence header: L1 the exact command
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py`; L2 the
working directory `/home/node/work/memdio`; L3–L4 the run window `2026-12-17T06:50:49Z` →
`2026-12-17T06:50:52Z`; L5 HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`; L6–L7 the snapshot
manifest path `phase5-results/source-snapshot-s24/manifest.json` and its sha256
`dbaf5a1d…cd91`; L8–L9 host and `uname`; L10 `python_version=Python 3.11.2`. L11–L19 (the remaining
metadata and the pytest progress/result/exit lines) are outside this slice and are not quoted here.

## Byte-exact verification

A programmatic diff of the 10 quoted lines against the source `splitlines()` confirms **L1–L10 are
byte-exact**, including the exact command on L1, the 40-hex HEAD and manifest hashes (L5/L7), the
`Fri Sep  4` double space on L9, the `python_version` line (L10) and the plain `key=value` structure.
Line count confirmed two ways: `wc -l` = 19 and `splitlines()` = 19 (newline-terminated). Slice
content = 536 B.

## Consistency with existing reports

- Identity (858 B / 19 lines / SHA `9e2b1353…7a41` / MD5 `4b1b60b2…d6cd` / blob `45398588…0b8` /
  `dfdef82` / mtime 06:50:58Z) matches `review-work-p5-c5-approval-status-s26.md:14`,
  `review-work-p5-c5-determinism-facts-s26.md:7`, `review-work-p5-c5-evidence-facts-check-s26.md:8`,
  `review-work-p5-c5-evidence-facts-s26.md:9`, `review-work-p5-c5-latest-facts-s26.md:8`,
  `review-work-p5-ev-c5-identity-s26.md:11`, and the prior exact-range reports `l1-9-bb/bh/bn/bo/br/bu/bx/bz/cf`
  and whole-file reports `l1-19-bj/bq`. The `-cf` report quoted L1–9 of this same unchanged file.
- Quoted content matches prior line-level quotes: the command at L1, the manifest hash at L6–L7 and
  the python_version at L10 appear in `work-p5-c5-evidence-command-lines-aw-s26.md`,
  `work-p5-c5-hash-s26.md`, `work-p5-c5-header-lines-q-s26.md`. No conflicting quote found.
- Context note: C5 is the codec-determinism evidence (4 passed, exit 0 at HEAD `64fae9b`), whose
  header is quoted here. This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–10 of `phase5-results/c5-codec-determinism-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 19 lines / 858 B / SHA-256 `9e2b1353…7a41` (MD5 `4b1b60b2…d6cd`) / blob
`45398588…0b8`, tracked-clean at `dfdef82`, mtime 2026-12-17T06:50:58Z. This was a read-only quote
and identity check — no test, build, benchmark, network call or host operation, and no file
modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-l1-10-co-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
