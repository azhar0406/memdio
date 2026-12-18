# P5-C13-USER-REQUEST-S27 — exact minimal user request to unblock criterion 13

**Capture: 2026-12-18T08:52Z.** Read-only draft: only this file written. **No CI action, no remote call,
no git mutation, no credential read/use.** Sources:
`plans/work-p5-c13-unblock-options-s26.md` (options O1–O6 / sequencing §3–4),
`plans/work-p5-c13-poll-s27.md` (gh availability / authority classes),
`plans/work-p5-c13-matrix-audit-s27.md` (matrix / missing evidence), plus the gate chain they cite
(`work-p5-c13-evidence-acquisition-s26.md` U1–U4 and R1–R4; `phase5-results/INDEX.md:23`).
Live re-check: HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; `command -v gh` → exit 127,
`gh: not found`; `phase5-results/c13-parity-ci-run.json`, `…/c13-parity-ci-run.txt` and
`phase5-results/ci/` are all **absent**; `.github/workflows/parity.yml` declares `workflow_dispatch`.

## 0. Bottom line

Criterion 13 ("CI parity matrix is green for every claimed target", 16 cells) is blocked on **user-only
acts only**: a full-SHA approval, a read-only credential, and arranging/cancelling CI runs. The agent can
only poll (O1); `gh` is not installed and the anonymous API budget cannot support the ~34+ artifact/log
requests. The minimal ask is four items below; the exception (O6) is the fallback, not equivalent to green CI.

## 1. The request — send verbatim to the user

