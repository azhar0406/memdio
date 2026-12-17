# Review — Phase 5 C13 status fix, session 24

**Verdict: CHANGES_REQUESTED.** The blocked disposition and captured historical facts are correct, but the supplied capture recipe is not fail-closed or reliably rerunnable as claimed.

## Required changes

1. **Make the capture/inspection transcript fail closed and internally consistent** (`plans/work-p5-c13-status-fix-s24.md:80–132,170–175`). The `if jq -e 'has("message")' ...` guard treats invalid JSON or a jq type error as if no API error were present. Validate response JSON/object schemas explicitly and stop on parse/type errors, missing or incomplete run/job fields, truncated pages, or mismatched run ID/head. The run-list URLs select the latest run but job URLs are hardcoded to old IDs, so after a new run the script silently pairs different runs; derive job URLs from each fetched run and check identity before drawing conclusions. Make inspection honor `$OUT`, create a unique non-clobber capture directory, and assert all conditions rather than merely printing counts. Preserve raw captured responses or their durable accessible location alongside hashes; a hash alone cannot reproduce tables once the response has been deleted. The promotion procedure must select and validate a specified matching successful run with 16 distinct expected cells, rather than reuse the hardcoded historical run.
2. **Correct the scope of Rust workflow validation** (`:59–61`). `rust.yml` runs more than cargo tests and wheel builds (including formatting and other Rust-job steps). Say that its success does not establish the separate parity matrix or validate the local tree, without inaccurately narrowing its actual contents.

## Verified

All nine retained `/tmp/opencode/p5c13fix` response sizes and SHA-256 values match the report. Their jobs confirm 16 parity failures at Golden vector check, three CI Ruff failures and 12 Rust successes. Fresh unauthenticated branch/parity reads still show failed run `49016910869` on remote `8a16bade…`; both required C13 evidence locations remain absent. The reported `memdio decode` CRC mismatch reproduced; memory was not used as evidence. No source edits, Git mutations or benchmarks were performed.
