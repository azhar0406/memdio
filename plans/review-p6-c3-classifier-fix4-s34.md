# Review of fix4 (developer 8ae9ac9b) — CHANGES

## Verdict: changes (substance correct, final chain inconsistent)

The core fix4 goal (break manifest/report hash circularity) is DONE correctly:
- plans/work-p6-c3-classifier-manifest-s34.md embeds only the script SHA
  (8c2c1cb2...03b7dd); it contains NO manifest hash.
- scripts/c3_classify_plans.py has top-level revision=2 AND signature.revision=2 (consistent).
- binding_note/revision_note state the detached hash is recorded OUTSIDE the manifest and outside
  any plans/ file (stdout + sidecar + supervisor presentation).

## Independently verified OK (current tree)
- Manifest rows 6033 == census 6033; every row content_sha256 == on-disk SHA-256 (0 mismatches).
- Report row disposition KEEP LIVE, hash 9d31bfc1... == on-disk.
- Counts: KEEP 2716, ARCHIVE 3308, DEFER 9.
- 0 protected-pattern ARCHIVE rows.
- Embedded script SHA == on-disk script SHA.
- JSON parses (20 keys); py_compile OK.
- git status --porcelain -- plans: only ?? entries (no moves). plans/archive/ unchanged.

## Problems (must fix before approval)
1. Detached binding is stale/invalid. /home/node/tmp/opencode/c3-final-manifest.sha256 holds
   fe8c41d9c90521b0405b924d2d6d5f6cf95a27f96dcddb277dca28d6bd568c41, but the current manifest is
   3a7a2d13353b625c448e9235814a8132c3661e01a97975aafff8bc96b9891148.
   `sha256sum -c /home/node/tmp/opencode/c3-final-manifest.sha256` -> FAILED (1 checksum did NOT match).
2. The reported manifest SHA 9afd09b8f6d4004ebfd8820151bbb8072131984248fae372a91da0bb7246feab is not on
   disk (neither the manifest nor the sidecar holds it).
3. presign3 backup is stale: 6033 files vs current 6034; mismatches=1 (c3-archive-manifest.json),
   missing_from_backup=1 (work-p6-c3-classifier-fix4-s34-wording-result.md).
4. Reported figures do not match the census: summary says rows 6032 / KEEP 2715 / ARCHIVE 3308 /
   capture 2026-12-19T14:57:47Z; census now says 6033 / KEEP 2716 / ARCHIVE 3308 / capture
   2026-12-19T15:05:20Z. The detail file plans/work-p6-c3-classifier-fix4-s34-result.md is also stale.

## Cause
The manifest/sidecar/backup were regenerated several times; later plans/ edits (the wording-result
file) and re-runs moved the manifest hash after the sidecar and backup were captured. The artifact
was not left in a self-consistent final state.

## Required redo
After ALL plans/ edits are final: run python3 scripts/c3_classify_plans.py --out
plans/c3-archive-manifest.json; write sha256sum to /home/node/tmp/opencode/c3-final-manifest.sha256;
refresh /home/node/tmp/opencode/plans-backup-c3-s34-presign3/ + BACKUP-VERIFY-presign3.txt (0
mismatches); confirm sidecar `sha256sum -c` OK, every row content hash == disk, and report figures
match the census. No moves or other edits.
