# Independent verification task — Phase 5 C13 staging capture (run 50462900723, s33)

**Goal:** Independently verify the fresh staged C13 capture before publication, then write `plans/review-c13-parity-ci-run-50462900723-s33.md` with explicit verdict `APPROVED` or `CHANGES_REQUESTED` and exact findings/commands.

**Inputs (read-only; do NOT edit staging, plans, or evidence):**
- `phase5-results/ci/.staging-50462900723/` (fresh staging)
- `plans/work-p5-c13-capture-recipe-s24.md` §§1–8
- `plans/work-p5-c13-capture-acceptance-fix3-s24.md` and `plans/work-p5-c13-capture-acceptance-s24.md`/fix2 where referenced
- `plans/work-p5-c13-stageB-blocked-s33.md` and `plans/review-work-p5-c13-capture-stageB-done-s24.md` (prior defects to ensure are fixed)
- `plans/work-p5-c13-expected-sha-50462900723-s33.md`

**Verify by re-deriving from disk (do not trust stored booleans):**
1. Fresh selection/run tuple: repository `azhar0406/memdio`, workflow `.github/workflows/parity.yml`, branch `phase5-parity`, event push, run `50462900723`, attempt `1`, full SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`, status completed/conclusion success; latest global Parity run; workflow file at SHA matches parity workflow contract; no older fallback.
2. Stage A: exact 16 canonical matrix cells/jobs, unique job ids, 16/16 completed/success, attempt/run/SHA binding, step contract; exact 16 `junit-*` artifacts, unique artifact ids, retention 7 days, none expired; no failure artifacts; complete pages/no truncation.
3. Stage B: representative probe exists and passes; authenticated request budget computed and sufficient; all 16 archive URLs in requests/manifest equal each artifact's exact API `archive_download_url` using **artifact id** (never job id); all 16 archives downloaded/valid ZIP, exact bytes/SHA-256; safe extraction without overwrite; every extracted file size/SHA-256 recorded; each cell has parseable `junit.xml` with tests>0, failures=0, errors=0 and readable nonempty pytest-logs; all 16 raw job logs fetched from raw job-log endpoint, nonempty, correct mapping; no substitution/concatenation.
4. Provenance/audit: `requests.jsonl` covers every request with method/exact URL/UTC/status/headers path/body path/byte count/response SHA-256; headers/body/hash files exist and hashes match disk; response audit zero mismatches; no Stage B timestamps overwritten/inconsistent; pre-publication recheck evidence present; machine-check outputs present and independently re-derived; budget/probe records present.
5. Secret scan: scan all staging evidence for token/credential values and Authorization headers; zero matches; token never recorded.
6. Publication boundary: confirm final paths for run 50462900723 (`phase5-results/ci/50462900723/` + c13 JSON/.txt) are absent or unchanged; staging is complete and ready for quarantine+publish decision (decisions.md vote v1797668103 closed A: quarantine prior invalid evidence preserving bytes, then publish fresh valid run fail-closed). Do not publish.

**Output:** write only `plans/review-c13-parity-ci-run-50462900723-s33.md` with verdict, per-gate findings, commands run, hashes/counts, and any defects. Report done with verdict/path or blocked with exact failing predicate.
