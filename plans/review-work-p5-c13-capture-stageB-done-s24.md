# Review: P5 C13 Stage B capture completion — CHANGES_REQUESTED

Developer reviewed: `0d211f31`.
Reviewed detail: `plans/work-p5-c13-capture-stageB-done-s24.md`.
Verdict: **CHANGES_REQUESTED**. The downloaded payloads are largely internally consistent, but the published request provenance is wrong and mandatory fail-closed gates lack contemporaneous evidence. The claim that every recipe/FIX3 gate passed is not supported.

## Independent checks that passed

A read-only recomputation found zero payload-data failures across 16 successful canonical jobs, 16 expected artifacts, 16 ZIPs and extracted copies, 69 extracted-file size/hash records, 38 saved response bodies, JUnit leaf/suite counts, four required modules per cell, pytest passed counts, and raw-log mappings. This does not cure the provenance and acceptance-gate failures below.

## Required changes

### RC1 — Correct the request URL/timestamp audit from contemporaneous records

- All 16 archive entries in `phase5-results/ci/50458577521/requests.jsonl` (entries 7–22) and the corresponding entries in `response-sha256.json` use **job IDs** in `/actions/artifacts/<id>/zip`, not the artifact IDs in the selected-run listing's `archive_download_url`. Example: `junit-ubuntu-latest-py3.13-rust0` records job `155692650777`, while `raw/artifacts.body` names artifact `17297991747`; the contemporaneous record at `checks/stageB_results.json:973–982` also has `17297991747`. All 16 entries mismatch.
- All 32 Stage B manifest timestamps were replaced with `2026-12-19T07:54:10Z`. The contemporaneous `checks/stageB_results.json.all_requests` records distinct actual request times (for example `07:48:00Z` at lines 973–982), consistent with the saved HTTP `Date` headers. Preserve those actual per-request UTC timestamps rather than the later manifest-generation time.
- `response-sha256.json` says `generated_utc: 2026-12-19T07:28:50Z`, before the Stage B responses it contains (HTTP dates about `07:47–07:48Z`). Correct the audit-generation metadata.
- Rebuild the manifest/response audit from the contemporaneous `all_requests` records and selected-run artifact listing, preserving exact URLs, redaction, body paths, byte counts and hashes. Independently recompute every hash afterward; do not invent provenance that is not present in those records.

### RC2 — Satisfy and record the probe, budget and pre-publication recheck gates

- `probe/` is empty and the 38-entry manifest has no representative artifact-probe request or probe validation record. Stage B step 1 requires a successful authenticated probe to a disposable staging path before the download loop, including safe redirect, ZIP content type and valid ZIP checks.
- The only saved rate-limit body (`raw/rate_limit.body`) is unauthenticated (`limit: 60`, `remaining: 21`). There is no saved authenticated response supporting the claimed `4981/5000` budget. Preserve the authenticated response bytes/headers/status/hash used for the gate.
- The completion note checks `4981 >= 25+16`, which is the superseded archive-only formula. FIX2 §3.1 requires `N = 34 + S + R`, `remaining >= 25 + N` and `>= 20`, with `R >= 4`, and a second immediately-pre-publication check `remaining >= 25 + R`.
- The manifest contains only 6 Stage A + 16 archive + 16 log requests; it has no required runs/run/attempt-jobs/artifacts pre-publication rechecks. A recheck performed now cannot become a contemporaneous pre-publication gate retroactively. If the required records do not exist, use a fresh fail-closed capture under the recipe rather than asserting this publication passed those gates.

### RC3 — Restore machine-check outputs and complete Stage B metadata

- `checks/stageB_results.json:1233` has `"checks": {}`, and the earlier Stage A acceptance/workflow/secret-scan check files are absent from the published run directory. Write and retain actual independent acceptance results for every recipe §6/FIX3 gate, including selection, workflow/step contract, hashes, budget/expiry, secret scan and independent verification; stored empty objects or prose assertions are not machine-check evidence.
- `environment.json` still describes only the unauthenticated Stage A state, while the primary JSON claims an authenticated Stage B. Preserve the Stage A record and add a separate truthful Stage B environment/capture record with exact commands, tool/transport versions, host and UTC timestamps, credential scope (never the credential), URLs/output paths and budget evidence. Make the JSON and human-readable sidecar consistent with those records.

### RC4 — Reconcile publication/completion claims without clobbering evidence

Do not describe the current capture as `all acceptance gates passed` until RC1–RC3 are satisfied and independently verified. Follow the recipe's no-clobber rule; do not silently overwrite the published run directory/JSON/TXT or fabricate missing pre-publication facts. Update the completion note to match the verified disposition.

## Reviewed-file hashes

- `plans/work-p5-c13-capture-stageB-done-s24.md`: `9d118ac1b3ffd5765cc93bf1f4bd1b700fed112d15299e96928f3b6d330f9b68`
- `phase5-results/c13-parity-ci-run.json`: `3a7cff0b61ac81e3495eb112012f3d39ee2b825566ce7eeb69f90065e0c3b7b0`
- `phase5-results/c13-parity-ci-run.txt`: `23a051302cd22b726cd76096f40392749ec47f7d5c83882ca67dc50b3904409e`

The exact-token secret scan could not be independently rerun because the external credential file was no longer present; no credential value was read or printed by this review. This review limitation does not replace the missing retained secret-scan machine-check output required in RC3.
