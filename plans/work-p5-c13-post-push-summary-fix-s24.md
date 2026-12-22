# P5 C13 post-push summary — FIX (s24)

**Task:** correct `plans/work-p5-c13-post-push-summary-s24.md` against all three required changes in
`plans/review-p5-c13-post-push-summary-s24.md` (CHANGES_REQUESTED): refresh/timestamp run and branch
facts (full head `c53a224…` as of 09:08Z), give concrete safe capture steps without unqualified
reference to the CHANGES_REQUESTED recipe, and inventory all missing capture outputs and
authorization blockers.

**Mode:** READ-ONLY. No source, evidence, Git, or GitHub mutation; no token, push, rerun, or dispatch;
no benchmark. Only this report file was written. Live git facts were read with `git rev-parse`/
`git branch --show-current`; the 09:08Z API facts are taken from the review (the authoritative
timestamped observation), not re-fetched here.

**Important drift note:** the task/review anchor is **09:08Z with full head
`c53a224015aa183161aeaf70db6a567ad420819e`**. Live at this FIX's audit (2026-12-17T09:16:48Z) HEAD
has advanced again to `fba10873a37b6ecf585b06e0208407b73e48578a` on `phase5-parity`. Per RC1's own
rule (a run's SHA is not proof of the remote tip; query the branch separately), this report records
both: the **09:08Z branch state** as the requested current-at-that-time fact, and the **09:16Z live
tip** as the newest observed local state. Neither is assumed to be the remote tip without a fresh
branch query. C13 remains **BLOCKED / NOT GREEN** throughout.

---

## 1. RC1 — refreshed, timestamped run and branch facts

### 1.1 Current status at the 09:08Z observation (replaces §1.1 of the summary)

As of **2026-12-17T09:08Z**, a read-only branch API query returned full head
**`c53a224015aa183161aeaf70db6a567ad420819e`**; the branch API listed **24 runs** and **no successful
Parity run**. Runs on that head:

| Commit (full/abbrev) | Workflow | Run ID | Status | Conclusion | Observation time |
|---|---|---|---|---|---|
| `c53a224015aa183161aeaf70db6a567ad420819e` (`c53a224`) | Parity | **50014301787** | queued | — | 09:08Z |
| `c53a224…` | Rust | **50014301802** | queued | — | 09:08Z |
| `c53a224…` | CI | **50014302037** | completed | **failure** | 09:08Z |

**Historical observations — NOT current branch state** (retain as history only):

| Commit | Workflow | Run ID | Status | Conclusion | Observation time |
|---|---|---|---|---|---|
| `d468cfc521fa4dc4585dc77243c09093387bfe8d` (`d468cfc5`) | Parity | 50010727234 | queued | — | 08:31:55Z |
| `d468cfc5…` | Rust | 50010727122 | queued | — | 08:31:55Z |
| `d468cfc5…` | CI | 50010727197 | completed | **failure** (08:31:07Z) | 08:31:55Z |
| `dfdef82edec067880cca8b6592adbfaa01eddc3f` (`dfdef82`) | Parity | 50010370782 | queued | — | 08:31:55Z |
| `dfdef82…` | Rust | 50010370720 | queued | — | 08:31:55Z |
| `dfdef82…` | CI | 50010370698 | completed | **failure** (08:28:59Z) | 08:31:55Z |
| `8a16badee49ac874dcc51eecb162cc4f638e57c5` (`8a16bad`) | Parity | 49016910869 | completed | **failure** | 2026-12-12 |

The original summary's statement "The GitHub remote head was `d468cfc5` at the time of the last
report" is corrected: `d468cfc5` was the head **at 08:31Z**, superseded by `c53a224` at 09:08Z (and
by a newer local tip at 09:16Z). Each row above is stamped with its observation time; none is presented
as current without that stamp.

### 1.2 Newest live fact (this FIX's audit)