> **Request: unblock Phase 5 criterion 13 (CI parity matrix). Four authorizations/actions needed.**
>
> 1. **Approve the C13 `EXPECTED_HEAD_SHA`** as a full 40-hex SHA in an approved record
>    (`decisions.md`): currently `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. If any new commit lands
>    before execution (including the pending `memdio_rs` fix), approve that new tip instead — never a
>    short SHA, never inferred from the checkout. (Gate A1 / U1.)
> 2. **Authorize and deliver a read-only `Actions: read` credential** scoped to `azhar0406/memdio`
>    only, through the already approved protected mechanism/helper. Do **not** paste the value in chat,
>    a report, an evidence file, a command line or a saved header. Without it the run cannot be
>    evidence-graded (gates A8/A7/A11). (U2 / O3.)
> 3. **Arrange one green Parity run at the approved SHA.** Pick one:
>    (a) `workflow_dispatch` `.github/workflows/parity.yml` on `phase5-parity` at that SHA, **or**
>    (b) cancel the superseded queued runs (the 10:36–10:41 pairs and older) so the newest run at the
>    approved SHA reaches the head of the queue; push a commit only if a new run requires one, then
>    redo item 1. Confirm the run ends with **16/16 jobs completed/success** (Ubuntu + macOS × Python
>    3.11–3.14 × `MEMDIO_USE_RUST` 0/1), attempt/SHA/event consistent, no fallback to an older run.
>    (U3 / O2 / O4; no agent-side remote writes are authorized.)
> 4. **Supply or authorize download of the CI artifacts to the exact paths in §3 below** — either place
>    them there yourself, or grant item 2 and let the worker download/hash them into those paths.
>
> **Fallback only if the macOS backlog cannot clear inside the release window:** record an explicit
> **C13 exception** in `decisions.md` (user ruling) plus a Phase-5 evidence note stating C13 is an
> accepted known gap with the blocker report as evidence. This closes the planning question; it does
> **not** make C13 green. (O6; report-back-before-recording rule at `decisions.md:156`.)

**Not requested:** a new "refresh" push by an agent (adds two more queued runs and worsens the macOS
backlog), re-running non-existent failed jobs, reading `.env`/keys, or any self-authorized remote write.
Registering a self-hosted macOS runner (O5) is a separate, larger infrastructure choice and needs a
recorded ruling on what "macOS" means for the claimed target; it is not part of the minimal ask.

## 2. Why this must be done by the user, not the agent

| Constraint | Live evidence | Consequence |
|---|---|---|
| `gh` unavailable | `gh run list …` → `gh: command not found`, exit **127** (`poll-s27:9–19`); live `command -v gh` also exit 127 | No CLI polling, dispatch, cancel or artifact download via `gh`. |
| No approved credential | A8 UNMET; no `Actions: read` credential on this host (`unblock-options-s26:48`; acquisition U2) | Even when cells pass, artifacts/logs cannot be fetched in evidence grade; cannot do the required one-artifact + one-raw-log safe probes. |
| Anonymous API budget | Shared per-IP, exhausted 0/60 at 13:48:45Z, reset 13:55:53Z → 49/60 at 13:57Z (`unblock-options-s26:9–10,36`) | Stage B needs `remaining ≥ 25 + N` and `≥ 20` with `N = 34 + S + R` (16 archives + 16 job logs + 2 probes + supplemental/rechecks) — structurally insufficient anonymously. |
| Authority | Only O1 (polling) is worker-executable; O2/O3/O4/O5/O6 are user-only (`poll-s27:25–36`; `unblock-options-s26:44–55`) | The user must approve SHA, credential, and any mutating remote act. |

## 3. Required CI artifacts and exact destination paths

All paths are relative to `/home/node/work/memdio`. Final targets are currently **absent**; do not
overwrite, merge or reuse them (acquisition checklist step 0, `:45–48`).

| Artifact / record | Required content | Destination |
|---|---|---|
| **Run metadata (R1)** | Run ID, attempt, full `head_sha` = approved SHA, event `push`, `conclusion=success`, exact 16-job data and artifact bindings; raw validated bytes, not a badge/derived summary | `phase5-results/c13-parity-ci-run.json` |
| **TXT sidecar (R2)** | Exact commands/URLs, output paths, tool versions, host OS, UTC, approved/run SHA, run ID/attempt, request manifest, response/file hashes, retention — **no secrets** | `phase5-results/c13-parity-ci-run.txt` |
| **Jobs endpoint (R3)** | Exact saved bytes of `GET /actions/runs/<RUN_ID>/jobs?per_page=100`: 16 unique canonical jobs, all completed/success, matching attempt/SHA, plus redacted headers and per-page metadata | `phase5-results/ci/<RUN_ID>/matrix-jobs.json` (+ `matrix-jobs.headers`, `matrix-jobs.page-meta.json`) |
| **16 JUnit archives (R4)** | One unexpired `junit-<os>-py<version>-rust<mode>` per cell (16 total), correct run ID/SHA/branch linkage, future `expires_at`; each hashed before extraction, then extracted to its own matching directory; `junit.xml` must be parseable, tests > 0, zero failures/errors, four required modules covered | `phase5-results/ci/<RUN_ID>/` (raw archives + extracted per-cell trees), inventoried in `artifact-inventory.json` |
| **16 raw job logs** | Real response bodies from `GET /actions/jobs/<JOB_ID>/logs`, one per selected job, nonempty and hashed; extracted pytest transcripts do **not** substitute | `phase5-results/ci/<RUN_ID>/` (under the job-log tree) |
| **Workflow at SHA** | `.github/workflows/parity.yml` fetched **at the selected full SHA**; verify 2 OS × 4 Python × 2 Rust matrix, artifact names/paths, `retention-days: 7` | `phase5-results/ci/<RUN_ID>/` |
| **Inventory & manifests** | Every archive/extracted path with size/SHA-256, artifact IDs/names and job IDs/names bound to the selected run; request and hash manifests, redacted response headers | `phase5-results/ci/<RUN_ID>/` |
| **Failure artifacts (conditional)** | `parity-failure-<os>-py<py>-rust<rust>` only if a cell failed; recorded separately as supplemental — a green run should have none | `phase5-results/ci/<RUN_ID>/` if present, listed in the inventory |

The matrix audit adds four consistency checks on this material: 16 successful job conclusions for the
current HEAD, direct run URLs for all cells, `junit.xml`/`pytest-logs` analysis for regressions, and
proof that failure artifacts are empty/non-existent (`matrix-audit-s27:44–51`).

## 4. Shortest path, in order

1. Item 1 (SHA approval) → 2. item 2 (credential) → 3. item 3 (dispatch/cancel at that SHA, wait for
   16/16) → 4. item 4 (download/place artifacts into the paths above) → independent verification and
   no-clobber publication of R1–R4. Item 6/O6 (exception) only if steps 1–4 cannot finish in the
   planning window (`unblock-options-s26:57–67`).
