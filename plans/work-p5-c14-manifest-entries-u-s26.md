# P5-C14-MANIFEST-ENTRIES-U-S26 — C14 entries in the final-s24 manifest vs live

**Task:** verify that the `c14-phase4-schema-fixture.json` entries in `phase5-results/source-snapshot-final-s24/manifest.json` match the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Entries (2) and live comparison

| Path | Manifest size | Live size | Manifest SHA-256 | Live SHA-256 | Match |
|---|---:|---:|---|---|:---:|
| `phase5-results/c14-phase4-schema-fixture.json` | 9,403 | 9,403 | `8828a0f0326ae7fa…defcb` | `8828a0f0326ae7fa…defcb` | ✓ |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c14-phase4-schema-fixture.json` | 9,403 | 9,403 | `8828a0f0326ae7fa…defcb` | `8828a0f0326ae7fa…defcb` | ✓ |

Full hash for both: `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`.

Recomputed live with Python `hashlib.sha256` over each file's bytes and `len()` for size; the manifest's `files[]` entries give `size` and `sha256` per path.

Note: `find` shows 4 copies of the file on disk (canonical + 3 snapshot copies, including the nested `source-snapshot-final-s24/.../source-snapshot-s24/...` one), but the final-s24 manifest only records the 2 listed above (it does not double-record the nested copy).

## Result

Both C14 entries match live: 9,403 B and SHA-256 `8828a0f0…defcb`, no drift.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-manifest-entries-u-s26.md` | created (this report) |
