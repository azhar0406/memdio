# REVIEW — work-p5-c13-ci-evidence-fix-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark. This is the fix for `plans/review-work-p5-c13-ci-evidence-s26.md` (CHANGES_REQUESTED, 4 required changes).

## The 4 required changes, each re-checked
1. **Authorization/closing conditions (fix §0, §5, §7):** `work-p5-c13-blockers-s26.md:42` records **A1 UNMET** (`e1b9066` is the pushed tip but no capture-scope approval exists) and `capture-recipe-s24.md:24` requires an approved 40-hex SHA from the evidence revision, not the worktree/short SHA - both quoted exactly. §5 item 5 now cross-references the full gate table at recipe `:107-124` (I read it: run selection, SHA/attempt binding, workflow-at-SHA, 16-job matrix, step conclusions, JUnit/log content, 16 raw logs, integrity, budget/expiry, metadata, secret scan, reverification) and Stage B's credential at `:18`. The "green run necessary but not sufficient" statement is now correct. ADDRESSED.
2. **Artifact names (§1 `:213` row, §3 R4):** `parity.yml:35` = `os: [ubuntu-latest, macos-latest]` and `:213` = `junit-${{ matrix.os }}-...`; the fix now uses `ubuntu-latest`/`macos-latest`. ADDRESSED.
3. **Capture window (§header, §2, §7):** `all100.json` has mtime 13:43:09Z (454,799 B, sha16 `39b57fae5bda3081`) - all exact - and the branch-filtered `runs5.json` (13:41:17Z) has `total_count` 30 while `all100.json` lists 31 rows, all `phase5-parity`. The window is revised to 13:41:17-13:43:09Z, the 31-row read is separately attributed, and the 30-vs-31 discrepancy is called **unexplained** with no filter-artifact cause asserted. ADDRESSED.
4. **Bounded absence claims (§0, §3, §7):** the claims are now explicitly limited to the specified names/paths/patterns in searched scopes, and the mutable worktree check is distinguished from the immutable HEAD tree. Spot-checks: `phase5-results` has 45 entries with no `c13`/`ci`; the `find` and `git ls-tree` name filters return 0; `git status -- phase5-results` is empty. ADDRESSED.

## Underlying findings re-verified
- Saved API bodies: `succ.json` `total_count` 0; `run31.json` status `queued`, conclusion `null`, `head_sha e1b9066412d4`, attempt 1; `run31-jobs.json` 16 jobs = 8 completed/success + 8 queued. The recorded sizes and sha16 for workflows/all1/succ/completed-all/completed5/run31/run31-jobs all match.
- `phase5-exit-criteria.md:17` is criterion 13 as quoted; `parity.yml:13,35-37` give the 16-cell matrix.
- Scratch files live outside the repo under `/home/node/tmp/opencode/p5c13-ev/` and are correctly labelled not-evidence-of-record.

## Minor note (not a required change)
- The capture table (§6) lists eight GET rows, while the text says nine GETs; the ninth and eighth pages are two variants of the same runs endpoint (`completed-all.json`/`completed5.json` share a row). Count-wise this is a presentation detail; the file table is accurate.

## Required changes
None. All four review items are addressed, and the remaining findings (0 successful runs, 2 completed failures, queued tip run, bounded absence) reproduce against the saved responses and live files.
