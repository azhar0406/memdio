# P5 C13 — corrected Stage A+B capture (run 50462900723, s33): independent verification DONE

**Owner:** single developer only. Boundaries respected:
- Work confined to fresh `phase5-results/ci/.staging-50462900723/`.
- Published 50458577521 paths NOT touched (byte-identical, verified below).
- No publication performed (separate decision governs quarantine/publication).

## Run tuple / approval
- Repo `azhar0406/memdio`, workflow `.github/workflows/parity.yml` (Parity), branch `phase5-parity`, event `push`.
- Selected run `50462900723`, attempt `1`, full SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`.
- Approved expected SHA record: `plans/work-p5-c13-expected-sha-50462900723-s33.md` (SHA-256 recorded in selection.json).

## Independent re-verification performed (not trusting prior step's own claims)
1. **Fresh API re-fetch** (authenticated): newest relevant Parity run == `50462900723`, completed/success, head_sha `161747cc…`. runs.body sha matches saved (`32e9ffd5…`).
2. **Artifact-id cross-check (defect #2 from blocked-s33 — the critical one):** re-fetched the selected-run artifacts listing fresh; all 16 recorded archive URLs use the authoritative **artifact id** (recorded set == fresh artifact-id set, 16/16); **none** use a job id. Probe used artifact id `17299109229`, hops `[302,200]`, valid ZIP.
3. **Authenticated budget:** `/rate_limit` → `4943/5000` remaining; `/user` → `azhar0406` (token valid, `actions:read` proven by successful artifact/log downloads). `4943 >= 25 + 33` satisfied.
4. **Disk machine checks (re-derived from disk, all PASS):**
   - `requests.jsonl`: all 38 entries recompute (byte count + SHA-256). 16 archive + 16 log entries.
   - `matrix-jobs.json`: exact-body SHA == page-meta (`bf49d604…`); total_count==16; 16 unique ids; exact canonical-name set; all completed/success; run_attempt==1; head_sha expected.
   - Step contract: red-leg `{success:1 in ubuntu/py3.11/rust0, skipped:15}`; `Upload test results and logs` success ×16; `Upload artifacts on failure` skipped ×16.
   - Root `junit.xml` tests>0 / failures=0 / errors=0 in all 16 cells; ≥1 nonempty `pytest-logs/` per cell; `red-leg-junit.xml` present in red cell.
   - 16 nonempty raw `<job>.log` matching job ids.
   - `artifact-inventory.json`: 69 extracted files recompute (size+SHA-256).
   - `response-sha256.json` has `extracted_files` audit (defect #3 NOT present).
   - Secret scan: token value absent, no `gh[pous]_` prefixes, no `Authorization:` header in any saved header file.

## Staging contents (complete)
`requests.jsonl`, `response-sha256.json`, `artifact-inventory.json`, `matrix-jobs.json`, `matrix-jobs.page-meta.json`, `selection.json`, `environment.json`, `workflow-at-sha-parity.yml`, `probe/{archive.zip,probe.json}`, `raw/*` bodies (+`_requests_stageA.json`), `headers/*` (auth-free + `*.chain.json` redirect chains), `checks/` (`acceptance.json` + machine checks), `supplemental/run-jobs-50462900723.json`, `scripts/`, `_archives/` (16), `artifacts/` (16 cells), `job-logs/` (16).

## Boundary integrity — published 50458577521 paths byte-identical (untouched)
- `c13-parity-ci-run.json` = `3a7cff0b61ac81e3495eb112012f3d39ee2b825566ce7eeb69f90065e0c3b7b0`
- `c13-parity-ci-run.txt` = `23a051302cd22b726cd76096f40392749ec47f7d5c83882ca67dc50b3904409e`
- `ci/50458577521/requests.jsonl` = `a6e6dcdb58172c7df8ee475ee236d42fb260b8a14bdb4ef19e4c45dbb5171d14`
(all match blocked-s33 recorded hashes → I did not modify them.)

## Publication
NOT published (per task boundary; quarantine/publication governed separately).

## Policy note
Workflow artifacts are **7-day** retention; the **90-day** evidence-policy gap remains open; no workflow change authorized.

## Result: ALL GATES PASS → DONE.
