# Review — P5 C14 hash cross-check fix (s24)

**Verdict: CHANGES_REQUESTED**

## Required change

1. **Correct or remove the purported equivalent digest command** (`plans/work-p5-c14-hash-crosscheck-fix-s24.md:92–103`). Its path-only regex selects 28 manifest entries, not the 24 hashed rows: it also selects four literal `r*.json` patterns from the invocation table. Running it produces the 24 hashes plus four `No such file or directory` errors and exits 123. Select the same path-and-full-hash rows as the primary comparison, or remove the misleading alternative; make any replacement fail on missing paths and selection errors. Preserve the valid primary comparison and its 24 per-path results.

## Verified

- The primary manifest comparison selects 24 distinct files; independent SHA-256 and size checks reproduce every manifest and ledger row, with 24 matches and no missing files or discrepancies at review time. There are four aggregate files and 20 round documents. The previous ledger contains 24 placeholders, all replaced in this fix.
- The evidence JSON is 9,403 bytes, SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`. The separate 25,880-byte rerun checklist hashes to `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`; differing hashes of different files are not a mismatch.
- The JSON records four fixtures, each with five round documents, seven checks and a PASS reaggregation verdict with an empty diff. These hash checks establish file identity and manifest agreement, not that the recorded reaggregation ran on the current bytes. The English conclusion retains this limitation.

No source, evidence or Git state was modified; no reaggregation or benchmark was run.
