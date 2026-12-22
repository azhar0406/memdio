# P5-C3-EVIDENCE-FACTS-AP-S26 — all `c3-native-python-byte-parity*` primaries

**Task:** verify sizes, SHA-256 and line counts of all `c3-native-python-byte-parity*` primary evidence files.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## The 3 primaries (top level of `phase5-results/`)

| File | Bytes | Lines | SHA-256 | Tracked |
|---|---:|---:|---|---|
| `c3-native-python-byte-parity-final-s24.txt` | 5,516 | 73 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` | yes |
| `c3-native-python-byte-parity-s24.txt` | 2,919 | 30 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | yes |
| `c3-native-python-byte-parity.txt` | 4,562 | 71 | `e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711` | yes |

## Consistency with manifests and INDEX

| File | s24 manifest | final-s24 manifest | Note |
|---|---|---|---|
| `-final-s24.txt` | absent | absent | newest; not captured by either snapshot |
| `-s24.txt` | absent | 2,919 B / `30b24587…` | matches live |
| `.txt` | 4,562 B / `e4b223e6…` | 4,562 B / `e4b223e6…` | matches live |

`phase5-results/INDEX.md:13` lists `c3-native-python-byte-parity.txt` as the C3 evidence (PRESENT, proper header, must pair with the C8 red leg).

## Result

3 primaries, all tracked; live sizes/hashes are internally consistent and match the manifest where recorded. The `-final-s24` file (5,516 B / 73 lines / `7dbc44e7…`) is the newest and is in neither manifest; the `.txt` (4,562 B / 71 lines / `e4b223e6…`) is in both; the `-s24.txt` (2,919 B / 30 lines / `30b24587…`) is in the final manifest only.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c3-evidence-facts-ap-s26.md` | created (this report) |
