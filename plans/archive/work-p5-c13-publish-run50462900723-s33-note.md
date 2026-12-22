# C13 publish note (run 50462900723, s33)

**Decision:** vote `v1797668103` closed **A** (quarantine prior invalid evidence preserving bytes, then publish fresh valid run fail-closed).

## Quarantine (preserved intact)
- `phase5-results/withdrawn-invalid-50458577521/`
  - `ci-50458577521/` (171 files, old run dir)
  - `old-c13-parity-ci-run.json` (sha 3a7cff0b61ac81e3495eb112012f3d39ee2b825566ce7eeb69f90065e0c3b7b0)
  - `old-c13-parity-ci-run.txt`  (sha 23a051302cd22b726cd76096f40392749ec47f7d5c83882ca67dc50b3904409e)
  - `QUARANTINE-RECORD.json` (before/after hashes; bytes preserved verbatim)
- Verified: after-move hashes equal before-move for spot-checked files; 171 files preserved; final old paths absent.

## Published fresh evidence (run 50462900723)
- Run dir: `phase5-results/ci/50462900723/` (176 files: 16 archives, 16 artifact dirs, 16 job logs)
- Primary JSON: `phase5-results/c13-parity-ci-run.json` sha `bbd9e1541eb75827ccf4e83a888e1e6d9e02015ea49288d2b8448a817d5a5a12`
- Sidecar TXT: `phase5-results/c13-parity-ci-run.txt`  sha `f8e5bcfe3bcfb76ff355a2f624054dc73b81479deadb33ac34a523d7efb214d8`
- Run tuple: run_id 50462900723, attempt 1, SHA 161747cc944f5c0fe5433ec53ba77c6623f98fac, branch phase5-parity.
- Published bytes byte-identical to independently-APPROVED staging (matrix-jobs.json bf49d604…, requests.jsonl 6d67a0ff…, response-sha256.json 59137f15…, artifact-inventory.json 17af0754… all MATCH).

## Post-publish sanity
- response-sha256.json: 107 entries, 0 mismatches. requests.jsonl: 38 entries, 0 mismatches.
- Archive manifest URLs use artifact ids (== artifact listing ids), 0 job ids.
- Secret scan: token absent; no token-like prefixes. Clean.

## Note
- A concurrent process completed the atomic rename/temp-replace between this task's start and its post-check; verified end state is correct rather than double-publishing. `.publish-tmp/` consumed.
- 7-day artifact retention (expires 2026-12-26); 90-day evidence-policy gap remains open.
