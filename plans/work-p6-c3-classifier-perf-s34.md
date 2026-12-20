# Finish fix3 — regenerate manifest + optimize slow classifier run (s34, developer A)

Your fix3 code changes are in `scripts/c3_classify_plans.py` (34,602 bytes) but the manifest run
`timeout 300 python3 scripts/c3_classify_plans.py --out plans/c3-archive-manifest.json` timed out at 5 min
(previous full run ~10 min), so `plans/c3-archive-manifest.json` is still the old 13:25 artifact and report is stale.

**Do (no moves/renames/deletes/stage/commit/push; no edits to other files):**
1. Optimize `scripts/c3_classify_plans.py` performance WITHOUT changing semantics/classification rules: avoid
   per-row rescans of the root corpus lines (build/inverted-index tokens or cache `inbound_refs` results once per row,
   compute `in_detail` in one scan, precompile patterns, avoid repeated helper calls, parallel/streaming where safe).
   Aim for a full manifest run well under a couple of minutes.
2. Run the full classifier WITHOUT a short timeout:
   `python3 scripts/c3_classify_plans.py --out plans/c3-archive-manifest.json`
   Verify fix3 items: protected-pattern rows (e.g. phase6-c1-execution-plan-draft-fix2-s27.md,
   review-phase6-c3-prep-fix-s24.md, work-p6-c3-prep-final-recheck-s24.md, review-phase6-c5-prep-s23.md) KEEP LIVE/DEFER;
   outbound references >0 where links exist (e.g. phase6-docs-consolidation-plan md link phase-plan-r4.md) using
   sanctioned parser semantics including definitions; repo-wide verdict-tally evidence truthful (302 = 251 ARCHIVE + 51 KEEP);
   drift_sha256 includes corpus/rules/reference inputs; 7-root count text fixed; JSON parses; row count equals census.
3. Refresh immutable presign backup outside repo including all current untracked plans files and write verifier with
   0 mismatches (e.g. `/home/node/tmp/opencode/plans-backup-c3-s34-presign2/` + `BACKUP-VERIFY-presign2.txt`).
4. Update `plans/work-p6-c3-classifier-manifest-s34.md` with new script/manifest hashes, counts, examples, optimizations,
   drift/backup/provisional capture note, exact command. Confirm no moves.

Reply done with exact results/hashes or blocked with predicate. No secrets.
