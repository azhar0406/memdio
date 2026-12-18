# P5-C3-SNAPSHOT-COPIES-S-S26 — snapshot copies of `c3-native-python-byte-parity-final-s24.txt`

**Task:** locate all snapshot copies of `c3-native-python-byte-parity-final-s24.txt` and record sizes and SHA-256.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Finding: no snapshot copy exists

The canonical file:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |

- `find` for that exact name outside `.git` returns only the canonical path.
- A SHA-256 scan of every small file in the tree finds that hash in exactly one place: the canonical file itself.
- Neither snapshot manifest (`source-snapshot-s24`, `source-snapshot-final-s24`) lists `c3-native-python-byte-parity-final-s24.txt`.

**So there are 0 snapshot copies** of this file.

## Related files (different content, not copies)

These similarly named files are the earlier non-final C3 evidence and appear in the snapshot trees; none has the `-final-s24` hash:

| Path | Bytes | SHA-256 |
|---|---:|---|
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 | `30b24587…` (same as above) |
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` |
| `phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | 4,562 | `e4b223e6…` (same) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | 4,562 | `e4b223e6…` (same) |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c3-native-python-byte-parity.txt` | 4,562 | `e4b223e6…` (same) |

The `-final-s24` file (5,516 B) is larger and newer than both earlier versions; the snapshots captured only the `-s24` (2,919 B) and plain (4,562 B) versions.

## Result

0 snapshot copies of `c3-native-python-byte-parity-final-s24.txt`; the only copy is the canonical 5,516 B file with SHA-256 `7dbc44e7…`. Six files of two earlier C3 versions exist (2,919 B `30b24587…` and 4,562 B `e4b223e6…`).

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-snapshot-copies-s-s26.md` | created (this report) |
