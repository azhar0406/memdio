# P5-C16-MANIFEST-ENTRIES-U-S26 — C16 entries in the final-s24 manifest vs live

**Task:** verify that the `c16-divergence-review.md` entries in `phase5-results/source-snapshot-final-s24/manifest.json` match the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Entries (2) and live comparison

| Path | Manifest size | Live size | Manifest SHA-256 | Live SHA-256 | Match |
|---|---:|---:|---|---|:---:|
| `phase5-results/c16-divergence-review.md` | 15,496 | 15,496 | `f8c77bdc7f50f5ba…b9c1da` | `f8c77bdc7f50f5ba…b9c1da` | ✓ |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md` | 15,496 | 15,496 | `f8c77bdc7f50f5ba…b9c1da` | `f8c77bdc7f50f5ba…b9c1da` | ✓ |

Full hash for both: `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`.

Recomputed live with Python `hashlib.sha256` over each file's bytes and `len()` for size; the manifest's `files[]` entries give `size` and `sha256` per path.

## Result

Both C16 entries match live: 15,496 B and SHA-256 `f8c77bdc…b9c1da`, no drift.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-manifest-entries-u-s26.md` | created (this report) |
