# Review — P5 C14 hash-fix verification prep (s24)

**Verdict: CHANGES_REQUESTED**

## Required change

1. **Correct the original-ledger placeholder count** (`plans/work-p5-c14-hash-fix-verify-prep-s24.md:27–30,155–160`). The original ledger has **24**, not 23, `[S24_LIVE_HASH]` placeholder lines: lines 25–48 inclusive. Its separate primary-JSON row at line 24 has a truncated hash, making 25 table rows in total. Update the ledger description, the command's expected output and the explanatory text so a reviewer does not treat the correct result of `grep -c` (24) as a failure.

## Verified

- The cited prior review is CHANGES_REQUESTED with the two described requirements. The fix has 24 complete per-fixture rows; all 24 live files independently match the manifest, fix and prep tables, including sizes. The fix contains neither the literal placeholder nor the cited ASCII-truncated digest, and its conclusion is English.
- The evidence JSON is 9,403 bytes with SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`; the separate checklist is 25,880 bytes with SHA-256 `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`. File identity does not establish which bytes were used by the recorded reaggregation.
- The fix's purported equivalent command selects 28 paths, including four literal glob paths that do not exist, as the prep flags. The primary path-plus-hash selection returns 24 unique paths. The fix file is now clean in Git; its previously modified state and HEAD are capture-time observations, not current invariants.

No source, evidence or Git state was modified; no reaggregation or benchmark was run.
