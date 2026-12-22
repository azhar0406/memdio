# Fix4 wording fix (s34) — report edited BEFORE final run

## Wording fix
Removed the stale claim that "this later report edit was not part of the captured report bytes."
The report is now updated BEFORE the final manifest run, so its row content hash in the manifest
matches its on-disk bytes. No other edits to the report.

## Counts
- rows 6032 == census 6032; tracked 5984 / untracked 48 (stdout untracked=49 includes excluded manifest)
- KEEP LIVE 2716, ARCHIVE CANDIDATE 3307, DEFER/USER-GATED 9, collisions 0, top-level keys 20

The detached manifest SHA-256 and script SHA are NOT stored in this file (that would recreate the
manifest/report hash circularity). They are printed by the script to stdout and recorded outside the
repo in /home/node/tmp/opencode/c3-final-manifest.sha256 and in the cao-ctl report summary.

## Verification
- report row content_sha256 == on-disk SHA-256 (the report is updated before the final run)
- every row content_sha256 == on-disk SHA-256 (0 mismatches)
- embedded script SHA == on-disk script SHA
- py_compile OK; JSON parses (20 keys)

## Backup
- /home/node/tmp/opencode/plans-backup-c3-s34-presign3/: 0 mismatches, 0 missing, 0 extra, RESULT PASS
- verifier: /home/node/tmp/opencode/BACKUP-VERIFY-presign3.txt

## No moves
git status --porcelain -- plans: only ?? entries (non_question_entries=0).
plans/archive/ still only CONSOLIDATION-SUMMARY.md. No moves/renames/deletes/stage/commit/push.
