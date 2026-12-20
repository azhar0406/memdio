# P5-C2 Unpinned Evidence (s26)

**Task:** Verify the unpinned state of `phase5-results/c2-byte-parity-final-s24.txt` and note the INDEX discrepancy, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T13:5xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. File state

| File | Size | SHA-256 | Git | Notes |
|---|---:|---|---|---|
| `phase5-results/c2-byte-parity-final-s24.txt` | 7,551 B | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | tracked, unmodified | FINAL FREEZE s24, `C2-VERDICT=PASS`, HEAD `64fae9b`, snapshot `p5-final-s24-20261217T075112Z-faa149c6` |
| `phase5-results/c2-byte-parity-s24.txt` | 4,249 B | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | tracked | earlier rerun at 06:51Z |
| `phase5-results/c2-byte_parity-ubuntu.txt` | 4,538 B | — | tracked | the only c2 file named by INDEX row 2 |

## 2. Unpinned state

Checking `phase5-results/source-snapshot-final-s24/manifest.json` for each record:

- `c2-byte-parity-final-s24.txt`: **NOT in the manifest** (unpinned).
- `c2-byte-parity-s24.txt`: present.
- `c2-byte_parity-ubuntu.txt`: present.
- (`c16-divergence-review.md`: present, as a comparison case.)

The final file's evidence header is timestamped 2026-12-17T07:52:13Z, while the snapshot was frozen at 07:51:12Z (`p5-final-s24-20261217T075112Z`). It was written after the freeze, so the snapshot cannot pin it. Its integrity therefore rests on git (tracked, committed) only, not on the manifest identity digest. It does self-record the snapshot id and `manifest.sha256 matches: True`, but that is a claim inside the file, not a manifest entry.

## 3. INDEX discrepancy

`phase5-results/INDEX.md:12` (criterion 2) says: `c2-byte_parity-{ubuntu,macos}.txt` + `ci/<run-id>/byte_parity-{os}.log`, **PRESENT (ubuntu)**, macOS PENDING. It does **not** name either `c2-byte-parity-s24.txt` or `c2-byte-parity-final-s24.txt`. Lines 39, 51, 53 repeat "c2: macOS file missing". So the INDEX row describes an older evidence set and disagrees with the final-s24 record that reports PASS.

## 4. Verdict

Confirmed: the final C2 evidence exists and reports PASS, but it is **unpinned** (absent from the final-s24 snapshot manifest, written 61 s after the freeze) and only git anchors it. INDEX criterion-2 row is stale relative to it: it cites different files and still says macOS is pending.
