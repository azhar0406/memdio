# WORK — C12 raw-run directory file counts and total bytes, live (s26-U)

**Task:** count the files and total bytes under `phase5-results/c12-raw-final-s24` and
`phase5-results/c12-raw-final-s24-fix2` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `find`,
`du`, `awk`, Python `pathlib.rglob`, `git status`, and in-memory Python. No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T15:50:14Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## Counting convention

**File count** = regular files found recursively (`find <dir> -type f` = Python `rglob` filtered to
`is_file()`; no symlinks, no subdirectories in either dir — both are flat). **Total bytes** = the sum
of the individual regular-file sizes (`find -printf '%s\n' | awk` = Python `sum(stat().st_size)`);
this is the convention used by the C12 evidence-paths report. `du -sb` is also recorded for contrast —
it is larger because it includes directory inode overhead, not file content.

## Live results

| Directory | Files | Total bytes (sum of file sizes) | `du -sb` (incl. dir overhead) | Subdirs |
|---|---:|---:|---:|---:|
| `phase5-results/c12-raw-final-s24` | **11** | **21,569 B** | 25,665 B | 0 |
| `phase5-results/c12-raw-final-s24-fix2` | **13** | **10,771 B** | 14,867 B | 0 |

Both directories exist, are readable, contain no symlinks, and the three independent methods agree:
Python `rglob`/`stat`, `find -type f | wc -l` + `find -printf '%s' | awk`, and the cited report values.

### `phase5-results/c12-raw-final-s24` — 11 files / 21,569 B

| File | Bytes |
|---|---:|
| `chain.log` | 10,217 |
| `chain_meta.txt` | 65 |
| `clippy.log` | 193 |
| `deny.log` | 3,200 |
| `end_utc.txt` | 21 |
| `fmt.log` | 0 |
| `machete.log` | 139 |
| `results.tsv` | 336 |
| `start_utc.txt` | 21 |
| `test.log` | 6,925 |
| `versions.txt` | 452 |

### `phase5-results/c12-raw-final-s24-fix2` — 13 files / 10,771 B

| File | Bytes |
|---|---:|
| `clippy.log` | 137 |
| `deny.log` | 638 |
| `end_utc.txt` | 21 |
| `fmt.log` | 0 |
| `input-hashes.txt` | 1,090 |
| `machete.log` | 139 |
| `maturin-develop.log` | 459 |
| `native-provenance.txt` | 377 |
| `pytest-native-parity.log` | 793 |
| `results.tsv` | 352 |
| `start_utc.txt` | 21 |
| `test.log` | 6,549 |
| `versions.txt` | 195 |

## Consistency with existing reports

- `plans/work-p5-c12-evidence-paths-s26.md:95,97` records exactly **11 / 21,569** for
  `c12-raw-final-s24/` and **13 / 10,771** for `c12-raw-final-s24-fix2/` — exact match.
- `plans/work-p5-index-update-proposal-fix-s24.md:147` records the fix2 dir as **13 files / 10,771 B**
  with an aggregate SHA — exact match.
- File counts **11** and **13** corroborated by `work-p5-c12-rawlogs-s26.md:42,44`,
  `work-p5-c12-loop-check-s26.md:80` (which names all 13 fix2 files exactly as listed above),
  `work-p5-c12-final-check-verify-s24.md:15`, `work-p5-c12-final-review-prep-s24.md:66–68,221`,
  and `work-p5-c12-raw-dir-count-e-s26.md:72`.
- The `du -sb` figure 14,867 B for fix2 also appears in older audits
  (`evidence-directory-audit-s24.md:27,112`, `index-root-inventory-check-s24.md:121`) under a
  directory-size convention — consistent with the `du -sb` value measured here, not a conflict.

No discrepancy found.

## Verdict

Live: `phase5-results/c12-raw-final-s24/` = **11 files, 21,569 bytes**;
`phase5-results/c12-raw-final-s24-fix2/` = **13 files, 10,771 bytes** (sum of regular-file sizes;
`du -sb` = 25,665 / 14,867 B respectively). Both flat, no symlinks; counts and totals match all
cited reports. This was a read-only count — no test, build, benchmark, or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-raw-dir-u-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
