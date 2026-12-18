# Review — P5 C7 manifest entries AG (s26)

**Verdict: APPROVED**

## Verified

- The final-s24 manifest contains exactly one matching `c7-optout-leg-s24.txt` path, with recorded size 1,256 bytes, SHA-256 `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, origin `untracked`, and mode `0o644`.
- Both the top-level evidence file and its final-s24 snapshot-tree copy exist and match the manifest size/hash; each has 16 LF-terminated lines. Their Git blobs match each other, and both are tracked and clean. `origin: untracked` is snapshot-time metadata, so it does not conflict with current tracking.
- The report's manifest-entry count and byte-for-byte reproduction claims are accurate. `memdio search` failed because the memory database was locked; review continued. No tests or benchmarks were run.

No required changes. Only this review file was written.
