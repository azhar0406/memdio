# Review task — Phase 6 C3 draft `plans/README.md` (s34, reviewer)

**Mode:** read-only independent review. Do NOT edit `plans/README.md`, source, manifest, or other plans. Write ONLY
`plans/review-p6-c3-readme-draft-s34.md`. No moves/renames/deletes/stage/commit/push.

**Context:** user C3 ruling says C3 creates `plans/README.md` (lean index README, Q6=A); developer C drafted it under
the user's parallel instruction ("draft plans/README.md without moving anything"). The manifest is still pending user
signature and no files have been moved.

**Check:**
1. Read `plans/README.md` and verify: lean index scope (not a full ~6,000-file listing); status states manifest
   `plans/c3-archive-manifest.json` is a draft pending user signature and no files moved yet; classification legend
   (`KEEP LIVE`, `ARCHIVE CANDIDATE`, `DEFER/USER-GATED`, cited evidence stays live); how to find things (root docs,
   approved Phase 6 control entry points, archive destination `archive/`); link gate acceptance `FAIL=0` on live docs,
   `WARN` allowed into archive and commands; ownership/next steps and signature gate. English only.
2. Validate every relative link in `plans/README.md` resolves to an existing file/directory from repo root (use
   `python3 scripts/check_relative_links.py --root .` filtered to source `plans/README.md` if available, else a small
   read-only resolution check; record exact command/output and counts). Flag any broken link, missing target, or
   file:line inaccuracy.
3. Confirm only permitted changes exist: `plans/archive/` unchanged (only `CONSOLIDATION-SUMMARY.md`), no renames/
   deletions/modifications of tracked plan files (`git status --porcelain -- plans` excluding `??`), and
   `plans/README.md` is an untracked new file.
4. Give verdict **APPROVED** or **CHANGES_REQUESTED** with exact findings (line refs/commands/results) in
   `plans/review-p6-c3-readme-draft-s34.md` (<=50 lines). Reply done with verdict + path, or blocked with predicate.
No secrets.
