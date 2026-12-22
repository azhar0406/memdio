# P5-C11-MANIFEST-ENTRIES-AG-S26 — C11 entries in the final-s24 manifest vs live

**Task:** verify that the `c11-no-conditional-ecc-grep.txt` entries in `phase5-results/source-snapshot-final-s24/manifest.json` match the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Entries (2) and live comparison

| Path | Manifest size | Live size | Manifest SHA-256 | Live SHA-256 | Match |
|---|---:|---:|---|---|:---:|
| `phase5-results/c11-no-conditional-ecc-grep.txt` | 399 | 399 | `8c002f6e978978f1…` | `8c002f6e978978f1…` | ✓ |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c11-no-conditional-ecc-grep.txt` | 399 | 399 | `8c002f6e978978f1…` | `8c002f6e978978f1…` | ✓ |

Full hash for both: `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`.

Recomputed live with Python `hashlib.sha256` over each file's bytes and `len()` for size.

## Result

Both C11 entries match live: 399 B and SHA-256 `8c002f6e…3ad11e`, no drift.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-manifest-entries-ag-s26.md` | created (this report) |
