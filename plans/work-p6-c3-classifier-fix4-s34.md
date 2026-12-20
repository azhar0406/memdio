# Fix 4 — break manifest/report hash circularity; final exact refresh + presign backup (s34, developer)

Reviewer APPROVED fix3 in `plans/review-p6-c3-classifier-fix3-s34.md` (minor note: revision 1 vs signature.revision 2).
One blocking self-reference issue remains before user signature:

- `plans/work-p6-c3-classifier-manifest-s34.md` embeds the literal manifest SHA-256 (`fa41c4ce...`), while the manifest
  census row for that same report stores its `content_sha256`. Updating the report after a manifest run leaves the report
  row hash stale (current manifest: report row DRIFT), and any refresh changes the manifest hash the report quotes ->
  circular. Also the latest refresh omitted plans/ files added after capture (`plans/work-p6-c3-classifier-fix3-review-s34.md`,
  `plans/review-p6-c3-classifier-fix3-s34.md`, and this task file).

**Mode:** only edit `scripts/c3_classify_plans.py`, `plans/c3-archive-manifest.json`,
`plans/work-p6-c3-classifier-manifest-s34.md`, and a fresh backup outside repo. NO moves/renames/deletes, no
stage/commit/push, no edits to other plans/source files. Do not write any file under `plans/` after the FINAL manifest run.

**Do, in this order:**
1. Edit `scripts/c3_classify_plans.py` `signature.binding_note` / report wording so the detached manifest SHA-256 is
   recorded OUTSIDE the manifest/report content (e.g. stdout + sidecar outside repo such as
   `/home/node/tmp/opencode/c3-final-manifest.sha256` + supervisor presentation to the user); stop claiming the report
   content captures the final manifest hash. No other classification semantics change. Fix the `revision` consistency
   (top-level vs signature revision; cosmetic reviewer note).
2. Run `python3 scripts/c3_classify_plans.py --out plans/c3-archive-manifest.json` once to learn final counts/script SHA.
3. Update `plans/work-p6-c3-classifier-manifest-s34.md`: REMOVE the literal manifest SHA-256 (say the detached hash is
   printed by the script and recorded outside repo via sidecar/signature); record current script SHA, row count,
   KEEP/ARCHIVE/DEFER counts, capture, drift fields, 7-root text, outbound/backup facts; state exact refresh command and
   that a refresh invalidates the prior detached hash.
4. Run the FINAL `python3 scripts/c3_classify_plans.py --out plans/c3-archive-manifest.json` AFTER all plans/ edits (the
   manifest excludes itself; every other plans/ file must be included). Compute `sha256sum plans/c3-archive-manifest.json`
   and write that value to `/home/node/tmp/opencode/c3-final-manifest.sha256` (detached binding outside repo).
5. Verify internal exactness: for every manifest row except none, recomputed on-disk SHA-256 == row `content_sha256`
   (including the report row), row count == file census excluding manifest, no protected-pattern ARCHIVE rows, JSON parses,
   `python3 -m py_compile scripts/c3_classify_plans.py`.
6. Refresh immutable presign backup AFTER the final manifest run: `/home/node/tmp/opencode/plans-backup-c3-s34-presign3/`
   (all plans/ files including manifest and untracked) + verifier `/home/node/tmp/opencode/BACKUP-VERIFY-presign3.txt`
   with 0 mismatches; confirm no moves (`git status --porcelain -- plans` only `??`), `plans/archive/` unchanged.
7. Reply done with: manifest SHA-256 (detached), script SHA, capture time, row/count figures, backup verification line.

No secrets. This is the final pre-signature artifact; any later file change requires a full refresh.
