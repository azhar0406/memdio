# WORK — P5-C13 latest GitHub Actions run status re-check (s26)

**Task:** re-check the latest GitHub Actions Parity/Rust/CI run status, read-only.

**Mode:** READ-ONLY. Only this report file was written inside the workspace. All GitHub access was
via unauthenticated `curl` GET to the public REST API (no token, no credential, no mutation, no
workflow dispatch/re-run). Temporary JSON captures were written under `/tmp/opencode/` only. No
source, plan, decision, evidence or Git change; no benchmark.

**Capture:** 2026-12-17T13:56:07–13:56:54Z UTC (HTTP `date` headers 13:56:22–13:56:23Z) ·
repo `/home/node/work/memdio` · branch `phase5-parity` · local HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**API access note:** the anonymous core rate bucket was exhausted at first contact
(`x-ratelimit-remaining: 0`, `x-ratelimit-reset: 1797515753` = 13:55:53Z). After waiting for the
reset, all fresh calls succeeded (`x-ratelimit-remaining` 59 → 53 across 8 GETs). No authenticated
endpoint was used.

## 1. Branch tip (fresh GET)

`GET /repos/azhar0406/memdio/branches/phase5-parity` → tip
**`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`**, commit time 2026-12-17T10:41:26Z. This still
equals the local HEAD: **no new push** since the branch tip recorded in the prior C13 reports.

## 2. Latest run per workflow (fresh GET, all at HEAD `e1b9066`)

Endpoints: `GET /actions/workflows/{id}/runs?per_page=5`, with IDs from the cached workflow list
(`/tmp/opencode/c13-workflows.json`): Parity `451454227` (`parity.yml`), Rust `448439663`
(`rust.yml`), CI `307448051` (`ci.yml`).

| Workflow | Newest run | Run # | Event / attempt | Workflow status / conclusion | Created → updated | Repo-wide runs |
|---|---|---|---|---|---|---:|
| **Parity** | `50034004995` | 31 | push / 1 | **queued / null** | 10:41:32Z → 10:41:32Z | 31 |
| **Rust** | `50034005302` | 64 | push / 1 | **queued / null** | 10:41:32Z → 10:41:32Z | 64 |
| **CI** | `50034005090` | 109 | push / 1 | **completed / failure** | 10:41:32Z → 10:42:18Z | 109 |

All three newest runs carry `head_branch=phase5-parity`, full `head_sha=e1b9066…`, `run_attempt=1`,
`event=push`, and `html_url` of the form `https://github.com/azhar0406/memdio/actions/runs/<id>`.
The four following runs per workflow (e.g. Parity `50033704164` @`e97064c1`, `50033184282`
@`f206b1b3`) show the same pattern: Parity/Rust queued, CI completed/failure.

**Elapsed-time observation:** the Parity and Rust runs were created at 10:41:32Z and remain
`queued` at ~13:56Z — roughly 3 h 15 m with no change to `updated_at`. This is a snapshot
observation, not a prediction.

## 3. Job-level state for the three HEAD runs

`GET /actions/runs/<id>/jobs?per_page=100`:

| Run | Jobs | Breakdown |
|---|---|---|
| Parity `50034004995` | **16** | **8 × completed/success** (all `ubuntu-latest`, py3.11–3.14, rust 0/1) + **8 × queued/null** (all `macos-latest`: py3.11/rust0, py3.11/rust1, py3.12/rust0, py3.12/rust1, py3.13/rust0, py3.13/rust1, py3.14/rust0, py3.14/rust1) |
| Rust `50034005302` | **12** | **9 × completed/success** (all four `cargo test` py3.11–3.14 + 5 `build wheel (maturin, ubuntu-latest…)` + `build wheel (maturin, macos-latest, Python 3.11)`) + **3 × queued/null** (`build wheel (maturin, macos-latest, Python 3.12/3.13/3.14)`) |
| CI `50034005090` | **3** | **3 × completed/failure** — `test (3.11)`, `test (3.12)`, `test (3.13)`; each failed at the **`Ruff`** step |

The queued set is the macOS half in Parity and the three macOS wheel builds in Rust, consistent
with the macOS-runner backlog noted in `plans/work-p5-c13-blockers-s26.md:51–53`. Job counts 16 /
12 / 3 = **31 unique job IDs**, matching `plans/work-p5-c13-latest-run-track-fix-s24.md`'s
"31 unique job IDs across 3 runs (16/12/3)".

## 4. Comparison with prior findings

The live state **reproduces** `plans/work-p5-c13-blockers-s26.md:43–44,67–69` and
`plans/work-p5-c13-blocker-facts-s26.md:23–24` exactly:

- A2 ("newest `parity.yml` run not green") — **still unmet**: `50034004995` is queued with 8
  macOS jobs unscheduled; repo-wide 31 Parity runs, none with `conclusion=success`.
- A3 (16 unique jobs all completed/success) — **still unmet**: the count is 16 but 8 are queued.
- A7 (artifacts from a green run) — **still unmet**: a queued, unconcluded run exposes no
  `junit-*` capture; the 7-day retention window has not opened.
- C13 CI evidence (4 required records) — **still absent** per `work-p5-c13-evidence-absent-s26.md`
  and `work-p5-c13-ci-evidence-s26.md` (the latter's memdio note failed CRC decode, so this
  re-check relied on the API and the plans, not that note).

**No change in run status since the prior s26 blocker reports.**

## 5. Verdict and limits

At the 2026-12-17T13:56Z snapshot there is **no green Parity run at HEAD `e1b9066`**: the newest
Parity and Rust runs remain queued (macOS jobs unscheduled), and the newest CI run is a completed
failure (Ruff). The C13 capture prerequisites therefore remain unmet. This is a time-scoped
observation of the public API; it does not run any job, fetch logs/artifacts, or assert what a
later query will show.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-ci-runs-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.
