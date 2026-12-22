# P5-C6-L20-24-SJ-S26 — lines 20–24 (verbatim) of `c6-loader-pipeline-parity-s24.txt`

**Task:** quote lines 20–24 of `phase5-results/c6-loader-pipeline-parity-s24.txt` verbatim. This is
the second assignment of this window (suffix `sj`); the same window was already reported as
`plans/work-p5-c6-l20-24-sf-s26.md`, and the bytes below are unchanged.
**Mode:** READ-ONLY. Only this report file was created. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. The recorded `pytest -q tests/test_loader_pipeline_parity.py` run was **not**
re-executed.
**Capture:** 2026-12-18T05:32Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `c6 :N` = `phase5-results/c6-loader-pipeline-parity-s24.txt`; `criteria :N` =
`plans/phase5-exit-criteria.md`; `INDEX :N` = `phase5-results/INDEX.md`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`.

## 1. Verdict

`phase5-results/c6-loader-pipeline-parity-s24.txt` is **24 lines / 1,895 bytes** (every line
newline-terminated), tracked and clean (blob `cbcc1814e809…`), SHA-256
`f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`. It is a short criterion-6 loader-parity record: a banner, a `key : value` header block
(command, cwd, UTC start/end, HEAD, snapshot-manifest digest, Python, pytest, host OS, uname), the full
pytest output between `FULL TEST OUTPUT` / `END FULL TEST OUTPUT` rules, and a three-line verdict tail.

Lines 20–24 are that **tail**: the pytest summary `12 passed in 11.59s`, the closing
`END FULL TEST OUTPUT` rule, one empty line, `Exit code: 0` and the skip/failure tally
`0 skipped, 0 failed`. The banner, header and captured output are above the window and are not quoted.

As a block the 5 lines are **157 bytes** at offsets **1,737–1,893**: **153 content bytes =
153 characters** (pure ASCII) plus **4** newlines. The file's 24th newline (offset 1,894) is outside the
block.

Traps preserved: **one empty line (L22)** whose end offset sits one below its start, **no indents, no
tabs, no CR, no trailing whitespace**, and **four differently shaped lines** — a summary sentence, a
rule, a blank and two `key`-with-alignment-space verdict lines.

## 2. File identity (live)

| Property | Value |
|---|---|
| Path | `phase5-results/c6-loader-pipeline-parity-s24.txt` |
| Size | 1,895 B |
| Lines | 24 (`wc -l` = 24; final newline present; no CR) |
| SHA-256 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` |
| Git blob at `HEAD` | `cbcc1814e809…` |
| Git state | tracked, clean (`git status --porcelain` empty for this path) |
| mtime | `2026-12-17 07:15:00.089089558Z` |
| Own header | `UTC start 2026-12-17T07:14:38Z`, `UTC end 2026-12-17T07:14:50Z` (L6–L7); the mtime is ~10 s after the recorded end, i.e. when the file was written |
| Snapshot | `manifest` entry: 1,895 B, same digest, origin `untracked` |
| Copies on disk | **two**, byte-identical (`f157e6541ede…`, 1,895 B): worktree and `source-snapshot-final-s24/tree/phase5-results/` |

## 3. Window arithmetic

| Measure | Value |
|---|---|
| Window | L20–L24 (verdict tail) |
| Byte offsets in file | 1,737–1,893 inclusive |
| Block bytes | **157** |
| Content bytes | 153 |
| Characters | 157 (153 content + 4 newlines) |
| Multi-byte excess | 0 (pure ASCII) |
| Newlines inside block | 4 |
| Check | 153 + 0 + 4 = 157 ✅ |
| File bytes | 1,895 = 1,737 (before window) + 157 (window) + 1 final newline |

## 4. Per-line account (5 rows)

| Line | Chars | Bytes | Byte offsets | Note |
|---:|---:|---:|---|---|
| L20 | 19 | 19 | 1,737–1,755 | pytest summary |
| L21 | 76 | 76 | 1,757–1,832 | rule line |
| L22 | 0 | 0 | 1,834–1,833 | empty |
| L23 | 12 | 12 | 1,835–1,846 | exit code |
| L24 | 46 | 46 | 1,848–1,893 | skip/failure tally |

Offsets tile the block exactly; L22 is empty, so its end offset (1,815) is one below its start (1,816).

## 5. Verbatim block (L20–L24, no prefixes)

```text
12 passed in 11.59s
=========================== END FULL TEST OUTPUT ===========================

Exit code: 0
Skip/failure check       : 0 skipped, 0 failed
```

## 6. Content walkthrough

- **L20** — `12 passed in 11.59s`, the pytest summary line for the loader-parity file.
- **L21** — the closing rule `=========================== END FULL TEST OUTPUT
  ===========================`.
- **L22** — empty separator.
- **L23** — `Exit code: 0`, the recorded exit status that criterion 6 requires to be zero.
- **L24** — `Skip/failure check       : 0 skipped, 0 failed`, the aligned tally that rules out a
  silent skip in place of a pass.

## 7. Cross-checks (read-only)

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :10` (criterion 6) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_loader_pipeline_parity.py` exits 0; local-only | ✅ inside the window the two decisive facts are present: 12 tests passed with 0 skipped and 0 failed (L20, L24) and `Exit code: 0` (L23). The command line and env var sit at L4, outside this window, and are not quoted here |
| `INDEX :16` (row 6) | loader contract artifacts `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16), **PENDING** | ⚠️ the row is still **PENDING** and names a different 16-file CI artifact family, **not** this short local record; the row was not re-scored here (read-only). Reported as a register/artifact-name mismatch |
| `manifest` | snapshot membership | ✅ entry present: 1,895 B, same digest, origin `untracked` (untracked at the 2026-12-17T07:51:12Z capture, tracked now at `HEAD`, commit `e1b9066`) |
| copies on disk | which trees hold the file | ✅ exactly two: the worktree and `source-snapshot-final-s24/tree/phase5-results/`; it is not in the earlier `source-snapshot-s24` tree |
| `decisions.md` | any C6 ruling | ✅ case-insensitive scans for `criterion 6` and for the word `c6` both return 0 hits; no C6 decision is recorded under those terms (bounded keyword claim) |

## 8. Earlier reproductions of this window

A scan of every fenced block in `plans/work-p5-c6-l20-24-*.md` (19 files, excluding this `sj` report and the earlier `sf` report for the same window, counted at
05:32Z) finds **19 exact byte-identical reproductions** of the 157-byte block, **0 display-prefixed**
reproductions and **0** files with no whole-window fenced block. There are no `N|`-prefixed copies and
no non-quote siblings in this window family, so no per-file table is needed; all 19 copies agree with
the live bytes.

## 9. Read-only statement

This report is `plans/work-p5-c6-l20-24-sj-s26.md`. No file other than this report was created, edited
or deleted. `git` was used only for read-only queries (`ls-files`, `rev-parse`, `status`). No pytest,
cargo, maturin or benchmark command was executed; the recorded run was quoted, not repeated. The only
side effect is a best-effort `memdio encode` attempt for session memory (reported in the task summary,
not treated as evidence).
