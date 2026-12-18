# REVIEW - work-p5-c12-latest-repro-aq-s26.md

**Verdict: APPROVED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified independently (all hold)
- **Target/review state:** `work-p5-c12-latest-state-s26.md` = 10,098 B / 152 LF (153 `splitlines`, no final newline), mtime 16:28:58Z; its review is 1,967 B, CHANGES_REQUESTED, mtime 16:22:28Z (earlier than the doc), with the single required change "the assigned deliverable is missing"; `work-p6-c2-decision-package-s26.md` exists. The three sibling C12 reviews are all APPROVED at 17:01:48Z / 17:21:49Z / 17:37:10Z. Exact.
- **Named numbers:** c12 loop = 107 L / 6,875 B, sha `743c2444...6fe79`, ends `# C12-VERDICT=PASS` + LF (1 PASS, 0 FAIL markers), tracked-clean, mtime 07:46:33Z; the raw-log cite at :99-100 names `c12-raw-final-s24-fix2/` plus results/versions/input-hashes/native-provenance/start-end; the pre-toolchain canonical = 23,812 B / 531 L / `d32760b8...946e0`, mtime 07:44:35Z. Exact.
- **Raw-directory counts:** s23 6, s23-retry2 6, s24 11, fix 12, fix2 13, toolchain-fix 19 - all match, with the reported tracked counts (1/1/5/6/6/11) and byte totals (22,753/35,141/21,569/12,322/10,771/14,676). Exact.
- **results.tsv rows:** s23 5, retry2 5, s24 7, fix 6, fix2 7 (exit column all 0, start 07:45:57Z -> end 07:46:11Z), toolchain-fix 6; `chain_meta.txt` reads `chain exit=0 start=2026-12-17T04:35:39Z end=2026-12-17T04:35:43Z`. Exact.
- **The two defects:** the doc does say s24 has "6 rows incl. `chain_all_five`" while live s24 has 7 rows (the `step` row uncounted); `input-hashes.txt` has 12 lines of `<64hex>  <path>` with no OK/FAILED tokens. Exact.
- **"Fully tracked" qualification:** exactly 7 files in the cited dir are untracked, and they are the 7 `*.log` files ignored by `.gitignore:66`; the same pattern holds in the other dirs. Exact.
- **Surrounding cross-checks:** 4 on-disk copies = 2 versions (6,875/`743c2444` x2; 10,917/`656002ca` x2); final-s24 manifest records 6875 / `743c2444` / 0o644 with `origin: untracked` plus the 10,917 B entry; INDEX:22 is the stale "fmt/test PASS, clippy/machete/deny BLOCKED" row, INDEX:30-32 sizes 299/740/3,601 reproduce (old raws 25,155/642, 442/17, 835/28), INDEX:50 lists c5/c6/c7/c13/c16 without c12; decisions.md has 0 E7/E8 hits with the C12 MSRV sections at :190 and :205. Exact.

## Notes
- The "capture cutoff 17:29:27Z-17:47:44Z" window is a process claim that cannot be re-derived from files; the numbers above all reproduce at review time.

## Required changes
None. Every measured number, both defects and all cross-checks reproduce exactly.
