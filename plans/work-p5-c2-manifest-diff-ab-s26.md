# P5-C2-MANIFEST-DIFF-AB-S26 — s24 vs final-s24 manifest, C2 files

**Task:** compare the `source-snapshot-s24` and `source-snapshot-final-s24` manifest entries for C2 evidence files and list the differences.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## C2 evidence entries

| Path | s24 manifest | final-s24 manifest |
|---|---|---|
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B / `f9304987…` | 4,538 B / `f9304987…` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt` | absent | 4,538 B / `f9304987…` |
| `phase5-results/c2-byte-parity-s24.txt` | absent | 4,249 B / `4d16dd2f…` |

## Differences

1. **Added in final** (`phase5-results/c2-byte-parity-s24.txt`, 4,249 B, `4d16dd2fdad8599e…`): the newer C2 evidence file is captured only by the final snapshot.
2. **Added in final** (`source-snapshot-s24/tree/phase5-results/c2-byte_parity-ubuntu.txt`): the final manifest re-records the s24 tree copy of the older file; content identical (4,538 B / `f9304987…`).
3. **Removed:** none. **Changed size/hash:** none for common paths.

## Not in either manifest

`phase5-results/c2-byte-parity-final-s24.txt` (7,551 B, `b3edf050…`, the newest C2 evidence) is **absent from both manifests**; only `c2-byte-parity-s24.txt` (4,249 B) is captured. No snapshot copy of the `-final-s24` file exists (see `plans/work-p5-c3-snapshot-copies-s-s26.md` for the same pattern on C3).

## Result

2 additions in the final manifest (the 4,249 B `c2-byte-parity-s24.txt` and a path duplicate of the 4,538 B ubuntu file), 0 removals, 0 content changes. The newest C2 file (`c2-byte-parity-final-s24.txt`) is in neither manifest.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-manifest-diff-ab-s26.md` | created (this report) |
