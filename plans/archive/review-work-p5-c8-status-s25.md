# REVIEW — work-p5-c8-status-s25.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only against the live tree (HEAD e1b9066, branch phase5-parity). No source, plan or evidence files edited; this review file is the only write.

## Verified correct

- **HEAD/branch:** `e1b9066`, `phase5-parity` (§3 header, §8). Confirmed.
- **Manifest identity (§1):** `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`, `identity_digest faa149c6…2e88`, `captured_at_utc 2026-12-17T07:51:12Z`, `repo.base_commit_HEAD 64fae9be…062e`, `repo.branch phase5-parity`, `contents.entry_count 1542`, `tracked_count 527`, `untracked_count 1014`, `total_bytes 30602759`, `drift_check.live_drift_paths []`, `head_stable True`, `branch_stable True`. All confirmed live (note: counts live under `contents.*`, not top-level — the plan's table placement is acceptable).
- **§2.2 hash check:** independently reproduced over all 1542 `manifest.files` entries: 0 missing, 1539 checksum match, 3 mismatch — exactly `phase5-results/source-snapshot-s24-verify-v2.py`, `plans/phase5-ci-capture-recipe-fix-s24.md`, `status.md`. No `memdio-rs/` path among them. Confirmed.
- **§3 native binary:** snapshot `.so` sha256 `d70bd1e9…b8bfd6a5` = manifest record; live `.venv/…/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` exists with the same sha256. Confirmed.
- **§2.1 modified file:** ` M status.md` is the one modified path. Confirmed.
- **§4 scripts/tests present:** all listed files exist; `tests/test_check_relative_links.py` has 25 `def test_` cases; `test_native_python_byte_parity.py` has 11 test functions plus R1 authority tests. Confirmed.
- **§0 chain / §9 docs:** every referenced doc exists; `review-p5-c8-ready-check-fix4-s24.md` states Verdict APPROVED. Confirmed.
- **§5/§6 concerns:** `run_criterion8_red` accepts any non-zero exit without asserting `NativeExtensionRequired`; "ready" vs "certified" distinction; c8/c3 pairing partial — all consistent with fix4 and the live script. Confirmed.

## Required changes

1. **Untracked-file count is wrong (§2.1, §8).** The plan states "51 lines: 1 modified, 50 untracked" and "1 M + 50 ??". Live `git status --porcelain` shows 1 modified and **152+ untracked** (159 at re-check — the count is volatile in this shared worktree, but it is far above 50). All untracked paths are under `plans/` and none is a `memdio-rs/` file, so the substantive conclusion holds, but the numbers "51" and "50" must be corrected (or the exact count at run time must be restated as a point-in-time figure with the actual number).

## Minor

- **§5 line range:** the plan says `run_criterion8_red` is "at lines 127–154". Live: the function opens at line 127 and its closing brace is at line 155, so the correct range is 127–155. Minor off-by-one; cite 127–155.
