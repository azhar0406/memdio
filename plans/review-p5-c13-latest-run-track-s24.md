# Review - P5 C13 latest-run track (s24)

**Verdict: CHANGES_REQUESTED.** The core identifiers are consistent with the independently reviewed C13 post-push records, but the command/output table contradicts itself in several cells, and the queries carry no capture timestamp.

## Verified read-only (offline)

- Branch head `c53a224015aa183161aeaf70db6a567ad420819e` is a real commit (`wip(s24): refill queue...`, 2026-12-17 08:51:30Z); the doc quotes the full SHA correctly.
- Run IDs `50014301787` (Parity, queued), `50014301802` (Rust, queued), `50014302037` (CI, completed failure) and the 08:51:36Z created times agree with `plans/work-p5-c13-post-push-summary-fix-s24.md:34-36` (captured 09:08Z) - plausible and mutually consistent (commit +6 s).
- Rate-limit note (60/min, ~20-25 calls) is plausible but records no `x-ratelimit-*` headers; it is an assertion, not evidence.

## Required changes

1. **Fix the job-ID attributions** (`:29,30,45,47,48,64,68`). Job IDs are unique, yet `154171446982` appears under Parity (table), Rust (table) and twice in the Rust detail - and is described once as "completed" and once as "cargo test (Python 3.12)". Likewise `154171448814` is described as both "build wheel macos-latest Python 3.14" (`:47`) and "ubuntu-latest py3.12 rust=0" (`:48`). Re-query each run's `/jobs` endpoint and attribute every ID to exactly one run and one job name.
2. **Make the status/conclusion cells consistent with the jobs and artifacts** (`:29,30`). The Parity run has `status=queued`, `conclusion=null`, yet the table says "Jobs Completed? Yes (multiple completed)" and lists 8 artifacts; the Rust run says "12 jobs ... all completed" while its own detail lists `154171447480 queued` (`:68`). Either the runs are not queued (the status field is stale) or the per-job fields are - report the field each figure came from.
3. **Remove the placeholder artifact ID** (`:29`). `170970?? (see below)` is not an ID and "see below" names no artifact list; give the real IDs or say the list is partial.
4. **Correct the table footer** (`:32`). "Only the first five rows shown; the API returned 30 runs total" sits under a 3-row table; either show five rows or state the real shown/total counts.
5. **Record a capture timestamp and the rate-limit evidence** (`:1-2`, rate-limit note). The document has no query time (only the 09:36Z file mtime); state when the API was called and which commit was actually the branch tip then - the branch has since advanced (`c53a224` is 4+ commits behind HEAD), and a run's SHA is not proof of the branch tip (as the prior C13 review stressed). Include the `x-ratelimit-remaining` value at each call if the rate-limit claim is to be kept.

## Note

These API values cannot be re-verified from this sandbox (network access denied), so the review checks internal consistency and cross-document agreement only. The queued runs have since finished; a fresh query is needed to state their conclusions.
