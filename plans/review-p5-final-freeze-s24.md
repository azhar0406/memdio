# Review — Phase 5 final freeze report, session 24

**Verdict: CHANGES_REQUESTED.** The recorded hashes and C1–C3 commands/results match the artifacts, but the report overstates execution provenance and repeats an inaccurate verifier claim.

## Required changes

1. **Correct test-to-snapshot attribution** (`plans/work-p5-final-freeze-s24.md:20,65–71`). The evidence headers cite the manifest and state that tests ran in the live worktree; that citation identifies the intended snapshot but does not prove the commands ran against its exact bytes. Replace “prove they ran against the preserved contents” with this limitation and require contemporaneous comparison of relevant source and binary inputs before claiming an exact match. The three final evidence files were created after the snapshot and are not among its 1542 entries; identify them as separate, independently preservable evidence. Do not treat a cited digest as an authentication of those results.
2. **Correct verifier availability and snapshot scope** (`:24–34,68–70`). `phase5-results/source-snapshot-s24-verify-v2.py` defaults to the older snapshot but accepts `--snapshot phase5-results/source-snapshot-final-s24` with `--expected-manifest-sha256 b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`; its integrity mode returned PASS for this final snapshot. Qualify that the digest needs an external trusted source, top-level hashes are reported rather than authenticated, and its strict live exclusions target the older snapshot. State the snapshot is selected content, not a complete reproducible environment: excluded venv/dependencies, ignored inputs and `.git` are not established irrelevant; the README's restore recipe uses current HEAD rather than the captured commit.
3. **Qualify binary build provenance** (`:46–51,69`). Identical pre/post hashes establish matching endpoints for the eight recorded files, not “no drift during the build” across all inputs, nor independent proof that the recorded compiler or source produced this binary. Keep the missing raw log caveat, and correct “only” the summary is preserved: the pre/post hash records and results TSV are also included in the snapshot.

## Verified

Independent hashing reproduced all 1542 manifest entry hashes/sizes, identity `faa149c6…`, manifest `b3944c7e…`, and native snapshot/live SHA-256 `d70bd1e9…`. The evidence records report C1 two exit-0 checks, C2 72 passed/exit 0, and C3 11 passed/exit 0 with the stated commands and output sizes. No tests, source edits, Git mutations or benchmarks were performed.
