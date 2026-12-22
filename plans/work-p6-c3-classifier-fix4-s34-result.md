# Fix4 result (s34) — de-circularized manifest/report identity

## Hashes
- scripts/c3_classify_plans.py: 8c2c1cb26519318806e74669bd8a2ba6ae4324275da0be4c824f0b470503b7dd
- Manifest detached SHA-256 is NOT stored here (that would recreate circularity). It lives outside the
  repo at /home/node/tmp/opencode/c3-final-manifest.sha256 (sha256sum -c verifies OK).
- capture_timestamp_utc: 2026-12-19T14:56:04Z (re-captured after this file's rewrite; see manifest census)

## Changes
- script: top-level revision 1->2 (matches signature.revision); binding_note/revision_note now state the
  detached manifest hash is recorded OUTSIDE the manifest and outside any plans/ file (stdout + sidecar +
  supervisor presentation), never in report content. No classification semantics changed.
- report plans/work-p6-c3-classifier-manifest-s34.md: removed literal manifest SHA; new script SHA; counts
  6031 rows; KEEP 2715 / ARCHIVE 3307 / DEFER 9; drift/scope hashes no longer quoted; presign3 backup.

## Counts (final manifest)
- rows 6031 == census 6031; tracked 5984 / untracked 47 (stdout untracked=48 includes excluded manifest)
- KEEP LIVE 2715, ARCHIVE CANDIDATE 3307, DEFER/USER-GATED 9, collisions 0, top-level keys 20
- outbound: 13 rows, 35 refs; phase6-docs-consolidation-plan -> plans/phase-plan-r4.md (link, line 300)
- verdict-tally: 302 paths -> 239 ARCHIVE + 63 KEEP (baseline 302 = 251 + 51; 12 protected promoted)
- 7-root corpus: corpus_file_count=7, live_docs = the 7 root docs
- link: exit 2 OK 594 WARN 0 FAIL 392, live_docs_fail 0

## Verification
- py_compile OK; JSON parses (20 keys)
- every row content_sha256 == on-disk SHA-256 (0 mismatches)
- embedded script SHA == on-disk script SHA
- 0 protected-pattern ARCHIVE rows; required examples all KEEP LIVE
- backup /home/node/tmp/opencode/plans-backup-c3-s34-presign3/: 0 mismatches, 0 missing, 0 extra,
  RESULT PASS; verifier /home/node/tmp/opencode/BACKUP-VERIFY-presign3.txt

## No moves
git status --porcelain -- plans: only ?? entries. plans/archive/ still only CONSOLIDATION-SUMMARY.md.
No moves/renames/deletes/stage/commit/push.
