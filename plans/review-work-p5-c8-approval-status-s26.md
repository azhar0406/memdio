# REVIEW — work-p5-c8-approval-status-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Criterion text (`exit :12`):** matches the native-required gate proof, Local-only.
- **INDEX `:18`:** C8 row PRESENT, native-import failure AND exit != 0, paired with c3, "Proper evidence header". Exact.
- **Evidence identity:** red leg `c8-red-leg-scratch-venv.txt` = 35,134 B / 634 lines / sha `c2c29cfb...` / mtime 03:45:28 / tracked-clean; green run `c8-native-green-run.txt` = 1,212 B / 11 lines / sha `49e12730...` / mtime 03:35:21 / tracked-clean. Exact.
- **Result block `:617-633`:** `red_full_rc=1 red_single_rc=1 neg_rc=0 green_rc=0`; grep_PASS on NativeExtensionRequired, "compiled memdio_rs_native extension not found", ERROR at setup of test_zlib_stream_c0_c5; forbidden_ABSENT all four logs. Exact. No `C8-VERDICT`/`VERIFY SUMMARY` line (grep count 0) - correctly cited as the rc/grep block instead.
- **Green run:** `81 passed in 38.12s`, `# exit: 0`, only UTC+CMD header. Exact.
- **Approval reviews:** `review-p5-c8-rerun-s23.md:3` APPROVED (03:59:19Z); `review-work-p5-c8-files-s26.md:3` APPROVED (14:10:06Z) with the 1,212/`49e12730` and 35,134/`c2c29cfb` table and the "size/hash only, does not rerun" limit; `review-p5-c8-ready-check-fix4-s24.md:3` APPROVED (07:52:30Z). All exact.
- **Latest-verdict ordering at capture:** up to 14:24Z the newest C8-scoped verdict is #8 APPROVED (14:10:06), previous #7 CHANGES_REQUESTED (13:08:58). Exact. Later reviews (14:59-16:42) are expected shared-worktree drift.
- **s25 fix unreviewed:** `work-p5-c8-status-fix2-s25.md` = 11,252 B, mtime 14:00Z, no review. `work-p5-c8-status-check-s26.md` does end "APPROVED with the documented qualifications" (a self-verdict, correctly discounted).

## Non-blocking note
- §6 census: the report lists twelve `work-p5-c8-*-s26.md`, naming `status-facts` (mtime 14:36Z, after the 14:24 capture) and omitting itself (`approval-status`, 14:15Z). mtime is last-write only and the set is volatile, so this does not affect any conclusion; only `files` is reviewed among them.

## Required changes
None. Both evidence identities, the result block, the green run, all three cited reviews and the verdict ordering reproduce exactly; the report is careful to keep "bound" (identity) distinct from "certified" (execution) and to record the s24 vs s26 governance tension without re-adjudicating it.
