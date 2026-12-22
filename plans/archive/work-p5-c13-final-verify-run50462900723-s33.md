# Independent FINAL verification — Phase 5 C13 run 50462900723 (s33)

**Goal:** independently verify the published C13 evidence after quarantine + publication; write `plans/review-c13-parity-ci-run-final-50462900723-s33.md` with explicit verdict `APPROVED` or `CHANGES_REQUESTED` and live re-derived evidence. Read-only: do not edit final evidence, staging, or plans except the review file.

**Inputs:**
- Final evidence: `phase5-results/c13-parity-ci-run.json`, `phase5-results/c13-parity-ci-run.txt`, `phase5-results/ci/50462900723/`
- Quarantine: `phase5-results/withdrawn-invalid-50458577521/` + `QUARANTINE-RECORD.json`
- Publication note: `plans/work-p5-c13-publish-run50462900723-s33-done.md`
- Recipe/acceptance: `plans/work-p5-c13-capture-recipe-s24.md` §§1–8, `plans/work-p5-c13-capture-acceptance-fix3-s24.md`, `plans/work-p5-c13-expected-sha-50462900723-s33.md` (actual file `plans/work-p5-c13-expected-sha-50462900723-s33.md`)
- Prior staging review: `plans/review-c13-parity-ci-run-50462900723-s33.md`
- Closed decision: `decisions.md` vote `v1797668103` (A: quarantine prior invalid evidence preserving bytes, publish fresh valid run fail-closed).

**Re-derive independently from disk (do not trust stored booleans):**
1. Run tuple/selection: repository, workflow `.github/workflows/parity.yml`, branch phase5-parity, event push, run `50462900723`, attempt 1, full SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`, completed/success, latest global Parity run, approved expected SHA; final JSON and `.txt` agree with run dir and selection/workflow-at-SHA.
2. Final run dir: 16 canonical matrix jobs/cells, unique job/artifact ids, 16/16 jobs success, step contract; 16 archives and exact artifact-id archive URLs; all extracted junit.xml parse with tests>0, failures=0, errors=0; pytest-logs nonempty; 16 real raw job logs (nonempty, correct job mapping); artifact/log/response inventory present.
3. Integrity: recompute every manifest/file/archive/extracted hash and byte count from final disk; zero mismatches; response audit entries cross-check; requests.jsonl contains method/exact URL/UTC/status/headers path/body path/bytes/response SHA; all headers auth-free; probe, budget, pre-publication recheck, machine checks and acceptance summary present and PASS; timestamps not overwritten/inconsistent.
4. Secret scan: no token/credential/Authorization values anywhere in final evidence, quarantine, or review inputs; clean.
5. Publication/quarantine: no staging dir remains; final paths exist; old invalid evidence preserved byte-identically in quarantine with before/after hashes and record; final JSON/TXT atomic parse and no missing raw evidence; no overwrite/merge; 7-day retention + 90-day gap noted in JSON/sidecar.
6. Confirm result is complete C13 evidence for run 50462900723 (16/16 jobs, no dropped target) and record commands/hashes/counts in review.

**Output:** write only `plans/review-c13-parity-ci-run-final-50462900723-s33.md`; report done with verdict/path or blocked with exact failing predicate.
