# Review - P5 index-audit fix2 (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/work-p5-index-audit-fix2-s24.md` (408 lines) against the four required changes in `plans/review-p5-index-audit-fix-s24.md`. Read-only; INDEX.md untouched (sha `d4801f33...`, mtime 04:36:25Z).

## RC1 - reconcile script artifacts and bridge counts: MET

- Reproduced live: `audit_index.py` -> 28 listed / 45 on disk / 9 missing / 26 unlisted / 6 stale; top-level 45 = 37 files + 8 dirs.
- §2.2 classifies all 9 missing tokens: 8 extraction artifacts (the `c12-raw-*.txt` cleanup glob, the four brace patterns, three cross-references) + 1 genuine (`c13-parity-ci-run.json`).
- §2.3 enumerates all 26 unlisted; §2.4 bridges script vs fix1 (28 = 19 matched + 9 unmatched; 45 = 37 files + 8 dirs; 26 = 13 + 13). The sets match my independent reproduction exactly.
- §2.5 correctly re-derives `audit_index_fix.py`'s "24 new files" as 26 - 2.

## RC2 - missed entries and tree/ finding: MET

- The 13 missed rows (INDEX.md, audit_index*.py, the `.sha256`, `c2-byte_parity-ubuntu.txt`, 6 `c12-raw-final-*` dirs, 2 snapshot dirs) are all listed with an inclusion rule (§3.1). The "eight dirs" review figure is corrected to six `c12-raw` dirs (8 total dirs includes the 2 snapshots) - verified.
- §3.2 states the real finding: INDEX.md never mentions `tree/` (grep = 0); the two snapshot trees hold 22 and 38 entries (verified), invisible to the non-recursive script.

## RC3 - concrete stale-status bucket: MET

- c5/c6/c7 rows attributed and replaced by the verified canonical files (`c5-codec-determinism-s24.txt` 4 passed exit 0; `c6-loader-pipeline-parity-s24.txt` exit 0; `c7-optout-leg-s24.txt` exit 0).
- c12 row: `c12-rust-verification-loop.txt` contains `# C12-VERDICT=PASS` (verified).
- c9/c10/c11/c15 headers verified present (c9 line 2 has the inverted `!`, verified); c16 discussed as a 243-line review at the older HEAD `c1ec536` (verified), kept PENDING, not marked PASS.

## Defects 1-4: FIXED

- 13-vs-15: resolved as 15 rows - 2 listed = 13 (§5.1).
- Listed files moved out of the unlisted section into §4 (§5.2).
- §5 timestamps: all seven rows match `stat` exactly (c1/c2/c3 07:52:1x, c12-pre 07:44:35, amendment 07:51:48, verify-v2 07:51:02, c8 03:32/03:35 predating INDEX.md) (§5.3).
- §9 arithmetic: 37 files + 8 dirs = 45 with scenarios A/B/C (§5.4).

## Note (time-bound, not a defect)

§1 states INDEX.md is untracked and only `local-evidence.md` is tracked. That was true at the 08:15Z snapshot and when fix2 was written (08:16Z); a concurrent agent has since committed INDEX.md and the audit scripts (commit `dfdef82`, 08:28Z). Counts and tracking state in this shared worktree are point-in-time, as the document itself states.
