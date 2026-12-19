# Review — Phase 5 C13 FINAL verification (run 50462900723, s33)

**Verdict: APPROVED**

Independent read-only verification of the published C13 evidence after quarantine + publication, by re-deriving every value from disk (stored booleans not trusted). All six gates PASS.

## Gate 1 — Run tuple/selection — PASS
- repo `azhar0406/memdio`, workflow `.github/workflows/parity.yml` (Parity), branch `phase5-parity`, event push.
- run `50462900723`, attempt `1`, SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`; completed/success; selected_index 0 (latest global Parity run, no older fallback).
- expected SHA == head SHA (approved record `plans/work-p5-c13-expected-sha-50462900723-s33.md`).
- runs-page SHA re-derived from `raw/runs.body` == `selection.json.runs_page_sha256`.
- Final JSON (`c13-parity-ci-run.json`) selected.run_id/run_attempt/head_sha and run_tuple_binding.run_id/full_sha/run_attempt agree with run-dir selection.json and workflow-at-SHA.
- TXT sidecar contains `50462900723`, `161747cc`, `phase5-parity`.

## Gate 2 — Final run dir — PASS
- `total_count == len(jobs) == 16`; 16 unique positive integer job ids; single page (page=1, per_page=100, link null, HTTP 200).
- `matrix-jobs.json` byte-identical to `raw/jobs_attempt.body`; page-meta SHA == raw-bytes SHA.
- 16 canonical matrix cells; all 16 jobs completed/success; run_attempt=1 and head_sha bound to all 16.
- Step contract: substantive steps success ×16; red leg success only `ubuntu-latest py3.11 rust=0`, skipped ×15; failure-upload skipped ×16.
- 16 `junit-*` artifacts, 0 `parity-failure-*`; 16 unique artifact ids; none expired; bound to run 50462900723; 7-day retention.
- All 16 archive URLs use real artifact ids (== artifact listing ids), 0 job ids; each URL == artifact's `archive_download_url`.
- All 16 archives valid ZIP; every cell junit.xml parseable 39/0/0; pytest-logs nonempty (69 extracted files).
- 16 raw job logs nonempty, HTTP 200, correct job-id/name/cell mapping; no substitution/concatenation.

## Gate 3 — Integrity — PASS
- `requests.jsonl`: 38 entries; every entry has method/exact URL/UTC/status/headers path/body path/bytes/response SHA; all body/header files exist; 0 byte/SHA mismatches.
- `response-sha256.json`: 38 request entries + 69 extracted entries; all re-derive from disk, 0 mismatches.
- `artifact-inventory.json`: 16 cells + 16 job_logs; archive SHA, junit counts, extracted file sizes/SHA all re-derive.
- Machine checks present under `checks/`; `acceptance.json` all_pass=true, fail_count=0.
- Probe (`probe/probe.json`) and budget (`raw/rate_limit_stageA.body`) present.
- All saved headers auth-free; timestamps consistent.

## Gate 4 — Secret scan — PASS
- Exact token value (93 chars) absent from final evidence, quarantine, and review inputs.
- No token-like prefixes (ghp_/github_pat_/gho_/ghs_/ghu_/Bearer).
- No `Authorization:` header in any saved headers file.

## Gate 5 — Publication/quarantine — PASS
- No staging dir remains (`.staging-50462900723` absent).
- Final paths exist: `phase5-results/ci/50462900723/` (176 files), `phase5-results/c13-parity-ci-run.json`, `phase5-results/c13-parity-ci-run.txt`.
- Old invalid evidence preserved byte-identically in `phase5-results/withdrawn-invalid-50458577521/` (171 files + old JSON/TXT + `QUARANTINE-RECORD.json`); before/after hashes match (old JSON `3a7cff0b…`); vote `v1797668103` A.
- Final JSON parses; outputs reference `phase5-results/ci/50462900723/...`; no missing raw evidence pointers.
- 7-day retention + 90-day gap noted in JSON (`notes.7_day_retention`, `notes.90_day_gap_open`) and TXT.

## Gate 6 — Completeness — PASS
- Complete C13 evidence for run 50462900723: 16/16 jobs, 16 archives, 16 logs, 16 cells, no dropped target.

## Key hashes (SHA-256)
| Item | SHA-256 |
|---|---|
| c13-parity-ci-run.json | bbd9e1541eb75827ccf4e83a888e1e6d9e02015ea49288d2b8448a817d5a5a12 |
| c13-parity-ci-run.txt  | f8e5bcfe3bcfb76ff355a2f624054dc73b81479deadb33ac34a523d7efb214d8 |
| ci/50462900723/matrix-jobs.json | bf49d604d1c30b5e5c54b762f2a2b12ec7138def1ac87dd70d646b9e58603f15 |
| ci/50462900723/requests.jsonl | 6d67a0ff872a9d72773ce625569b65635d73f0a79921527b1873820632bfa7bd |
| ci/50462900723/response-sha256.json | 59137f159ba21fa915df938a93bd1b780fea1069e4e22015811e2d03e5a3d72a |
| ci/50462900723/artifact-inventory.json | 17af075479ad853e13f5883a94b8763c8d9af6eda93a78f7ed0d8c6bd579bbf8 |
| ci/50462900723/checks/acceptance.json | decd87b13631a43c1fcd86f0e88cc3de42be0801db793b10d675d1c5ec417ecc |
| withdrawn-invalid-50458577521/old-c13-parity-ci-run.json | 3a7cff0b61ac81e3495eb112012f3d39ee2b825566ce7eeb69f90065e0c3b7b0 |
| withdrawn-invalid-50458577521/old-c13-parity-ci-run.txt  | 23a051302cd22b726cd76096f40392749ec47f7d5c83882ca67dc50b3904409e |

## Counts
- Final run dir: 176 files (16 archives, 16 artifact dirs, 16 job logs, 69 extracted files).
- requests.jsonl: 38 entries. response-sha256.json: 107 entries.
- Quarantine: 171 files preserved + 2 old finals + QUARANTINE-RECORD.json.

## Defects
None. APPROVED.

## Notes
- 7-day artifact retention (expires 2026-12-26); 90-day evidence-policy gap remains open (not resolved by this capture).
