# P5-C10-MANIFEST-ENTRIES-U-S26 — C10 entries in the final-s24 manifest vs live

**Task:** verify that the `c10-no-pymc-grep.txt` entries in `phase5-results/source-snapshot-final-s24/manifest.json` match the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Entries (2) and live comparison

| Path | Manifest size | Live size | Manifest SHA-256 | Live SHA-256 | Match |
|---|---:|---:|---|---|:---:|
| `phase5-results/c10-no-pymc-grep.txt` | 447 | 447 | `311b2b005cb57bc8…07a4c` | `311b2b005cb57bc8…07a4c` | ✓ |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c10-no-pymc-grep.txt` | 447 | 447 | `311b2b005cb57bc8…07a4c` | `311b2b005cb57bc8…07a4c` | ✓ |

Full hash for both: `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`.

Recomputed live with Python `hashlib.sha256` over each file's bytes and `len()` for size; the manifest's `files[]` entries give `size` and `sha256` per path.

## Result

Both C10 entries match live: 447 B and SHA-256 `311b2b00…07a4c`, no drift.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c10-manifest-entries-u-s26.md` | created (this report) |
