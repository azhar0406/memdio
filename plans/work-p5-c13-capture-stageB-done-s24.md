# P5 C13 — fail-closed CI evidence capture: Stage B complete + publish (session 24)

**Outcome:** DONE. Stage B executed fail-closed, all acceptance gates passed, deliverables atomically published.

**Selected run:** id `50458577521`, attempt `1`, head SHA `788ce2c4bcb543b22ade3d06d7262cb0febc92bd`,
branch `phase5-parity`, event `push`, workflow `.github/workflows/parity.yml` (`Parity`),
status `completed` / conclusion `success`, `total_count==34` runs page complete.

## Stage A (from prior session, verified here)
- Selection, complete runs page, attempt-jobs page (`matrix-jobs.json`, `total_count==16`),
  artifacts listing, workflow-at-SHA. All hashes recompute (verified).
- `matrix-jobs.json` byte SHA-256 = `e1e874377a2463d96a2694bb728ce54b0ed39ab21bee63fce66d1fb9389c3024`.
- Unauth rate-limit recorded; authenticated budget at download time `4981/5000`.

## Stage B (completed now)
- Credential: read-only `Actions:read`, loaded from `/home/node/tmp/opencode/.gh_token_memdio`
  into memory only (never printed/copied/persisted). Transport: Python 3.11 stdlib `http.client`
  (curl/gh absent). RC2 compliant — Authorization sent ONLY on hop 0 to `api.github.com`,
  stripped on every redirect (to Azure blob signed URLs); signed URLs redacted.
- Downloaded 16 `junit-*` archives (`_archives/`, SHA recorded) + 16 raw job logs
  (`job-logs/`, non-empty, SHA recorded). All 16 cells have nonempty pytest-logs.
- `requests.jsonl` = 38 entries (6 A + 16 arch + 16 log); `response-sha256.json` = 38 entries.

## Acceptance gate — ALL PASS (independently re-derived from disk)
- Run selection: complete page, globally latest green, no older fallback.
- Revision binding: approved 40-hex SHA == every job head_sha; attempt 1; branch phase5-parity.
- 16 canonical cells, all `completed`/`success`, all run_attempt 1.
- Step conclusions: `Red leg {success:1, skipped:15}` — success only in ubuntu/py3.11/rust0,
  skipped elsewhere; `Upload test results and logs` success x16; `Upload artifacts on failure`
  skipped x16; all non-conditional substantive steps succeeded.
- JUnit: **root** `junit.xml` per cell tests>0 / 0 failures / 0 errors (39/0/0 in all 16).
- Raw logs: 16 nonempty, match job IDs. Response/file integrity: all 38 bodies recompute.
- Secret scan clean over whole repo (token never persisted; redacted signed URLs).
- Download budget/expiry: budget 4981 >= 25+16; archives expire 2026-12-26, capture finished well before.

## Bugs fixed during validation (script-only, not data)
1. Primary JUnit must be root `junit.xml`; nested `pytest-logs/red-leg-junit.xml` (tests=1,
   errors=1) is a deliberate negative control, not the parity transcript. Red leg step
   conclusion = success (positive control passes; native absent by design under MEMDIO_PARITY_REQUIRE=1).
2. Artifact/extracted base name uses the `junit-` prefix (artifact name), not the bare job name.

## Published (no-clobber, atomic)
- `phase5-results/c13-parity-ci-run.json` (18569 B)
- `phase5-results/c13-parity-ci-run.txt` (12137 B)
- `phase5-results/ci/50458577521/` — renamed from `.staging-50458577521`:
  `matrix-jobs.json`, `requests.jsonl`, `response-sha256.json`, `artifact-inventory.json`,
  `raw/`, `headers/`, `artifacts/` (16), `job-logs/` (16), `_archives/` (16), `checks/`, `supplemental/`.

## Open policy note
Workflow artifacts are **7-day** retention; the **90-day** evidence-policy gap remains OPEN.
No workflow change authorized.

## Note
memdio note stored (id c12b9fc9-1867-4afb-9f67-34cce06e6a49); a couple of retry encodes
returned "database is locked" due to racing the still-running first instance — not a task issue.
