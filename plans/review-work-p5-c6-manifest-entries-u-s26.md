# REVIEW — work-p5-c6-manifest-entries-u-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Manifest entry:** `source-snapshot-final-s24/manifest.json` records path `phase5-results/c6-loader-pipeline-parity-s24.txt`, snapshot_path `tree/...`, origin `untracked`, size 1895, sha256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`, mode `0o644` - the quoted JSON block is exact.
- **Live match:** the live file is 1,895 B with the same SHA-256, so the size/sha table is exact.
- **Tracked / clean / blob:** `git status --porcelain` is empty and `git rev-parse HEAD:...` = `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, as claimed.
- **Snapshot-tree copy:** identical (1,895 B / `f157e654...`).

## Required change
1. **Wrong line count.** The report says the live file is "1,895 B / 92 lines". Live, the file is **1,895 B / 24 lines** (`splitlines()` = 24, `wc -l` = 24, newline-terminated). Correct it to 24.

## Why changes
The manifest entry and every identity value reproduce, but one recorded figure (line count) is wrong by a wide margin.
