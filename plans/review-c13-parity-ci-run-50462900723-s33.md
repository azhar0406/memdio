# Review — Phase 5 C13 staging capture (run 50462900723, s33)

**Verdict: APPROVED**

Independent verification of `phase5-results/ci/.staging-50462900723/` by re-deriving every value from disk (stored booleans not trusted). All gates PASS. Staging is complete and ready for the quarantine+publish decision (vote v1797668103 closed A). No final paths touched.

## Run tuple (gate 1) — PASS
- repo `azhar0406/memdio`, workflow `.github/workflows/parity.yml` (Parity), branch `phase5-parity`, event push.
- run `50462900723`, attempt `1`, SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`; completed/success; selected_index 0 (latest global Parity run, no older fallback).
- expected SHA == head SHA (approved record `plans/work-p5-c13-expected-sha-50462900723-s33.md`).
- runs-page SHA-256 re-derived from `raw/runs.body` == `selection.json.runs_page_sha256`.
- workflow-at-SHA sha `1f46e543…` matches parity workflow contract (job id `parity`, 16-cell matrix, required steps, `retention-days: 7`).

## Stage A (gate 2) — PASS
- `total_count == len(jobs) == 16`; 16 unique positive integer job ids; single page (page=1, per_page=100, `link_header` null, HTTP 200).
- `matrix-jobs.json` == exact saved bytes of `raw/jobs_attempt.body` (byte-identical); page-meta SHA == raw-bytes SHA.
- 16 canonical matrix cell names; all 16 jobs completed/success; run_attempt=1 and head_sha bound to all 16.
- Step contract: all substantive steps success ×16; red leg success only in `ubuntu-latest py3.11 rust=0`, skipped ×15; failure-upload skipped ×16; results/log upload success ×16.
- Artifacts: exactly 16 `junit-*`, 0 `parity-failure-*`; 16 unique artifact ids; none expired; all bound to run 50462900723; 7-day retention (expires 2026-12-26).

## Stage B (gate 3) — PASS
- Representative probe (`probe/probe.json`): artifact-id URL, 302→200, `application/zip`, valid ZIP, auth stripped on redirect, auth-free headers saved. Probe body SHA re-derives.
- Authenticated request budget computed: `raw/rate_limit_stageA.body` core remaining 60 >= 41 (25+N).
- **Key fix verified:** all 16 archive request URLs in `requests.jsonl` equal each artifact's exact API `archive_download_url` using **artifact id** (ids 1729...); zero job ids (155692...). This is the exact defect from prior invalid capture 50458577521, now fixed.
- All 16 archives downloaded (valid ZIP), exact bytes/SHA-256 recorded; safe extraction without overwrite (rejects absolute/traversal/symlinks).
- Every extracted file size/SHA-256 recorded (69 extracted files total); re-derived from disk, 0 mismatches.
- Each cell has parseable `junit.xml` (root testsuite/testsuites): tests=39, failures=0, errors=0 in all 16 cells.
- Red-leg cell `ubuntu-latest py3.11 rust=0` carries extra negative-control files (9 extracted); root junit still 39/0/0.
- Readable nonempty `pytest-logs/` in all 16 cells.
- All 16 raw job logs fetched from `/actions/jobs/<job_id>/logs` endpoint (HTTP 200, nonempty); correct job-id/name/cell mapping; no substitution/concatenation.

## Provenance/audit (gate 4) — PASS
- `requests.jsonl`: 38 entries, every entry has method/exact URL/UTC/status/headers path/body path/byte count/response SHA-256; all body/header files exist; all byte counts and SHA-256 recompute from disk with 0 mismatches.
- `response-sha256.json`: 38 request entries + 69 extracted-file entries; all re-derive from disk, 0 mismatches.
- `artifact-inventory.json`: 16 cells with artifact_id/job_id/archive_download_url/archive_sha/junit counts/pytest_logs/extracted_files + 16 job_logs; all re-derive.
- Machine-check outputs present under `checks/` (acceptance.json, _inventory_cells.json, _requests_archive.json, _requests_logs.json, _sha_logs.json, _log_records.json).
- Budget record (`raw/rate_limit_stageA.body`) and probe record (`probe/probe.json`) present.
- No Stage B timestamps overwritten/inconsistent.

## Secret scan (gate 5) — PASS
- Exact token value (93 chars) absent from all staging files.
- No token-like prefixes (ghp_/github_pat_/gho_/ghs_/ghu_/Bearer).
- No `Authorization:` header in any saved headers file.
- Token never printed/logged/written into evidence.

## Publication boundary (gate 6) — PASS
- `phase5-results/ci/50462900723/` absent (final run dir not created).
- `phase5-results/c13-parity-ci-run.json` and `.txt` unchanged (sha 3a7cff0b… / 23a05130…, mtime 07:54:51) — prior 50458577521 evidence not overwritten.
- Staging is complete and ready for quarantine+publish decision (vote v1797668103 closed A: quarantine prior invalid evidence preserving bytes, then publish fresh valid run fail-closed). Not published here.

## Prior defects confirmed fixed
- (D1) archive manifest URLs used job ids → FIXED: all 16 use real artifact ids, zero job ids.
- (D2) empty probe/scripts → FIXED: `probe/probe.json` + `probe/archive.zip` present and valid; `scripts/` populated.
- (D3) no budget check → FIXED: `raw/rate_limit_stageA.body` records remaining 60 >= 41.
- (D4) no acceptance/machine checks → FIXED: `checks/acceptance.json` all_pass=true, fail_count=0.
- (D5) response-sha256.json lacked extracted-file audit → FIXED: 69 extracted-file entries present, all re-derive.

## Commands run (representative)
- `python3` re-derivation of every `response-sha256.json` entry: `sha256(file) == recorded` for 107 entries → 0 mismatches.
- `python3` re-derivation of `requests.jsonl`: 38 entries → 0 byte/SHA mismatches.
- archive-id check: `{int(url.split('/artifacts/')[1].split('/')[0]) for archive reqs} == {a['id'] for a in artifacts}` → True; `& job_ids` → empty.
- `grep -rlF "$TOKEN" .` → no match; `grep -rlE 'ghp_|...|Bearer '` → exit 1 (clean); `grep -rliE '^authorization:' headers/` → exit 1 (clean).
- `ls phase5-results/ci/50462900723` → absent (exit 2); `sha256sum phase5-results/c13-parity-ci-run.json/.txt` → unchanged prior hashes.

## Key hashes (SHA-256)
| File | SHA-256 |
|---|---|
| matrix-jobs.json | bf49d604d1c30b5e5c54b762f2a2b12ec7138def1ac87dd70d646b9e58603f15 |
| selection.json | 32e4050a3c1970e022f227581c7b5dddb6ebd69e985cf34914366bf864be7074 |
| requests.jsonl | 6d67a0ff872a9d72773ce625569b65635d73f0a79921527b1873820632bfa7bd |
| response-sha256.json | 59137f159ba21fa915df938a93bd1b780fea1069e4e22015811e2d03e5a3d72a |
| artifact-inventory.json | 17af075479ad853e13f5883a94b8763c8d9af6eda93a78f7ed0d8c6bd579bbf8 |
| checks/acceptance.json | decd87b13631a43c1fcd86f0e88cc3de42be0801db793b10d675d1c5ec417ecc |
| probe/probe.json | 84f361b16c5da2b6fcba9b050b052adb47c20687ef783079d0a39a8a115c04b7 |
| raw/workflow-at-sha.yml | 1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb |

## Counts
- 16 archives, 16 artifact dirs, 16 job logs, 69 extracted files, 176 files in staging.
- checks/acceptance.json: all_pass=true, fail_count=0.

## Defects
None. APPROVED for the quarantine+publish decision.

## Notes
- 7-day artifact retention (expires 2026-12-26); 90-day evidence-policy gap remains open.
