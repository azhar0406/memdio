# Review — C3 README post-move refresh (s39)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Correct/clarify the link-gate count in `plans/README.md:51-52`.** The README presents the post-move archive gate as `OK=594`, but the s39 detail records `OK=595`, and independent fresh runs in this review produced `OK=595` for both the current relative-link check and the archive-warn gate. Keep `OK=594` only as an explicitly labelled pre-refresh/C3 baseline; update the current post-move figure to `OK=595` (or clearly label the old measurement and add the current one).
2. **Satisfy the stated phase5 acceptance before approval.** The exact requested `bash scripts/phase5_verify.sh` run exited **1**, with **77 passed, 4 errors**. All four errors are pytest `tmp_path` setup failures: `/home/node/tmp/pytest-of-root` is not owned by the current user. Re-run with a correctly owned/writable `TMPDIR` and record exit 0 (the s38 remainder result documents a passing run with `TMPDIR=/home/node/tmp/opencode/pytest-root`). This appears environmental, not a source/code regression, but the requested exit-0 acceptance is currently unmet.

## Evidence reviewed

- The README diff is the requested 35 insertions/42 deletions. No `scripts/`, `tests/`, or `memdio-rs/` diff is present; pre-existing dirty result/status files were not attributed to this README change.
- `plans/c3-archive-manifest.json` hashes to `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`, revision 2. `sha256sum -c /home/node/tmp/opencode/c3-final-manifest.sha256` returned `plans/c3-archive-manifest.json: OK`. `decisions.md` records the user-signed hash and the C3 execution order; the README's detached-sidecar description matches that binding.
- Independent manifest/hold-set reconciliation found 6,034 rows: 3,308 ARCHIVE CANDIDATE, 2,717 KEEP LIVE, and 9 DEFER/USER-GATED. The hold search gives 279 held and 3,029 eligible rows. All 3,029 eligible sources are gone and destinations exist; all 279 held sources remain and no held destination exists. All moved destination and held source content hashes match the signed rows.
- `plans/archive/` contains exactly 3,030 regular files: the 3,029 expected destinations plus `CONSOLIDATION-SUMMARY.md`; there are no missing, extra, or duplicate destinations. The committed move set has 3,011 expected renames and 18 expected previously-untracked destinations. HEAD and `origin/phase6-archive` are both `e6e42d8`; HEAD has one parent and no tag points at it.
- The current README has no stale `No files have been moved yet`, `PENDING USER SIGN-OFF`, or equivalent draft claims; its remaining mention of the old state explicitly says it was superseded. It is a 70-line lean index, not a full listing, and contains no CJK text.
- The pending C4/C5/C6/C7 descriptions, user-only release/tag/merge boundary, and 279-held-row note agree with the final 60-line `status.md` tail (especially lines 4034-4035). The cited s38 remainder review is APPROVED.

## Verification results

- `python3 scripts/check_relative_links.py --root .` → exit **2**, `OK=595 WARN=0 FAIL=392` (known scratch-doc failures). No diagnostic line originates at `plans/README.md`: **0 FAIL / 0 WARN** from the README.
- Additional read-only `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root .` → exit **2**, `OK=595 WARN=6 FAIL=386`, `live_fail=386 live_warn=0 archive_downgraded_warn=6`; all seven manifest live docs have zero FAIL diagnostics, and no moved source/destination appears in the LIVE FAIL set.
- `bash scripts/phase5_verify.sh` → exit **1**, as detailed above; the native build and preceding checks passed, but parity pytest stopped on the four temporary-directory fixture errors.
- `memdio search` failed with `database is locked`; the required `memdio encode` attempt timed out after 60 seconds with no memory ID. The verdict is based on direct repository and command evidence.
