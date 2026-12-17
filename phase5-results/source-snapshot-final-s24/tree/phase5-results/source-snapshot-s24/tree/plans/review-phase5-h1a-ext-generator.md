# REVIEW — H1a-EXT golden generator (author 7c53e6f9)

Date: 2026-12-12. Read-only re-review after the H1a-MIN review (CHANGES_REQUESTED, 4 items).

## Verdict: CHANGES_REQUESTED (2 of 4 items resolved; 2 remain)

## Resolved (confirmed)
- **Item 1 (750 MB files) — FIXED.** `SIGNAL_F64_LE` is now pinned only for the small
  C1 byte vectors; C2–C6 keep header/zlib/RS/framed goldens and compare signals live.
  Final sizes 3.9 MB JSON + 4.1 MB Rust; hashes `51044b9f…` / `e83d20b6…` match the
  report and the current files (verified).
- **Item 4 (stale report) — FIXED.** Report hashes match the current tree.
- C0/C1 constant names unchanged (14 names), two-run determinism + `--check` exit 0
  recorded in the report.

## Blocking item A — bench goldens still missing (bench_seed/bench_order/codec_order)
The regenerated `codec_vectors.json` has top-level keys `{metadata, vectors}` and
**no** `bench_seed`, `bench_order`, or `codec_order` entry. Harness H1 ("bench
seed/order") and matrix P-B6 §3.4 require them, and
`tests/test_codec_determinism.py::test_bench_ordering_matches_h1_goldens` still fails:
`codec_vectors.json has no 'bench_seed' entry`. This was blocking item 2 of the prior
review and is not addressed by the C0–C6 extension. Add the three keys (derive_seed
over the pinned gate bytes, shuffle_cells order, codec_order(1)/codec_order(2)).

## Blocking item B — scope label still false ("H1a-MIN, C0+C1")
The generated metadata still reads
`"generator": "memdio-rs/tests/gen_parity_goldens.py (H1a-MIN, C0+C1)"`
while the file now contains 46 vectors across C0–C6. The label is a false statement
about the artifact's contents; relabel to H1a-EXT / C0–C6 (and fix the generator's
docstring, which still says "C0 and C1 classes only").

## Note on the review summary
The task summary quotes stale hashes (`41a204c2…`/`5dde641f…`, the intermediate 227 MB
state); the report's final hashes (`51044b9f…`/`e83d20b6…`) are the correct, current
ones. Report is authoritative.

## Correct as-is
- 46 vector ids with per-class counts matching the matrix C0–C6; seeds/lengths mirror
  `tests/test_codec_parity_matrix.py`.
- Corruption goldens pin RS_CLEAN / RS_CORRUPTED / CORRECTED_EXPECTED / ERRORS
  (1/8/16 correctable, 17 reject); malformed blobs pinned.
- Deterministic (fixed seeds), `--check` diffs JSON + Rust in memory.
