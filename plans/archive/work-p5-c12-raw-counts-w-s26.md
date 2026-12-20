# WORK — C12 raw-run directory file counts with names, live (s26-W)

**Task:** count the files under `phase5-results/c12-raw-final-s24` and
`phase5-results/c12-raw-final-s24-fix2`, listing each file name.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `find`, `stat`,
`du`, Python `pathlib.rglob`, `git ls-files/status/check-ignore`, and in-memory Python. No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no test or
benchmark run.

**Capture:** 2026-12-17T16:02:55Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); at verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Counting convention

**File count** = regular files found recursively (`find <dir> -type f` = Python `rglob` filtered to
`is_file()`); both directories are flat (no subdirs) and contain no symlinks. Per-file sizes come
from `stat`, and total bytes = the sum of those sizes. `du -sb` is larger because it includes
directory inode overhead. Note that the `.log` files are **git-ignored** (`.gitignore:66` rule
`*.log`) and therefore untracked; `git status` shows neither directory as having untracked files,
consistent with the ignore rule. All non-`.log` files are tracked.

## `phase5-results/c12-raw-final-s24` — 11 files

Total bytes (sum of file sizes) = **21,569 B**; `du -sb` = 25,665 B; `find -type f` = 11.

| # | File name | Bytes | Git | mtime (UTC) |
|---:|---|---:|---|---|
| 1 | `chain.log` | 10,217 | ignored (`*.log`), untracked | 2026-12-17T04:35:43Z |
| 2 | `chain_meta.txt` | 65 | tracked | 2026-12-17T04:35:43Z |
| 3 | `clippy.log` | 193 | ignored (`*.log`), untracked | 2026-12-17T04:35:21Z |
| 4 | `deny.log` | 3,200 | ignored (`*.log`), untracked | 2026-12-17T04:35:36Z |
| 5 | `end_utc.txt` | 21 | tracked | 2026-12-17T04:35:31Z |
| 6 | `fmt.log` | 0 | ignored (`*.log`), untracked | 2026-12-17T04:35:18Z |
| 7 | `machete.log` | 139 | ignored (`*.log`), untracked | 2026-12-17T04:35:31Z |
| 8 | `results.tsv` | 336 | tracked | 2026-12-17T04:36:05Z |
| 9 | `start_utc.txt` | 21 | tracked | 2026-12-17T04:35:18Z |
| 10 | `test.log` | 6,925 | ignored (`*.log`), untracked | 2026-12-17T04:35:30Z |
| 11 | `versions.txt` | 452 | tracked | 2026-12-17T04:35:18Z |

Tracked: 5 (rows 2, 5, 8, 9, 11); ignored/untracked `.log`: 6 (rows 1, 3, 4, 6, 7, 10).

## `phase5-results/c12-raw-final-s24-fix2` — 13 files

Total bytes (sum of file sizes) = **10,771 B**; `du -sb` = 14,867 B; `find -type f` = 13.

| # | File name | Bytes | Git | mtime (UTC) |
|---:|---|---:|---|---|
| 1 | `clippy.log` | 137 | ignored (`*.log`), untracked | 2026-12-17T07:46:07Z |
| 2 | `deny.log` | 638 | ignored (`*.log`), untracked | 2026-12-17T07:46:09Z |
| 3 | `end_utc.txt` | 21 | tracked | 2026-12-17T07:46:11Z |
| 4 | `fmt.log` | 0 | ignored (`*.log`), untracked | 2026-12-17T07:46:04Z |
| 5 | `input-hashes.txt` | 1,090 | tracked | 2026-12-17T07:45:59Z |
| 6 | `machete.log` | 139 | ignored (`*.log`), untracked | 2026-12-17T07:46:08Z |
| 7 | `maturin-develop.log` | 459 | ignored (`*.log`), untracked | 2026-12-17T07:46:10Z |
| 8 | `native-provenance.txt` | 377 | tracked | 2026-12-17T07:46:10Z |
| 9 | `pytest-native-parity.log` | 793 | ignored (`*.log`), untracked | 2026-12-17T07:46:11Z |
| 10 | `results.tsv` | 352 | tracked | 2026-12-17T07:46:11Z |
| 11 | `start_utc.txt` | 21 | tracked | 2026-12-17T07:45:57Z |
| 12 | `test.log` | 6,549 | ignored (`*.log`), untracked | 2026-12-17T07:46:08Z |
| 13 | `versions.txt` | 195 | tracked | 2026-12-17T07:45:59Z |

Tracked: 6 (rows 3, 5, 8, 10, 11, 13); ignored/untracked `.log`: 7 (rows 1, 2, 4, 6, 7, 9, 12).

## Consistency with existing reports

- Counts and byte totals match `work-p5-c12-evidence-paths-s26.md:95,97`: **11 / 21,569** and
  **13 / 10,771**, including its "5" tracked files for the first dir and "6" for the second, and
  its note that "`chain.log` etc. [are] ignored".
- The full 13-name set for fix2 matches `work-p5-c12-final-check-s24.md:35` (which lists all 13
  names exactly), and counts **13** are corroborated by `work-p5-c12-loop-check-s26.md:80`,
  `work-p5-c12-final-check-verify-s24.md:15`, `work-p5-c12-final-prep-claim-check-s24.md:26`, and
  `work-p5-c12-evidence-header-check-fix2-s24.md:44` (which also notes the fix2 dir has **no
  `chain.log`** — consistent with the 13-name list above).
- The 04:35 dir (11 files) is the excluded predator and the 07:46 dir (13 files) the canonical run,
  per `work-p5-c12-final-review-prep-s24.md:66–68`; `results.tsv` of fix2 has 7 rows at 07:46:04–11Z
  (`work-p5-c12-closure-s26.md:21`).

No discrepancy found.

**Memory-tool note:** `memdio decode 46fb83e2-…` (the s26-U note for these directories) failed with
a `CRC mismatch` error this run; that note was not used as evidence. All facts above come from live
on-disk measurement.

## Verdict

Live: `phase5-results/c12-raw-final-s24/` = **11 files** (21,569 B; 5 tracked + 6 ignored `.log`),
`phase5-results/c12-raw-final-s24-fix2/` = **13 files** (10,771 B; 6 tracked + 7 ignored `.log`).
All file names, sizes and mtimes are listed above; counts match all cited reports. This was a
read-only count — no test, build, benchmark, or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-raw-counts-w-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing); neither was made here.
