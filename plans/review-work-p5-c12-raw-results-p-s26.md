# REVIEW — work-p5-c12-raw-results-p-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **`phase5-results/c12-raw-final-s24/results.tsv`:** 336 B / 7 lines, sha256 `7a4bc8de32f36256b224dca99a41c2721fd18ae447c24a959c0884dc043dc1bb`, blob `32a49a39cc95a91e34d17b29c7b5ca7df016dd00`, tracked-clean. Exact. Rows: header + fmt, clippy, test, machete, deny, chain_all_five, all exit 0.
- **`phase5-results/c12-raw-final-s24-fix2/results.tsv`:** 352 B / 7 lines, sha256 `283d66a7fe05a339e2efab7a31ccf88113bb830630ee4db069ce37468fadaf50`, blob `de1e1ba803de5efd0ed7681ab0dd230593310e6c`, tracked-clean. Exact. Rows: fmt, clippy, test, machete, deny, maturin, pytest, all exit 0.
- **Distinctness:** different sizes, hashes, blobs and step sets (`chain_all_five` vs `maturin`+`pytest`). Exact.

## Minor note (not a required change)
- The fix2 file has no header row (all 7 lines are data), so the "columns step/start_utc/end_utc/exit" description applies to its data rows only; the s24 file does carry the header. Line and row counts are right for both.

## Required changes
None. Both recorded sizes, line counts, hashes and blobs reproduce exactly, and both files are tracked-clean.
