# REVIEW — H1a-FIX golden generator (author 7c53e6f9)

Date: 2026-12-12. Read-only re-review after review-phase5-h1a-generator.md (2 items left).

## Verdict: CHANGES_REQUESTED (1 blocking)

## What is now fixed in the generator source (correct)
`memdio-rs/tests/gen_parity_goldens.py` (mtime 23:30:09) has been updated to:
- add a `bench` block — `bench_gate_hex`, `bench_seed` (derive_seed), `bench_order`
  (shuffle_cells), `codec_order` ({"1":…,"2":…}) — closing prior blocking item A;
- relabel metadata to `"(H1a, C0-C6 + bench)"` — closing prior blocking item B;
- move signal pins to a sidecar (`tests/parity_vectors/signals.bin` + `signal_refs`),
  further shrinking the committed files.

## Blocking item 1 — golden artifacts were NOT regenerated after the source update
The committed artifacts are stale relative to the generator:

- `tests/parity_vectors/codec_vectors.json` (mtime 23:27:22) still has metadata
  `"…(H1a-MIN, C0+C1)"` and **no** `bench` / `bench_seed` / `bench_order` / `codec_order`.
- `tests/parity_vectors/signals.bin` does **not** exist.
- `--check` now reports drift on all three files and exits non-zero:
  ```
  DRIFT: …/tests/parity_vectors/codec_vectors.json
  DRIFT: …/memdio-rs/tests/parity_goldens.rs
  DRIFT: …/tests/parity_vectors/signals.bin
  --check FAILED: regenerate with gen_parity_goldens.py (never edit goldens by hand)
  ```

Consequence: the summary's "two runs byte-identical (51044b9f…/e83d20b6…) + `--check`
exit 0" describes the **pre-update** artifacts; it is no longer true. The H3b
determinism test (`test_bench_ordering_matches_h1_goldens`) still reads
`bench_seed`/`bench_order`/`codec_order` from the JSON and still fails against the
stale file.

Fix (single action): run `python memdio-rs/tests/gen_parity_goldens.py` to regenerate
`codec_vectors.json`, `parity_goldens.rs`, and `signals.bin` from the updated source,
then re-verify `--check` exit 0 and the H3b determinism test goes green.

## Correct as-is
- Generator source now implements the bench goldens (mirroring `run_repeats.py`),
  the corrected scope label, and the sidecar split; 46 C0–C6 vectors and C0/C1 name
  stability are retained.
