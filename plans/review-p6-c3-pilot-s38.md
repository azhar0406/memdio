# Independent gate review: C3 pilot-100 (s38)

**Verdict: APPROVED.** The on-disk state, exact pilot set, logs, staging, and verification evidence match the result report. No required changes.

## Repository and manifest

- Branch is `phase6-archive`; HEAD is `ef144c1a474c4feeef9eb176a3a04ad9555e45e9`. The branch reflog contains only its creation from that HEAD, so no new commit exists.
- Manifest SHA-256 remains `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`.
- No upstream or remote `phase6-archive` ref exists, no tag points at HEAD, and the sole tag (`v0.2.0`) predates the pilot at another commit. No push/tag is evident.

## Exact pilot and no `--all`

- Independent derivation from the signed manifest and hold JSON gives 3,308 ARCHIVE CANDIDATE rows, 279 held, and 3,029 eligible. This matches the recorded dry-run (`planned=3029`, `executed=0`) and its first/last paths.
- The sole line-delimited apply log exactly matches the reported apply JSON: `planned=100`, `already_moved=0`, `executed=100`, `errors=[]`, with the expected first/last paths.
- `plans/archive/` has exactly 101 files: `CONSOLIDATION-SUMMARY.md` plus the derived first 100 eligible destinations. All 100 destinations exist and all 100 sources are gone; zero held rows moved.
- The breakdown is exactly 96 tracked plus 4 untracked rows. All 2,929 remaining eligible sources still exist and their destinations are absent. Together with the single limit-100 log and exact archive set, this confirms no `--all` or additional mover run occurred.
- The index contains exactly the 96 expected `R100` renames and zero other staged entries. `git diff --stat HEAD -- plans` reports 96 files changed, 0 insertions, 0 deletions.

## Verification evidence

- The result records `phase5_verify.sh` exit 0 / `RESULT: PASS`. It was not rerun in this read-only review because the script writes `phase5-results/c14-phase4-schema-fixture.json`; no contradictory evidence was found.
- Independent parsing of `after-pilot-link-report.json` confirms `archive-warn`, OK=594, WARN=6, FAIL=386, live_fail=386, and six downgraded archive warnings; list lengths match those totals.
- None of the seven named live docs appears in the live FAIL set. No moved source or moved destination appears in that set, and no moved source accounts for an archive warning.
- Read-only rerun of `check_relative_links.py --root .` returned exit 2, `OK=594 WARN=0 FAIL=392`, exactly the recorded baseline.
- The exact reconciliation snippet with the actual pilot log returned `reconcile_ok executed_dests= 100`, exit 0.

The reviewer performed no moves, unstaging, staging, commits, pushes, or tags; repository status was unchanged by all read-only checks. This report is the only repository write.

`memdio encode` timed out after 60 seconds and returned no memory ID; the verdict is based on direct repository, JSON, log, and read-only command evidence.
