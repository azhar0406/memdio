# REVIEW — work-p5-c16-brief-facts-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)

I spot-checked both the report's verified facts (V) and its alleged inaccuracies (§2) against live files.

- **Metadata (V1):** `work-p5-c16-brief-fix-s26.md` is 147 lines / 10,773 B / SHA-256 `53af3ac48109c45d9702399b995a59a96bbd15c1709d939e1aa28fdebbc70b7c`. Exact.
- **§2.1 full-255 arithmetic:** `255 − RS_NSYM(32) = 223 = RS_DATA_SIZE`, so `block[:len(block)−RS_NSYM]` = `block[:223]`, identical to `block[:RS_DATA_SIZE]` — confirming the report's finding that no additional 32 data bytes are dropped.
- **§2.2 short-branch citation:** `lib.rs:167–175` is the full-block branch (`rest.len() >= data_size + nsym`, `&corrected[..self.data_size]` at `:175`); the short branch is `:177–194` (`:185`, `:191`). Confirmed.
- **§2.3 review mtime:** `review-work-p5-c16-user-brief-status-s25.md` mtime is 13:02:19Z, and `review-work-p5-c16-brief-s26.md` is 13:33:58Z — so the report's point that the 13:33:58Z timestamp names the wrong review is correct.
- **§2.4 decisions grep:** `grep -nEi 'ecc|exception' decisions.md` does hit `:127` (the 2026-12-12 parity-predicate wording decision quoting `header||zlib||ecc||framed||signal`) before the H7/H8 and C12 blocks, so "hits only" is false; `grep -nEi 'c16' decisions.md` exits 1 as stated.
- **§2.5 numeric type:** `lib.rs:670` `encode_to_signal_py(text: String) -> Result<Vec<f64>, PyErr>`, `:678` `decode_from_signal_py(signal: Vec<f64>)`; `grep f32` returns no matches. Confirmed `Vec<f64>`, not `Vec<f32>`.
- **C16 status:** remains PENDING; no C16 decision exists (`decisions.md` c16 grep exit 1).

## Required changes

None. The report's verified-fact rows and its five material inaccuracies each reproduce on live files, its arithmetic is correct, and it correctly states that nothing changes C16's PENDING verdict.
