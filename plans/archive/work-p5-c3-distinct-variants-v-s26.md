# P5-C3 Distinct Variants V (s26)

**Task:** List the distinct `c3-native-python-byte-parity*.txt` variants with sizes and SHA-256, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T15:57:57Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Distinct variants (3)

7 files match the pattern (excluding `.venv`), collapsing by SHA-256 to **3 distinct contents**:

| # | Variant (live file) | Size | SHA-256 | Lines | Copies |
|---|---|---:|---|---:|---:|
| 1 | `phase5-results/c3-native-python-byte-parity-final-s24.txt` | **5,516 B** | **`7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75`** | 73 | 1 |
| 2 | `phase5-results/c3-native-python-byte-parity-s24.txt` | **2,919 B** | **`30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8`** | 30 | 2 |
| 3 | `phase5-results/c3-native-python-byte-parity.txt` | **4,562 B** | **`e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711`** | 71 | 4 |

## Copy locations

| SHA-256 | Paths |
|---|---|
| `7dbc44e7…ce75` | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| `30b24587…5da8` | `phase5-results/c3-native-python-byte-parity-s24.txt`; `source-snapshot-final-s24/tree/phase5-results/c3-native-python-byte-parity-s24.txt` |
| `e4b223e6…5711` | `phase5-results/c3-native-python-byte-parity.txt`; `source-snapshot-s24/tree/…/c3-native-python-byte-parity.txt`; `source-snapshot-final-s24/tree/…/c3-native-python-byte-parity.txt`; `source-snapshot-final-s24/tree/…/source-snapshot-s24/tree/…/c3-native-python-byte-parity.txt` (nested) |

## Identifying content

- `…-final-s24.txt` (5,516 B): `# CRITERION 3 — … (FINAL FREEZE s24)`, snapshot-pinned header, ends `C3-VERDICT=PASS`.
- `…-s24.txt` (2,919 B): older `Criterion 3 evidence: 3. Native Python/Rust byte parity passes (MEMDIO_PARITY_REQUIRE=1)` block.
- `….txt` (71 lines, 4,562 B): earlier run log `Native/Python byte parity with the native extension required.`

Manifests agree: stable-s24 manifest has only `c3-native-python-byte-parity.txt` (4,562 B / `e4b223e6…5711`); final-s24 manifest has that same file plus `c3-native-python-byte-parity-s24.txt` (2,919 B / `30b24587…5da8`) and the snapshot-tree copy of the 4,562 B file. The `-final-s24` variant (5,516 B) was written after the 07:51 snapshot (07:52) and is not in any manifest.

## Verdict

Recorded: 3 distinct variants — 5,516 B / `7dbc44e7…ce75`; 2,919 B / `30b24587…5da8`; 4,562 B / `e4b223e6…5711`.
