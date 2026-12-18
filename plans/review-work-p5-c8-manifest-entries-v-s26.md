# REVIEW — work-p5-c8-manifest-entries-v-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Manifest source:** final-s24 manifest = 523,936 B, sha256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`, 1,542 entries. Exact.
- **Exactly two C8 evidence entries:** the only `c8-*` basenames are `c8-native-green-run.txt` and `c8-red-leg-scratch-venv.txt` - no plan documents appear under `c8-*` in this manifest, but the two evidence entries are exactly the ones checked.
- **green-run:** manifest 1,212 B / `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`; live 1,212 B / same digest, 11 lines, newline-terminated, tracked-clean, commit `dfdef82`, mtime 2026-12-17T03:35:21Z, blob `441bd6c8...`. Exact.
- **red-leg:** manifest 35,134 B / `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`; live 35,134 B / same digest, 634 lines, newline-terminated, tracked-clean, `dfdef82`, mtime 03:45:28Z, blob `5e45c44f...`. Exact.
- **Snapshot copies:** all six rows (3 tree locations x 2 files) exist and are byte-identical to their primaries. Exact.
- **Manifest copy entries:** the manifest records the canonical path plus the `source-snapshot-s24/tree/...` path for each file, all 1,212/`49e12730` and 35,134/`c2c29cfb`. Exact.
- **Cross-references:** `review-work-p5-c8-files-s26.md:9,10`, `work-p5-c8-evidence-lines-f-s26.md:11,12`, `work-p5-c8-evidence-ls-fix-s26.md:30,31`, `work-p5-c8-approval-status-s26.md:29`, `work-p5-c8-approval-status-check-s26.md:31`, `work-p5-c8-approval-status-fix-s26.md:36` and `review-work-p5-c8-header-order-s26.md:9` all say what is quoted. Exact.

## Required changes
None. Both entries, all copy paths, the live facts and every cross-reference reproduce exactly.
