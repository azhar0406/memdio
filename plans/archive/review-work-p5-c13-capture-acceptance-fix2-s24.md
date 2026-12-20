# Review — P5 C13 capture-acceptance fix2 (s24)

**Verdict: CHANGES_REQUESTED.** The revision addresses the central raw-jobs lineage, checkout/workflow gates, and budget/JUnit ambiguities, but two material fail-closed/security defects remain.

## Required changes

1. **Correct the RC1 cardinality predicate** (`plans/work-p5-c13-capture-acceptance-fix2-s24.md:32–34`). The stated stop condition `total_count != len(jobs) != 16` is a chained comparison; it does not reject a consistent 15-job response (`15 != 15` is false). Require explicitly `total_count == len(jobs) == 16`, 16 unique job IDs, and a single complete raw page; stop on every other cardinality or pagination state. Keep the attempt-specific raw page as the sole authoritative `matrix-jobs.json` as specified.

2. **Remove cross-origin credential forwarding** (`:66–74`). The requirement says the Actions credential is attached only to the original `api.github.com` request and never forwarded to a different origin, but then permits the `Authorization` header to be re-sent to any allowlisted GitHub origin. Those statements conflict and the latter weakens the governing review's explicit security requirement. Never re-send the Actions credential/Authorization header on any cross-origin redirect, including allowlisted GitHub destinations; follow only trusted HTTPS redirects without credentials, preserve signed-URL redaction, and fail closed if a protected request cannot complete safely.

## Verified

The fix explicitly supersedes the earlier run-level jobs source, chooses the attempt-specific endpoint, binds its exact un-re-serialized page bytes and page metadata, demotes `/jobs` to supplemental, and blocks pagination/truncation. It defines checkout expectations and per-cell mandatory-step outcomes, and supplies explicit request-budget and testcase-based JUnit rules. These do not resolve the two required changes above.

Review was read-only; no source or evidence changes, credential use, CI dispatch, Git mutation, tests, builds, or benchmarks were performed. Only this review detail was written.
