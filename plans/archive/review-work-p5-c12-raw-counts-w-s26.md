# REVIEW — work-p5-c12-raw-counts-w-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **`c12-raw-final-s24` = 11 files, 21,569 B:** `os.listdir` gives exactly the 11 listed names/sizes (chain.log 10,217 ... versions.txt 452), sum 21,569, `du -sb` 25,665, no subdirs or symlinks; 5 tracked + 6 ignored `.log`. Exact, including every mtime.
- **`c12-raw-final-s24-fix2` = 13 files, 10,771 B:** all 13 names/sizes exact (e.g. test.log 6,549, input-hashes 1,090), sum 10,771, `du -sb` 14,867; 6 tracked + 7 ignored `.log`. Exact.
- **Ignore rule:** `.gitignore:66` is `*.log`; every `.log` is ignored and `git status` shows neither directory as having untracked files. Exact.
- **Cross-references:** `work-p5-c12-evidence-paths-s26.md:95,97` (11/21,569/5 and 13/10,771/6), `work-p5-c12-final-check-s24.md:35` (13 names), `work-p5-c12-loop-check-s26.md:80`, `work-p5-c12-final-check-verify-s24.md:15`, `work-p5-c12-final-prep-claim-check-s24.md:26`, `work-p5-c12-evidence-header-check-fix2-s24.md:44` (no chain.log), `work-p5-c12-final-review-prep-s24.md:66,68` (04:35 excluded / 07:46 canonical) and `work-p5-c12-closure-s26.md:21` (7 rows, 07:46:04-11Z) all say what is quoted. Exact.
- **Tracked change statement:** at review time `git status --porcelain` shows ` M memdio-issues.md` and ` M status.md`, matching the report's capture-time note.

## Required changes
None. Both counts, every name/size/mtime, the git classification and every cross-reference reproduce exactly.
