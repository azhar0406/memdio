# Review — P5-C14 fixture census (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c14-fixture-census-s25.md` against live files at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The reported census data and conclusions are accurate: the C14 evidence JSON is 9,403 B with SHA-256 `8828a0f0…defcb`, `overall: PASS`, and enumerates four aggregates plus twenty round docs (24 unique paths); the 24 listed sizes/hashes and 129,532 B total match live files and manifest entries. Each live fixture is byte-identical to its snapshot-tree copy, and both match the manifest. The manifest has 1,542 entries and its recomputed identity digest matches. The old `d424815f…` digest belongs to `memdio-rs/Cargo.lock` (21,749 B), not the C14 evidence JSON. The reported JSON counts (84 under phase4-results, 296 under phase5-results) also match the live tree.

## Required change

1. **Make the reproduction command enforce and reproduce the full claimed verification** (plan §2, lines 31–49). The script currently only prints `MATCH` or `MISMATCH` for live files versus manifest entries; it neither checks the snapshot-tree copies nor exits nonzero when a size/hash mismatch is found. Thus it cannot independently reproduce §3's “snapshot copies … also matched” claim, and a mismatch can still yield a successful command exit. Update the command to check live and snapshot copies against the manifest, assert the 24 expected unique paths (and optionally the stated total bytes), and fail nonzero on any mismatch or missing manifest entry. Keep it read-only. The checked-in census values themselves are correct; this finding is about the reproducibility/exit semantics of the documented command.

## Verified command/evidence details

- The evidence JSON path list contains four aggregate paths and five round paths per fixture; all 24 are unique, exist, and lie under the stated phase4-results machine/workload directories.
- Recomputed all 24 live file sizes and SHA-256 values against the manifest; all matched. Confirmed each corresponding snapshot copy is byte-for-byte identical to live and matches the same manifest row. Total live size is 129,532 B.
- Recomputed the manifest identity digest from the sorted `<path>\t<sha256>\n` entries: `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, equal to the recorded digest.
- The C14 evidence hash and Cargo.lock hash attribution in §4 match live bytes and the cited C12 input-hash records. No schema checks or benchmarks were run.