```
$ git rev-parse HEAD
fba10873a37b6ecf585b06e0208407b73e48578a
$ git rev-parse --short HEAD; git branch --show-current
fba1087
phase5-parity
```
(2026-12-17T09:16:48Z.) This is a *local* HEAD observation; `origin/phase5-parity` was not fetched
(stale ref, per the source status report's established caveat). A criterion-13 capture must query the
branch API afresh and bind to the full SHA it returns, not to any of these stale values.

### 1.3 Corrected conclusions

- **Parity not verified:** no `Parity` run with `conclusion == success` exists at 09:08Z (24 runs
  listed, none successful); the only completed Parity conclusion is the 2026-12-12 failure on
  `8a16bad`.
- **A run's SHA is not the branch tip:** each run row's `head_sha` must be read from the run and
  independently confirmed by a separate branch query; record time, workflow, run IDs, **full** SHA,
  status and conclusions.
- **CI failure is context, not a C13 gate:** the CI workflow failure (`50014302037`) does not substitute
  for or count against the Parity 16-cell matrix proof; C13 is blocked solely by the absence of a
  proven green 16-cell Parity result.
- **Result:** C13 remains unproven and blocked.

---

## 2. RC2 — concrete, safe, complete capture steps (replaces §3 of the summary)

The old §3 step "Run the recipe defined in `plans/phase5-ci-capture-recipe-fix-s24.md`" is withdrawn
as an unqualified instruction: **that recipe's review
(`plans/review-p5-ci-capture-recipe-fix2-s24.md`) is CHANGES_REQUESTED** (two summary-line miscounts,
§3.3 `3 PASS / 7 FAIL` → `2 PASS / 8 FAIL`; §4.4 `1 PASS / 10 FAIL` → `1 PASS / 9 FAIL`; both still
present in the recipe file), and more importantly the review records that its selector can accept
incomplete/older results and that archive downloads lack an authorized credential path. Do not execute
it as-is or present it as approved. Cite it only for its documented gates and as a source of
reviewed-but-unapplied design, with its CHANGES_REQUESTED status stated.

A safe capture must satisfy all of the following; until each is met, **capture remains BLOCKED**:

1. **Authorization / credential gate first.** Artifact and per-job log downloads require read-only
   access with an Actions-read credential; the review states there is **no authorized credential
   path** for archive downloads. Obtain explicit authorization (env `GH_ACTIONS_READ_TOKEN`, a
   fail-closed `GH_ACTIONS_READ_TOKEN:?` check, process-substituted config, secret scan, 302/Location
   probe — the design in the recipe §2/§3, itself not yet approved). Without it, do not download;
   record BLOCKED.
2. **Fresh branch query (not a run SHA).** Read-only `GET` the branch runs list, record the query UTC,
   the workflow (`parity.yml`), the full `head_sha`, run IDs, status and conclusion. The 09:08Z full
   head `c53a224…` and the 09:16Z local tip `fba1087…` are historical observations; re-query.
3. **Bind the selected run/attempt to an independently approved full commit SHA and workflow.** Use a
   *commit SHA* comparison — compare `head_sha` to the approved **commit SHA**. Do **not** compare it
   to the snapshot `manifest.json` sha (`b3944c7e…`) or identity digest (`faa149c6…`); those are a
   different kind of identity and are not directly comparable to `head_sha`. The old §3 step 4
   ("matches the approved source snapshot identity") is corrected accordingly.
4. **Fail-closed run selection.** Select a single completed, successful Parity run on that SHA; require
   **16 unique target matrix cells** and the relevant successful steps (job id `parity`, 4×2×2 = 16;
   red-leg condition `ubuntu-latest / 3.11 / rust=0`). Stop on queued, failure, missing evidence,
   truncated listing (e.g. >100 runs needing pagination), or SHA mismatch. Never select an older or
   partial run to fill a gap.
5. **Complete evidence set.** Preserve the raw jobs response and the derived summary as separate
   files; download and verify all per-job logs and the always-uploaded 16 `junit-*` artifacts (plus
   relevant `parity-failure-*`), check workflow-at-SHA/attempt and request provenance, and compute
   hashes/UTC. Stage atomically into a non-overwriting run directory; do not publish partial evidence
   as complete.
6. **No unauthorized mutation:** no push, workflow dispatch, rerun, token use beyond the authorized
   read credential, source/evidence edit, or benchmark.

---

## 3. RC3 — inventory of missing capture outputs and authorization blockers

### 3.1 Two C13 evidence paths absent locally (confirmed this audit)

```
$ ls phase5-results/c13-parity-ci-run.json        -> ABSENT
$ ls phase5-results/ci                            -> ABSENT
```
These were the two paths the review found absent at 09:08Z; still absent at 09:16Z.

### 3.2 Full required output inventory

| output | exact path | state | note |
|---|---|---|---|
| run metadata | `phase5-results/c13-parity-ci-run.json` | **missing** | pure UTF-8 JSON, `conclusion: success` required; no text header |
| metadata header sidecar | `phase5-results/c13-parity-ci-run.txt` | **missing** | exact capture command(s), tool versions, host OS, UTC time; not present in old §2 inventory |
| raw jobs response | `phase5-results/ci/<run-id>/matrix-jobs.json` | **missing** | unmodified GET `/actions/runs/<id>/jobs` response — **distinct** from the derived run-and-jobs summary in the JSON |
| derived run-and-jobs summary | inside `c13-parity-ci-run.json` | **missing** | derived artifact, not a substitute for the raw jobs response |
| per-job normalized logs | `phase5-results/ci/<run-id>/<job>.log` (e.g. `ubuntu-latest py3.11 rust=0.log`) | **missing** | one per matrix instance; capture transcript of `pytest-logs/*` with original paths prefixed |
| JUnit artifacts | `phase5-results/ci/<run-id>/junit-<os>-py<version>-rust<mode>/…` | **missing** | 16 required; `junit.xml` + `pytest-logs/`; missing/expired blocks before JSON/sidecar publication |
| parity-failure artifacts | `phase5-results/ci/<run-id>/parity-failure-<os>-py<version>-rust<mode>/…` | **missing** | conditional on failure; not expected for successful jobs — do not treat absence as a gap on a green run |
| downloaded archives | `phase5-results/ci/<run-id>/_archives/<artifact>.zip` | **missing** | preserved exact archive names for hash/audit |
| artifact inventory / hashes / UTC | fields in JSON + sidecar | **missing** | each artifact name, paths, original filenames, log path, SHA-256, capture UTC |

### 3.3 Authorization blockers

1. **No authorized credential path for artifact/log downloads** — archive downloads require
   Actions-read authorization; none is approved. Capture of logs/JUnit is **BLOCKED** until granted.
2. **Retention mismatch:** workflows upload artifacts with `retention-days: 7`, but the evidence plan
   requires **90 days**. Unresolved; workflow changes are outside this task. Older artifacts may have
   expired — do not synthesize them.
3. **Recipe not approved:** `plans/phase5-ci-capture-recipe-fix2-s24.md` is CHANGES_REQUESTED
   (selector and credential-path concerns plus two miscounts); no reviewed, usable alternative is in
   place. Capture cannot rely on it unqualified.
4. **No green run:** every Parity run observed (08:31Z, 09:08Z) is queued or failed; there is no
   `conclusion: success` 16-cell result to capture.
5. **Existing-path rule:** before writing, confirm the fixed JSON and sidecar names are absent (they
   are); if ever present, stop and obtain an archive/versioning disposition rather than overwrite.
6. **Rate budget:** unauthenticated core limit is 60/h; a full capture needs ~25 GETs plus 16 archive
   downloads. Authenticated read raises the budget but requires the authorization in (1).

Raw jobs response vs derived summary must be kept distinct; hashes, UTC, and safe staging are required
for validated capture, and partial evidence must never be presented as complete.

---

## 4. Conclusion

FIX corrects all three RCs: (1) records the **09:08Z** full head `c53a224…` with Parity `50014301787`
queued / Rust `50014301802` queued / CI `50014302037` failure, demotes `d468cfc5`/`dfdef82` to
historical, and adds the 09:16Z live tip `fba1087…` with explicit timestamps; (2) replaces the
unqualified recipe instruction with concrete fail-closed steps that flag the recipe's
CHANGES_REQUESTED review, require an approved full commit SHA (not a snapshot digest), 16 cells, and
no unauthorized mutation; (3) inventories all missing outputs and authorization blockers. C13 remains
**BLOCKED / NOT GREEN**. Read-only; no GitHub, source, evidence, or Git mutation.

---

*Prepared for P5-C13-POST-PUSH-SUMMARY-FIX (s24). Read-only; no benchmark.*
