# REVIEW — work-p5-c1-goldens-lines-q-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **File count = 2:** `tests/parity_vectors/` holds exactly `codec_vectors.json` and `signals.bin`, both tracked-clean, both last committed `fa28533`, mtime 2026-12-16T12:49:58Z, mode 644. Exact.
- **codec_vectors.json:** 2,272,381 B, 2,214 lines (`wc -l` = `splitlines`), sha256 `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1`, blob `592649b5...`. Exact.
- **signals.bin:** 829,440 B, `wc -l` = 2,425 (0x0A bytes), `splitlines()` = 4,961, sha256 `3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1`, blob `9bdc2c2e...`. Exact; the binary-splitter caveat is correct.
- **C1 evidence cross-references:** `work-p5-c1-golden-hashes-s26.md:29/30/49/50`, `review-work-p5-c123-recheck-s26.md:16`, `work-p5-c1-inputs-facts-s26.md:34/35`, `work-p5-c1-golden-exists-s26.md:22/23`, `work-p5-c1-check-snapshot-check-s26.md:20/21`, `work-p5-c1-check-snapshot-s26.md:45/46` all record the same sizes and hashes. Exact.
- **C1 evidence file:** `c1-goldens-check-final-s24.txt` has the `--check` command at :56, two "no drift" lines and `C1-VERDICT=PASS` at :80; consistent with unchanged live hashes (check not re-run). Exact.

## Required change
1. **The `work-p5-golden-consumer-map.md:17,18` citation names a file that does not exist.** The real file is `plans/phase5-golden-consumer-map.md` (254 lines); its :17/:18 rows do carry the cited values (codec 2,272,381 B `16a46764360f0229`; signals 829,440 B `3c2ad100d35d050d`). Correct the path in the match table.

## Why changes
Every measurement and every other cross-reference reproduces, but one cited source cannot be opened as written (`git log --all` shows no such path ever existed), so a reader cannot follow that row.
