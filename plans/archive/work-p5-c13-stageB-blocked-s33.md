# P5 C13 Stage B s33 — BLOCKED (published evidence fails acceptance)

**Run tuple:** `50458577521` attempt `1` SHA `788ce2c4bcb543b22ade3d06d7262cb0febc92bd`.

## Exact blocking predicates
1. **No-clobber / output collision:** while this task was validating staging,
   a concurrent capture published `phase5-results/ci/50458577521/`,
   `phase5-results/c13-parity-ci-run.json` and `.txt`; the unique staging dir
   `.staging-50458577521/` no longer exists (renamed by that capture). Recipe §7.5
   forbids removing or overwriting published evidence, so this task published nothing.
2. **Response/file integrity + Metadata (FAIL on published evidence):** all 16
   `junit-*` archive request entries in `phase5-results/ci/50458577521/requests.jsonl`
   record an incorrect `url`: they use the matrix **job id** instead of the
   artifact id from the selected-run artifact listing
   `archive_download_url`. Example: `junit-ubuntu-latest-py3.13-rust0.archive`
   has `.../actions/artifacts/155692650777/zip` (job id) but listing says
   `.../actions/artifacts/17297991747/zip`. 16/16 archive URL mismatches.
3. **Missing Stage B fail-closed artifacts/checks in published run dir:** `probe/`
   and `scripts/` are empty (no representative download probe), no pre-Stage-B
   budget check, no `checks/stageA-checks.json`, no acceptance/machine checks or
   independent-verifier result, and `response-sha256.json` has only `requests`
   (no extracted-file audit entries). Recipe §4–§6 require these before publication.

## What did pass on published bytes
- 16 archives, 16 nonempty raw job logs, 16 extracted `junit.xml` (parseable,
  tests=39, 0 failures/errors) + nonempty `pytest-logs/`; request body bytes/hashes
  recompute; secret scan over `phase5-results/` found zero token occurrences.
- Final published file hashes:
  - `phase5-results/c13-parity-ci-run.json` — `3a7cff0b61ac81e3495eb112012f3d39ee2b825566ce7eeb69f90065e0c3b7b0`
  - `phase5-results/c13-parity-ci-run.txt` — `23a051302cd22b726cd76096f40392749ec47f7d5c83882ca67dc50b3904409e`
  - `phase5-results/ci/50458577521/requests.jsonl` — `a6e6dcdb58172c7df8ee475ee236d42fb260b8a14bdb4ef19e4c45dbb5171d14`
