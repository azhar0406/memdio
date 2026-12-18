# REVIEW - work-p5-c12-evidence-facts-ap-s26.md

**Verdict: CHANGES_REQUESTED**

Read-only review at HEAD e1b9066 (`phase5-parity`). Only this review file was written.

## Claims re-verified (these hold)
- **Identity:** 107 lines / 6,875 B, sha256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`, tracked-clean, mtime 2026-12-17T07:46:33Z, newline-terminated. Exact.
- **Verdict line:** L107 is `# C12-VERDICT=PASS`, the last line, preceded by the L105-L106 SCOPE note. Exact.
- **Final-s24 manifest:** the canonical entry is 6,875 B / `743c2444...` (0 drift). Exact.
- **Predecessor:** `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` = 23,812 B / sha `d32760b8...`. Exact.
- **Raw dir:** `c12-raw-final-s24-fix2/` has 13 files and results.tsv shows all 7 methods exit 0 in 07:46:04-07:46:11Z. Exact.
- **RESULT section:** L62-L69 record exit 0 for fmt/clippy/test/machete/deny/maturin/pytest. Exact.

## Required changes
1. **The manifest cross-check is incomplete.** The final-s24 manifest holds TWO entries for this file: the canonical 6,875 B / `743c2444...` one, and the nested `source-snapshot-s24/tree/...` copy at **10,917 B / `656002ca...`**. The report quotes only the matching one and says "matches live (0 drift)".
2. **The snapshot-copies cross-check is misquoted.** `work-p5-c12-snapshot-copies-s-s26.md` records **4 copies in two distinct versions** - 2 at 6,875 B / `743c2444...` (live + final-s24 tree) and 2 at **10,917 B / `656002ca...`** (s24 tree + its re-embedding, the pre-toolchain original). The report says "live + final-s24 tree copies both 6,875 B" as if that were the report's whole finding; quote the 4-copy/two-version result.
3. **The L27 self-record does not exist.** The report says "This file's own line-27 self-record (`wc -l` 107 / `wc -c` 6875 / `sha256sum` 743c2444...)". Live L27 is `#   d424815f...  memdio-rs/Cargo.lock` - an input hash line. The file contains no `wc -l`/`wc -c`/`sha256sum` self-record of its own length at all. Remove the claim (or cite where the record actually lives).

## Why changes
Size, sha and the verdict line are exact, but three supporting claims are wrong: one omits half of the manifest record, one misstates what a cited report found, and one cites a nonexistent self-record.
