# WORK — L1–19 verbatim + sha/size/lines of c1-goldens-check.txt (s26-BF)

**Task:** quote lines 1–19 verbatim of `phase5-results/c1-goldens-check.txt`, with SHA-256, size and line count.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T17:41:00Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c1-goldens-check.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **3,003 B** |
| Lines | **51 lines** (`wc -l` = 51 = `splitlines()`; newline-terminated) — L1–19 is the header/dirty-state block |
| SHA-256 | **`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`** |
| MD5 | `2bedd3d2faa8044b05efbe4ddd64dc42` |
| Git blob / commit / mtime / mode | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` / `dfdef82` / 2026-12-17T03:27:59Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs; 17 non-ASCII bytes in the file (in L1–19: L2 em dash, L5 en dash, L6 middle dot, L8 em dash) |

## L1–19 — verbatim (line number + `|` prefix added only for display)

```
1|================================================================================
2|CRITERION 1 — GOLDEN VECTORS STABLE (no drift)
3|Evidence file : phase5-results/c1-goldens-check.txt
4|Host OS       : Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
5|UTC timestamp : 2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)
6|Repository    : /home/node/work/memdio · branch phase5-parity
7|                HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)
8|Dirty state   : WORKTREE DIRTY at run time — `git status --porcelain` showed
9|                63 entries just before the run and 72 while composing this file
10|                (the difference is evidence files created this session). Of
11|                those entries, 13 are modified tracked files:
12|                  .github/workflows/parity.yml
13|                  memdio-rs/src/dsp.rs
14|                  memdio-rs/src/lib.rs
15|                  memdio-rs/tests/byte_parity.rs
16|                  memdio-rs/tests/gen_parity_goldens.py
17|                  plans/phase5-test-mapping.md
18|                  scripts/phase5_verify.sh
19|                  status.md
```

Byte counts (UTF-8, excluding LF): L1 80, L2 48 (U+2014), L3 51, L4 77, L5 75 (U+2013), L6 62
(U+00B7 middle dot), L7 72 (16-space indent), L8 78 (U+2014), L9 79, L10 75, L11 61 (L9–L11
16-space indent), L12–L19 46/38/38/48/55/46/42/27 (18-space indent) — **sum 1,098 B** for L1–19.

The block is the evidence-file header plus dirty-state enumeration: L1 an 80-char `=` rule, L2 the
title `CRITERION 1 — GOLDEN VECTORS STABLE (no drift)`, L3–L6 the evidence-file path, host OS, timestamp and repository/branch, not interpreter or tool versions, L7 the full run-time HEAD `64fae9be…` with 16-space indent,
L8–L11 the `Dirty state: WORKTREE DIRTY at run time` note (63 entries before the run, 72 while
composing; 13 modified tracked files), and L12–L19 the first eight of those modified-file paths at
18-space indent (`parity.yml`, `dsp.rs`, `lib.rs`, `byte_parity.rs`, `gen_parity_goldens.py`,
`phase5-test-mapping.md`, `phase5_verify.sh`, `status.md`). The list continues past L19.

## Byte-exact verification

A programmatic diff of the 19 quoted lines against the source `splitlines()` confirms **L1–L19 are
byte-exact**, including the 80-char `=` rule (L1), the U+2014 em dash (L2, L8), U+2013 en dash (L5),
U+00B7 middle dot (L6), the 16-space indentation (L7, L9–L11), and the 18-space indentation
(L12–L19). Line count confirmed two ways: `wc -l` = 51 and `splitlines()` = 51.

## Consistency with existing reports

- Identity (3,003 B / 51 lines / SHA `68f5344e…b739` / blob `4dea9ae` / `dfdef82` / mtime 03:27:59Z)
  matches `work-p5-c1-approval-status-check-s26.md:11`,
  `work-p5-c1-approval-status-s26.md:62`, `work-p5-c1-latest-facts-s26.md:34,69`,
  `work-p5-c1-latest-facts-check-s26.md:13`, `work-p5-c1-manifest-diff-ab-s26.md:22,28,30`,
  `work-p5-c1-manifest-entries-u-s26.md:29,30,40,42`, the companion mid-lines/tail-lines reports
  `work-p5-c1-mid-lines-bb-s26.md` (L20–33) and `work-p5-c1-l34-51-bd-s26.md` (L34–51), and the
  s26 header memory note `8ecf18b2-…` (3,003 B).
- Quoted content matches prior line-level quotes: L1–L5 verbatim in
  `work-p5-c1-header-lines-ah-s26.md` (80 `=`, em dash, en dash, field-label spacing); L2 title and
  L7 full HEAD in `work-p5-c1-evidence-exit-lines-ao-s26.md:60` and
  `work-p5-c1-evidence-facts-ar-s26.md:52,76`; the dirty-state header at L8–L11 in
  `work-p5-c1-evidence-facts-ar-s26.md:52`. No conflicting quote found.
- Context note: this is the s24 evidence file, labeled **HISTORICAL** and superseded by a later
  current-HEAD rerun (`work-p5-c1-approval-status-s26.md:62`, citing
  `review-p5-c1-c2-rerun-fix2-s24.md:45`). This report is about its then-current frozen state, not the current HEAD at this report capture. Its evidence names HEAD 64fae9b whereas report capture names e1b9066. This report merely quotes lines; it makes no
  criterion-status claim.

No discrepancy found.

## Verdict

L1–19 of `phase5-results/c1-goldens-check.txt` are quoted verbatim above and verified byte-exact.
Source file: 51 lines / 3,003 B / SHA-256 `68f5344e…b739` (MD5 `2bedd3d2…dc42`) / blob
`4dea9ae1…3f2fb`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:27:59Z. L1–19 = 1,098 B.
This was a read-only quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c1-l1-19-bf-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
