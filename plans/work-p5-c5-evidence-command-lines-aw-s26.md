# WORK — All 19 lines verbatim of c5-codec-determinism-s24.txt (s26-AW)

**Task:** quote all 19 lines of `phase5-results/c5-codec-determinism-s24.txt` verbatim.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python (`splitlines`, UTF-8
byte counts). No source, test, evidence, plan, decision or review file was edited; no Git-mutating
command; no test or benchmark run.

**Capture:** 2026-12-17T17:14:59Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Live |
|---|---|
| File | `phase5-results/c5-codec-determinism-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size / lines | **858 B** / **19 lines** (`wc -l` = 19 = `splitlines()`; newline-terminated) |
| SHA-256 | **`9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41`** (`sha256sum` = `hashlib`, identical) |
| Commit / mtime / blob / mode | `dfdef82` / 2026-12-17T06:50:58Z / `45398588c2b640dcca17b6580545776a5cc0b0b8` / `0o644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |

## All 19 lines — verbatim (line number + `|` prefix added only for display)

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

Byte counts (content, excluding LF): L1 93, L2 26, L3 30, L4 28, L5 45, L6 66, L7 89, L8 15, L9 116,
L10 28, L11 27, L12 60, L13 0 (blank), L14 26, L15 79, L16 17, L17 25, L18 11, L19 58 — **sum
839 B** (content only). Pure ASCII, so byte counts equal character counts. The file is a `key=value`
command/provenance header (L1–L12), a blank separator (L13), the fenced full pytest output (L14–
L17), and the exit/skip markers (L18–L19).

## Byte-exact verification

A programmatic diff of the 19 quoted lines against the source `splitlines()` confirms **L1–L19 are
byte-exact**, including L13's blank line, the 69-dot progress line L15 with its exact spacing
(`....` + spaces + `[100%]`), and L19's full parenthetical. Line count confirmed two ways: `wc -l` =
19 and `splitlines()` = 19 (newline-terminated, so the conventions agree).

**Size reconciliation:** the 19 quoted lines' content bytes sum to 839 B; adding the 19 LF
terminators gives 858 B, exactly the live `stat` size. This confirms the quote accounts for every
byte of the file.

## Consistency with existing reports

- Identity (858 B / 19 lines / `9e2b1353…17a41` / blob `45398588` / `dfdef82` / mtime 06:50:58Z)
  matches `review-work-p5-c5-evidence-facts-s26.md:9`, `review-work-p5-c5-approval-status-s26.md:14`,
  `work-p5-c5-evidence-facts-s26.md:29`, `work-p5-c5-approval-status-check-s26.md:15,63`,
  `work-p5-c4567-recheck-fix-s26.md:23`, `work-p5-c4567-recheck-s26.md:28`, and
  `work-p5-c5-approval-status-s26.md:21`.
- **L1–L12 of the quote match `work-p5-c5-header-lines-q-s26.md:15` (its "Lines 1–12" block)
  verbatim** (that report stops at the L13 blank). L16/L18/L19 match the exit markers quoted in
  `review-work-p5-c5-evidence-facts-s26.md:10`, `work-p5-c5-evidence-facts-check-s26.md:21`,
  `work-p5-c5-footer-j-s26.md:18`, and many others. No conflicting quote found.

No discrepancy found.

## Verdict

All 19 lines of `phase5-results/c5-codec-determinism-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 19 lines / 858 B / SHA-256 `9e2b1353…17a41`, tracked-clean at `dfdef82`,
mtime 2026-12-17T06:50:58Z, pure ASCII. This was a read-only quote and identity check — no test,
build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c5-evidence-command-lines-aw-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
