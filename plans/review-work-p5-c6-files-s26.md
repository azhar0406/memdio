# Review — P5 C6 evidence files (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c6-files-s26.md` against the live evidence tree, criteria, INDEX, snapshot manifest, and cited C6 reports. The live evidence file's size/hash and recorded run facts are accurate, but the report overstates the status of an unapplied proposal and makes at least one overly broad absence claim.

## Required changes

1. **Do not call the s24 index-update proposal “superseding” the live INDEX row.** The cited `plans/work-p5-index-update-proposal-fix-s24.md` explicitly labels its INDEX edits “proposed” and “not applied.” The live `phase5-results/INDEX.md:16` still marks C6 PENDING against the matrix names. Correct §4 and the conclusion: the proposal recommends PRESENT (local-only) and the stale live INDEX remains uncorrected; it does not supersede that row. The proposed conclusion should distinguish the extant historical C6 evidence from current acceptance/freshness, rather than represent an unapplied edit as the authoritative index status.

2. **Narrow the “no other C6 evidence artifact exists” search claim.** The command `find phase5-results -iname '*c6*'` without excluding snapshot trees returns numerous C6-named plan files and the snapshot copy of the evidence file. The report's sentence says “(excluding snapshot trees)” but the quoted command does not implement that exclusion. Record the actual excluded-tree command or state precisely that only one non-snapshot top-level criterion-6 evidence file was found. There are also many C6 files in the snapshot archives (including plan copies); avoid implying the substring search finds only one file globally.

## Verified claims

- The canonical evidence file is 1,895 bytes with SHA-256 `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0`; it is tracked and clean. Its Git blob is `cbcc1814e80904bd2e233f1ad7ae1a3c68378ebe`, and the committed final-snapshot tree copy is byte-identical with the same blob/hash.
- The snapshot manifest entry records size 1,895, the same SHA, and the expected snapshot path. The file itself records the local-only pytest command, 12 passed, exit 0, zero skipped/failed, tool/host details, and its historical HEAD `64fae9b`.
- The s25 work report and its APPROVED review exist as untracked plan files and record a subsequent 12-test, exit-0 run at `e1b9066`; they do not persist a separate C6 evidence text file. The report correctly notes this separately, but this later run does not change the s24 file's recorded provenance.
- The 16 matrix-named C6 paths are absent and are not required for this local-only criterion. The live INDEX’s C6 row is still PENDING; the cited evidence-tree review flags the stale status. The related `local-evidence.md` table does say 11 tests while the current test file hash matches the cited value and contains 12 test functions, as noted in the report.

No tests, builds, benchmarks, network calls, or Git mutations were performed; only this review file was written.
