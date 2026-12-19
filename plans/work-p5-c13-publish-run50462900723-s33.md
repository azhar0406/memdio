# Task: quarantine invalid prior C13 publication and publish verified run 50462900723

**Owner:** single developer; do not touch DB fix files. **Decision:** `decisions.md` vote `v1797668103` closed **A**: preserve prior invalid evidence in an audited quarantine path, then publish fresh valid run `50462900723` evidence fail-closed at the required final paths without overwriting invalid bytes.

**Inputs (read-only except staging publication and quarantine):**
- Verified staging: `phase5-results/ci/.staging-50462900723/` (independent reviewer verdict APPROVED: `plans/review-c13-parity-ci-run-50462900723-s33.md`; run `50462900723`, attempt 1, SHA `161747cc944f5c0fe5433ec53ba77c6623f98fac`, 16/16 jobs, 16 artifacts/logs, probe/budget/acceptance PASS, artifact-id archive URLs, secret scan clean).
- Recipe: `plans/work-p5-c13-capture-recipe-s24.md` §§5–7; acceptance fix3 + `plans/review-c13-parity-ci-run-50462900723-s33.md`.
- Existing invalid evidence to quarantine (do not edit/delete bytes): `phase5-results/ci/50458577521/`, `phase5-results/c13-parity-ci-run.json`, `phase5-results/c13-parity-ci-run.txt`.
- Approved expected SHA record: `plans/work-p5-c13-expected-sha-50462900723-s33.md`.

## Steps (fail-closed)
1. **Quarantine prior invalid evidence atomically, preserving bytes:**
   - Compute and record SHA-256 + byte sizes of old `phase5-results/ci/50458577521/` (manifest of all files) and old final JSON/TXT before moving.
   - Create unique quarantine directory `phase5-results/withdrawn-invalid-50458577521/`; atomically rename old run dir to `phase5-results/withdrawn-invalid-50458577521/ci-50458577521/` and atomically rename both old final files into that quarantine directory (e.g. `old-c13-parity-ci-run.json`, `old-c13-parity-ci-run.txt`). Do not delete or overwrite any old bytes.
   - Write `phase5-results/withdrawn-invalid-50458577521/QUARANTINE-RECORD.json` with old/new paths, before/after SHA-256/bytes, reason (manifest archive URLs used job id; missing probe/budget/acceptance; concurrent capture), and decision vote id.
   - Verify all old hashes match before and after; final paths `phase5-results/ci/50458577521/`, `phase5-results/c13-parity-ci-run.json`, `phase5-results/c13-parity-ci-run.txt` are now absent; verify run 50462900723 final path is absent.
2. **Complete and re-validate staging (`phase5-results/ci/.staging-50462900723/`):**
   - Re-run all §6/fix3 acceptance checks on staged bytes; ensure pre-publication recheck record is present and records final-path absence, selection/run tuple, 16 jobs/16 archives/16 logs, artifact-id URLs, JUnit/pytest validation, hash audit zero mismatches, secret scan clean (no token/Authorization values).
   - Build the primary JSON and human-readable `.txt` sidecar per recipe §§5–7 using verified staged data (schema/metadata: repository, run id/attempt, 40-hex SHA, branch/event, workflow path, UTC capture, host/tools, command provenance, request manifest/response hashes, artifact/log inventory, retention 7-day note, 90-day evidence-policy gap note, acceptance gates, approved expected SHA). Write them to temporary files first, validate JSON parses and cross-checks against staging, then ensure they are ready for atomic replace. Do not finalize until all checks pass.
3. **Atomic publication (only if every predicate passes):**
   - Recheck final paths (`phase5-results/ci/50462900723/`, c13 JSON/TXT) are absent.
   - Atomically rename staging to `phase5-results/ci/50462900723/` (same filesystem; no merge/overwrite).
   - Atomically replace temp JSON/TXT into final `phase5-results/c13-parity-ci-run.json` and `.txt` only after temp files are flushed/validated; never leave final-looking JSON pointing to missing raw evidence.
   - If any predicate fails: keep staging/quarantine state fail-closed, do not publish partial evidence, report blocked with exact predicate.
4. **Post-publish sanity check:** verify final JSON/.txt and run dir exist, hashes match manifests, 16 job logs + 16 artifacts present, secret scan clean; record publication commands/hashes in a short note (e.g. `plans/work-p5-c13-publish-run50462900723-s33.md`).

**Credential:** no GitHub token needed for this publish task; never write token values.
**Acceptance:** old invalid capture preserved intact in quarantine with hash record; fresh run 50462900723 evidence published atomically at final paths; all acceptance checks/pre-publication recheck PASS; secret scan clean. Report done with paths, hashes, checks, or blocked with exact predicate.
