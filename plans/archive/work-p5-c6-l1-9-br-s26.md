# WORK — L1–9 verbatim of c6-loader-pipeline-parity-s24.txt (s26-BR)

**Task:** quote lines 1–9 verbatim of `phase5-results/c6-loader-pipeline-parity-s24.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:26:08Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **1,895 B** |
| Lines | **24 lines** (`wc -l` = 24 = `splitlines()`; newline-terminated) — L1–9 is the header block |
| SHA-256 | **`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`** |
| MD5 | `140b6bb03f8a8aab708af917bb0e6b9a` |
| Git blob / commit / mtime / mode | `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe` / `dfdef82` / 2026-12-17T07:15:00Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII (pure ASCII) |
| Copies | exactly 2 byte-identical copies: the live file and `source-snapshot-final-s24/tree/phase5-results/c6-loader-pipeline-parity-s24.txt` |

## L1–9 — verbatim (line number + `|` prefix added only for display)

```
1|================================================================================
2|Criterion 6 evidence: loader pipeline parity passes in required native parity mode
3|================================================================================
4|Command                  : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py
5|Working directory        : /home/node/work/memdio
6|UTC start                : 2026-12-17T07:14:38Z
7|UTC end                  : 2026-12-17T07:14:50Z
8|HEAD                     : 64fae9be3e4e729893fcbe87dc66d3e42e71062e
9|Snapshot manifest sha256 : dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
```

L1–9 content bytes (UTF-8, excluding LF) sum to **660 B**. All 9 lines are at column 0 (no leading
indent) and pure ASCII. L1 and L3 are full-width rules of 80 `=` characters; L2 is the centered
title. L4–L9 are fixed-column `label : value` lines with labels padded to a 25-character field
before the `:`. The only non-ASCII-free detail worth preserving is the exact spacing of that
padding (e.g. `Command` followed by 18 spaces then ` : `).

The slice is the header of the C6 loader-pipeline-parity evidence: L2 the criterion-6 title; L4 the
exact command `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`;
L5 the working directory `/home/node/work/memdio`; L6–L7 the UTC window `2026-12-17T07:14:38Z` →
`2026-12-17T07:14:50Z`; L8 the recorded HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`; L9 the
snapshot manifest SHA-256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`.
This is the **historical** s24 evidence (12 passed / exit 0 at the older `64fae9b`), distinct from
the later rerun noted in `review-work-p5-c6-approval-status-s26.md:12`.

## Byte-exact verification

A programmatic diff of the 9 quoted lines against the source `splitlines()` confirms **L1–L9 are
byte-exact**, including the 80-character `=` rules (L1/L3), the fixed-column label padding, the
full command line (L4), the UTC timestamps, the 40-hex HEAD (L8) and the 64-hex manifest digest
(L9). Line count confirmed two ways: `wc -l` = 24 and `splitlines()` = 24.

## Consistency with existing reports

- Identity (1,895 B / 24 lines / SHA `f157e654…c08c0` / MD5 `140b6bb0…6b9a` / blob `cbcc1814` /
  `dfdef82` / mtime 07:15:00Z) matches `review-work-p5-c6-approval-status-s26.md:12`,
  `review-work-p5-c6-evidence-exist-check-s26.md:7`, `review-work-p5-c6-exit-claims-check-s26.md:8`,
  `review-work-p5-c6-exit-claims-s26.md:12`, `review-work-p5-c6-loader-content-s26.md:9`,
  `review-work-p5-c6-loader-header-s26.md:9`, `work-p5-c6-evidence-exist-s26.md:10,75`,
  `work-p5-c6-evidence-command-lines-av-s26.md:76`, and the prior same-range L1–9 companions
  `work-p5-c6-l1-9-be-s26.md`, `-bn-s26.md`, `-bo-s26.md`, `-facts-az-s26.md`.
- Quoted content matches prior line-level quotes: the recorded HEAD `64fae9be…` (numerous Phase 6
  state reports), the snapshot manifest digest `dbaf5a1d…cd91` (`phase5-ci-capture-recipe-fix2-s24.md:168`,
  `review-p5-c5-evidence-s24.md:9`, `review-p5-evidence-file-audit-s24.md:8`), and the loader-parity
  command / UTC window. No conflicting quote found.
- Context note: this is the C6 loader-pipeline parity **historical** evidence at the older `64fae9b`;
  reviews distinguish it from the independent later rerun. This report merely quotes lines; it makes
  no criterion-status claim.

No discrepancy found.

## Verdict

L1–9 of `phase5-results/c6-loader-pipeline-parity-s24.txt` are quoted verbatim above and verified
byte-exact. Source file: 24 lines / 1,895 B / SHA-256 `f157e654…c08c0` (MD5 `140b6bb0…6b9a`) / blob
`cbcc1814…78ebe`, tracked-clean at `dfdef82`, mtime 2026-12-17T07:15:00Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c6-l1-9-br-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
