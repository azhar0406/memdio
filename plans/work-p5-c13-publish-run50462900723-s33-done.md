# P5 C13 — quarantine invalid + publish verified run 50462900723 (s33): DONE

**Task:** `plans/work-p5-c13-publish-run50462900723-s33.md` (executed exactly).
**Decision:** `decisions.md` vote `v1797668103` closed A (preserve invalid evidence in audited quarantine, publish fresh valid run 50462900723 fail-closed at final paths, no overwriting of invalid bytes).

## 1. Pre-publish validation (fail-closed)
- Staging `phase5-results/ci/.staging-50462900723/` re-verified (independent scripts, not trusting stored booleans):
  - `verify_artifactids.py`: VERDICT artifact-id/fresh-selection **PASS** (all 16 archive URLs use GITHUB artifact id; none use a job id; fresh runs re-fetch confirms newest Parity run == 50462900723).
  - `verify_disk.py`: **20/20 PASS**, 0 FAIL (requests recompute, matrix-jobs exact-bytes sha bf49d604..., 16 cells, step contract, junit clean, logs, 69 extracted files, secret scan clean).
  - `checks/acceptance.json`: **18/18 gates PASS, 0 FAIL** (stageA 10, stageB 8, integrity, secret_scan all true).

## 2. Quarantine of prior invalid evidence (bytes preserved, atomic renames)
- `mv phase5-results/ci/50458577521 -> phase5-results/withdrawn-invalid-50458577521/ci-50458577521/` (171 files, 2,844,491 bytes)
- `mv phase5-results/c13-parity-ci-run.json -> .../withdrawn-invalid-50458577521/old-c13-parity-ci-run.json`
- `mv phase5-results/c13-parity-ci-run.txt -> .../withdrawn-invalid-50458577521/old-c13-parity-ci-run.txt`
- Wrote `.../withdrawn-invalid-50458577521/QUARANTINE-RECORD.json` (reason: manifest URLs used job id not artifact id + missing probe/budget/acceptance + concurrent capture; vote id v1797668103).
- Integrity: **after-move sha256 == before-move sha256 for all 171 files** (no bytes edited/deleted). Old JSON/TXT still parse.
- Recorded SHA-256 preserved: `c13-parity-ci-run.json`=3a7cff0b...3b7b0; `ci/50458577521/requests.jsonl`=a6e6dcdb...1d14; `matrix-jobs.json`=e1e87437...9c3024 (NOTE: old JSON's own audit field had this truncated to 56 hex chars — recorded as another old-capture defect).

## 3. Built primary JSON + `.txt` sidecar from staged data (temp first, validated)
- `phase5-results/.publish-tmp/` -> validated -> moved to final.
- New `c13-parity-ci-run.json` (33,714 B) fields per recipe §5–7/task: criterion, workflow_name/path, selected, run_tuple_binding, matrix (16 cells w/ artifact-id URLs, root_junit, extracted_files), artifacts (16 junit / 0 failure / 7-day), audit (matrix-jobs/workflow/runs/requests/inventory sha256 recomputed from disk), metadata (endpoints, captured_utc, host/python, transport, credential, outputs, steps), notes (7-day + 90-day gap + red-leg), generated_utc.
- New `.txt` (4,551 B): human-readable sidecar mirroring prior layout, corrected to run 50462900723, plus a Provenance/verification block (artifact-id URLs, probe/budget/acceptance PASS, SHA-256 audit refs, secret-scan clean). All 16 per-cell log names verified present in `job-logs/`.
- Both parse/clean; secret scan: 0 token/secret values, 0 `Authorization: Bearer` lines.

## 4. Atomic publication (all predicates passed)
- Pre-check: final paths `c13-parity-ci-run.json`, `c13-parity-ci-run.txt`, `ci/50462900723/` absent.
- `mv phase5-results/ci/.staging-50462900723 -> phase5-results/ci/50462900723/`
- `mv .publish-tmp/c13-parity-ci-run.json -> phase5-results/c13-parity-ci-run.json`
- `mv .publish-tmp/c13-parity-ci-run.txt -> phase5-results/c13-parity-ci-run.txt`
- Removed empty `.publish-tmp`.

## 5. Post-publish sanity (all PASS)
- matrix-jobs/workflow/runs/requests/inventory **sha256 recompute from final paths == JSON audit values**.
- Every audit path in the JSON **exists on disk** under `phase5-results/ci/50462900723/`.
- `job-logs`=16, `artifacts`=16 (cells), `_archives`=16, matrix cells=16.
- selected run_id=50462900723; head_sha==full_sha==161747cc944f5c0fe5433ec53ba77c6623f98fac (approved record).
- Secret scan of final JSON/TXT **and entire run dir**: 0 token/secret values, 0 `Authorization: Bearer`.
- Old invalid evidence no longer at original top-level paths; preserved under quarantine.

## Publication commands (verbatim)
    mv phase5-results/ci/50458577521 phase5-results/withdrawn-invalid-50458577521/ci-50458577521
    mv phase5-results/c13-parity-ci-run.json phase5-results/withdrawn-invalid-50458577521/old-c13-parity-ci-run.json
    mv phase5-results/c13-parity-ci-run.txt phase5-results/withdrawn-invalid-50458577521/old-c13-parity-ci-run.txt
    mv phase5-results/ci/.staging-50462900723 phase5-results/ci/50462900723
    mv phase5-results/.publish-tmp/c13-parity-ci-run.json phase5-results/c13-parity-ci-run.json
    mv phase5-results/.publish-tmp/c13-parity-ci-run.txt phase5-results/c13-parity-ci-run.txt

## Key hashes (final)
- matrix-jobs.json = bf49d604d1c30b5e5c54b762f2a2b12ec7138def1ac87dd70d646b9e58603f15
- workflow-at-sha-parity.yml = 1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb
- runs.body = 32e9ffd5c0edc209ea35022e3b3cffdda5498e9733eb02b6a8d0770d4684ea75
- requests.jsonl = 6d67a0ff872a9d72773ce625569b65635d73f0a79921527b1873820632bfa7bd
- artifact-inventory.json = 17af075479ad853e13f5883a94b8763c8d9af6eda93a78f7ed0d8c6bd579bbf8
- final c13-parity-ci-run.json = 33714 B; c13-parity-ci-run.txt = 4551 B

## Boundaries respected
- DB fix files (work-db-lock-fix-s33.md / memdio/): NOT touched (separate task, out of scope here).
- Only the publish-scoped paths were created/moved; prior invalid evidence preserved verbatim in quarantine.
- No GitHub token used or written (this publish used only local staged bytes + renames).

**Result: DONE.** Invalid 50458577521 evidence quarantined intact; valid 50462900723 evidence published atomically at all required final paths; all acceptance/pre-pub/post checks PASS; secret scan clean.
