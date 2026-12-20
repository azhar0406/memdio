# Review — C3 pre-move gate verification (s35, reviewer, READ-ONLY)

Signed manifest: `plans/c3-archive-manifest.json` SHA-256
`bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`
(6034 rows; KEEP LIVE 2717 / ARCHIVE CANDIDATE 3308 / DEFER/USER-GATED 9; capture 2026-12-19T15:13:34Z).
User signature recorded in decisions.md (s35). User order: pre-move search held rows NOT moved; then moves on LOCAL branch
`phase6-archive`; NO PUSH until user sees diff stat.

**Task: independent read-only pre-move gate verification. Do NOT move/rename/delete/stage/commit/push or edit any file except the review report below.**

Verify and record exact commands + outputs (trim to needed lines):
1. Manifest file SHA-256 equals the signed hash above; JSON parses; row counts match (6034 total; KEEP LIVE 2717 / ARCHIVE CANDIDATE 3308 / DEFER 9).
2. Every manifest row's `content_sha256` (if present) matches the file on disk for rows whose source still exists; report any mismatches. Note any plans/ files added AFTER capture (post-signature drift) and state whether they are in the manifest or not, and whether that affects the signed ARCHIVE set.
3. Branch state: current branch, HEAD commit, `phase6-archive` branch absent/present; `plans/archive/` contents (should be only CONSOLIDATION-SUMMARY.md); any staged changes; no moves yet.
4. Confirm signed manifest hasn't been modified since signature and that any new files added to plans/ after signature (e.g. task/report files) do not invalidate the ARCHIVE row set being moved.
5. Verdict: PASS or FAIL for proceeding to pilot-100 moves after hold-list review. List concrete blockers only if real.

Write `plans/review-p6-c3-premove-gate-s35-result.md` (<=60 lines) and report done with one-line verdict.
Rules: English only. Read-only except the result report. Never push.
