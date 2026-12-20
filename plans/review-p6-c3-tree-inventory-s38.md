# Review: C3 tree inventory s38

**Verdict: CHANGES_REQUESTED.** The 16-line limit is met, and the submitted snapshot did contain 69 untracked plus 2 modified entries, but the inventory is not a reliable comparison with the signed manifest.

## Required changes

1. **Make the inventory complete and use real paths.** `plans/README.md` is omitted. It is one of the 50 untracked manifest rows and is explicitly `KEEP LIVE` / `PLANNED_LIVE` in `planned_readme`. Line 13 also names `plans/verdict-tally-s26.txt`, but the actual untracked path is root-level `verdict-tally-s26.txt`.

2. **Correct the stale/delta analysis on line 3.** The manifest's `census.untracked_count=50` is scoped by `census.scope_predicate` to regular files under `plans/`; 69 was a repo-wide `git status` count. Their difference does not establish that 12 files were added. At the submitted snapshot, the exact decomposition was 50 signed-manifest rows (26 `KEEP LIVE`, 24 `ARCHIVE CANDIDATE`), 4 no-row `plans/` paths (`c3-archive-manifest.json`, the s35 premove review, and the s35 archive-mover/external-refs work files), and 15 no-row paths outside `plans/`. All 50 manifest-untracked rows remained present. Replace the unsupported “12 files added” claim with this scope-aware accounting (or freshly derived equivalent).

3. **Classify files against the signed manifest rather than by filename alone.** Lines 5–6 call `decisions.md` and `status.md` stray temp, but both are in the manifest's seven-entry `live_docs` citation corpus; their modifications are drift-relevant under `census_refresh.drift_detection`. Line 13 calls `plans/s33-worker-test.txt` stray although its signed row is `KEEP LIVE`; line 12's 12 `plans/work-p5-*` files and `plans/temp_c8_lines.txt` are signed `ARCHIVE CANDIDATE` rows. The C3 work/review groups are also mixed `KEEP LIVE`/`ARCHIVE CANDIDATE`, not generically just “plan.” Preserve the <=20-line format while reporting these aggregate dispositions and distinguishing manifest-covered, no-row, and out-of-scope files.

4. **Remove the contradictory wording on line 3.** “No files were modified or deleted” conflicts with the two `M` entries. If the intended claim is that the check was read-only, say “This check made no changes”; separately retain that the working tree had two modified files.

## Verification

The detached signed hash still matches the sidecar: `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`. Review was read-only apart from this review artifact; no tests were needed for this documentation-only inventory check.
