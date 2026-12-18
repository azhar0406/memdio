# Review — P5 Criterion 5 determinism rerun (s25)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c5-determinism-s25.md` against live files at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`phase5-parity`). The Criterion 5 citation and command are correct. The saved raw output at `/home/node/tmp/opencode/c5-determinism-s25.txt` exactly matches the report's fenced output (792 bytes); it records four passed in 2.41 seconds. Current test source defines the four listed tests; its live SHA-256 matches both cited snapshot copies. The native-required gate raises rather than skips when the extension is missing and the flag is set. The s24 evidence/review citations, current source hashes, and the reported status-snapshot delta (one concurrent untracked plan addition) are supported.

## Required changes

1. **Correct or remove the claim that the warning was also present in the s24 evidence run** (plan §3, line 37). The cited `phase5-results/c5-codec-determinism-s24.txt` contains the complete recorded pytest output, which is only `.... [100%]` and `4 passed in 2.42s`; it does not contain a `pytest_asyncio` warning. The current scratch output has the warning, but the cited s24 record does not support saying it was present in that run window. Either cite separate evidence that captures the prior warning, or state only that the current invocation emitted the warning and it did not fail the test run.

2. **Resolve the read-only/no-write wording conflict** (plan §§4 and 7, lines 4 and 82 versus §5 line 67). The report says “No files were edited by this task other than this report,” while also correctly noting pytest wrote `.pytest_cache/v/cache/nodeids`. Change the broad claim to distinguish project/source/evidence files from pytest's ignored cache (e.g. “No tracked or non-ignored project files were modified; pytest updated its ignored cache”). Keep the task's no-source/evidence/plan-edit statement scoped accordingly.

## Verified command/evidence details

- `plans/phase5-exit-criteria.md:9` defines Criterion 5 as the local-only determinism test command with fresh-process hashes and seed/order goldens. The report's venv invocation is equivalent.
- The raw scratch output is byte-for-byte identical to §3. It reports 4 passed; current `.pytest_cache` node IDs and test source confirm the four listed test names. No fresh test was run during this review.
- Current test source SHA-256 is `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e`; both s24 snapshot copies match. `_parity_native.py` and the locator source are clean/tracked; `.pytest_cache` is ignored by `.gitignore:59`.
- The s24 C5 record reports 4 passed in 2.42 s, exit 0; its complete recorded stdout/stderr contains no deprecation warning. The approved s24 review says its independent rerun passed with cache disabled.
- No benchmarks or Git mutations were performed.
