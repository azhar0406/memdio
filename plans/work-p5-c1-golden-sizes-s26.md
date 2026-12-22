# P5-C1-GOLDEN-SIZES-S26 — Sizes of the 3 C1 golden files (read-only)

**Task:** Record, read-only, the byte sizes of the three criterion-1 golden files.
**Mode:** READ-ONLY. Only this file was written. No source, plan, decision, or evidence file
edited; no Git mutation; no network; no cargo/pytest/benchmark run.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## The 3 C1 golden files — live byte sizes

| Golden | Bytes | Notes |
|---|---:|---|
| `tests/parity_vectors/codec_vectors.json` | **2,272,381** | JSON codec vectors |
| `tests/parity_vectors/signals.bin` | **829,440** | binary signal sidecar |
| `memdio-rs/tests/parity_goldens.rs` | **324,897** | generated Rust golden constants |

- Generator context (not one of the 3 goldens): `memdio-rs/tests/gen_parity_goldens.py` =
  **24,047 B**.

## Consistency

These byte sizes match exactly the values recorded in `plans/work-p5-c1-golden-hashes-s26.md`
(the C1 golden-hash verification) and the final snapshot manifest
(`phase5-results/source-snapshot-final-s24/manifest.json`, `files[].size`). No drift.

| Golden | Size here | Size in `work-p5-c1-golden-hashes-s26.md` | Match |
|---|---:|---:|---|
| `codec_vectors.json` | 2,272,381 | 2,272,381 | ✓ |
| `signals.bin` | 829,440 | 829,440 | ✓ |
| `parity_goldens.rs` | 324,897 | 324,897 | ✓ |

*Note: only byte sizes are authoritative for the binary/JSON/Rust goldens (line counts of
`signals.bin` are not meaningful). All three sizes are re-measured live and byte-stable.*