# WORK — L1–10 verbatim of both C4 codec-matrix evidence files (s26-BR)

**Task:** quote lines 1–10 verbatim of both C4 evidence files.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:23:52Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Full path | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` |
| Exists / tracked / clean | yes / yes / yes | yes / yes / yes |
| Size / lines | **2,818 B** / **34 lines** | **2,817 B** / **34 lines** |
| SHA-256 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** |
| MD5 | `295ff40d0709928952272f3dbfa0b1e1` | `1384ea28bd24bb7308cd2c7552d245bc` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Commit / mtime / mode | `dfdef82` / 2026-12-17T04:35:42Z / `0644` | `dfdef82` / 2026-12-17T04:35:51Z / `0644` |
| Byte format | LF-only, 0 tabs, 18 non-ASCII bytes (U+2014 em dashes in L1/L4) | LF-only, 0 tabs, 18 non-ASCII bytes (U+2014 em dashes in L1/L4) |

`wc -l` = 34 = `splitlines()` for both (newline-terminated). The 1 B file-size difference
(2,818 vs 2,817) comes from an earlier timing line, not from L1–10.

## File 1 — `…USE_RUST0.txt` L1–10 verbatim (line number + `|` prefix for display)

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=0)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
6|# Working directory: /home/node/work/memdio
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
9|# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
10|# pytest: pytest 9.2.0
```

## File 2 — `…USE_RUST1.txt` L1–10 verbatim (line number + `|` prefix for display)

```
1|# Phase 5 criterion 4 — codec matrix (norm pin + MC3M) — LOCAL evidence (USE_RUST=1)
2|# Evidence file: phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt
3|# Criterion: plans/phase5-exit-criteria.md criterion 4 ("Codec matrix, including exact
4|#   signal normalization and MC3M framing, passes." — Local-only). Session s24.
5|# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)
6|# Working directory: /home/node/work/memdio
7|# Exact command (env-assignment prefix included, verbatim as run):
8|#   MEMDIO_USE_RUST=1 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py
9|# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)
10|# pytest: pytest 9.2.0
```

L1–10 content bytes (UTF-8, excluding LF): L1 88 (two U+2014 em dashes), L2 81, L3 86, L4 81
(one U+2014 em dash), L5 87, L6 43, L7 66, L8 109, L9 70, L10 22 — **sum 733 B** for each file.

The two files' L1–10 differ in exactly three places: **L1** ends `(USE_RUST=0)` vs `(USE_RUST=1)`,
**L2** names `…USE_RUST0.txt` vs `…USE_RUST1.txt`, and **L8** sets `MEMDIO_USE_RUST=0` vs
`MEMDIO_USE_RUST=1` in the command. Every other line (L3–L7, L9–L10) is byte-identical: the
criterion-4 citation, recorded UTC `2026-12-17T04:35:06Z`, working dir, the remaining command text
`MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py`,
Python 3.11.2 and pytest 9.2.0. This is the evidence header block; L11+ continue with
host/versions and the run results.

## Byte-exact verification

A programmatic diff of the 10 quoted lines per file against each source `splitlines()` confirms
**L1–L10 are byte-exact for both files**, including the U+2014 em dashes in L1 and L4, the
space-padded field labels, and the L8 command line. Line count confirmed two ways per file:
`wc -l` = 34 and `splitlines()` = 34. L1–10 content = 733 B for each.

## Consistency with existing reports

- Identity (USE_RUST0 2,818 B / `8787971e…` / 04:35:42Z / blob `46270b04`; USE_RUST1 2,817 B /
  `8d94c63b…` / 04:35:51Z / blob `0b56d602`; both 34 lines, `dfdef82`, tracked-clean) matches
  `review-work-p5-c4-approval-status-s26.md:7`, `review-work-p5-c4-files-s26.md:9`,
  `review-work-p5-c4-header-missing-s26.md:7`, `work-p5-c4-approval-status-check-s26.md:12-13`,
  `work-p5-c4-approval-status-s26.md:45`, `work-p5-c4-audit-check-s26.md:14-16`,
  `work-p5-c4-evidence-facts-ar-s26.md:22`, `work-p5-c4-evidence-facts-s26.md:16-17`, and the
  companion L25–34 report `work-p5-c4-l25-34-facts-az-s26.md`.
- Quoted content matches prior line-level quotes: the exact commands at L8
  (`work-p5-c4-header-lines-s26.md`, `work-p5-c4-header-lines-fix-s26.md`, and
  `work-p5-c4-approval-status-s26.md` cite the `MEMDIO_USE_RUST=0/1 MEMDIO_PARITY_REQUIRE=1 … pytest
  … tests/test_codec_parity_matrix.py` form) and criterion-4 header fields. Also quoted in the
  prior same-range reports `work-p5-c4-l1-10-bh-s26.md` and `work-p5-c4-l1-10-bl-s26.md`. No
  conflicting quote found.
- Context note: criterion 4 is local-only (`phase5-exit-criteria.md:8`); these are the two canonical
  C4 codec-matrix legs. This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L1–10 of both C4 codec-matrix evidence files are quoted verbatim above and verified byte-exact.
USE_RUST0: 2,818 B / 34 lines / SHA-256 `8787971e…d42b748b`; USE_RUST1: 2,817 B / 34 lines /
SHA-256 `8d94c63b…3485f246`; both tracked-clean at `dfdef82`. This was a read-only quote and
identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-l1-10-br-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
