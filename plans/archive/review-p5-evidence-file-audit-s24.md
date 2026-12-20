# Review — Phase 5 evidence file audit, session 24

**Verdict: CHANGES_REQUESTED.** The audit reports only a two-file subset and incorrectly compares an older snapshot digest with the final snapshot, despite both manifests being available on disk.

## Required changes

1. **Audit the complete defined evidence scope.** Enumerate the applicable `phase5-results/*s24*` / final evidence files with timestamp, exact inclusion/exclusion rules, and an explicit per-file table of command, versions, host/uname, UTC, exit/result, snapshot ID/digest, and missing or inconsistent fields. The current report names only two C1 files, does not provide the claimed full anomaly list, and cannot support “all checked files” as a phase-wide assessment. Separate supporting scripts, checksums and provenance amendments from run evidence rather than treating all filenames as equivalent.
2. **Correct and verify snapshot identities.** `c1-goldens-check-s24.txt` cites the earlier `source-snapshot-s24/manifest.json`, SHA-256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91`; `c1-goldens-check-final-s24.txt` cites `source-snapshot-final-s24/manifest.json`, SHA-256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`. Both files exist and their digests reproduce read-only. Compare each evidence header with its own referenced manifest and identity, not with a different freeze.
3. **Document substantive provenance and header limitations.** A matching cited digest identifies a snapshot but does not prove the live-run inputs matched it; distinguish pre-freeze and final evidence, historic native hash/build provenance and final rebuilt binary, current tree drift, and unavailable or non-contemporaneous fields. Carry the verifier missing-checksum/live-drift caveats and the earlier provenance amendment where relevant. Do not silently infer missing header fields or claim a cross-file metadata audit from two samples.

## Verified

Both manifest hashes reproduce. The final C1/C2/C3 files cite `b3944c7e…`; the earlier C1/C2/C3/C5/C6/C7 s24 records cite `dbaf5a1d…`. The top-level filename sweep found nine s24/final test or verification text files plus supporting amendment/verifier files. No tests, source edits, Git mutations or benchmarks were performed.
