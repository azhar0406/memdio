# P5 C13 job-ID deduplication audit (s24)

**Task:** read `plans/work-p5-c13-latest-run-track-s24.md` (106 lines) and its review
`plans/review-p5-c13-latest-run-track-s24.md` (21 lines, CHANGES_REQUESTED); list every exact job-ID
attribution error and the raw facts available in `plans/work-p5-c13-*` docs to support a correction.

**Mode:** READ-ONLY. No GitHub/API/network call (as instructed), no source, evidence, review, plan, or
Git mutation; only this report was written. All facts re-read from local files at
`2026-12-17T10:05:22Z`. Where a correction needs a live `/jobs` query, it is flagged as such and **not**
performed here. The review itself notes API values cannot be re-verified from this sandbox (network
denied) and checked only internal consistency and cross-document agreement.

---

## 1. Exact job-ID attribution errors

Job IDs are globally unique: each belongs to exactly one run and one job name. The work doc violates
this in the following concrete cells (line numbers from `work-p5-c13-latest-run-track-s24.md`).

### E1 — `154171446982` attributed four times across two runs (the key duplication)
| Cell | Context | Attribution |
|---|---|---|
| `:29` | Parity run `50014301787` table row | "16 jobs (e.g., `154171446982`, `154171448479`, …) – ≥1 completed" |
| `:30` | Rust run `50014301802` table row | "12 jobs (e.g., `154171446982`, `154171447399`, …) – all completed" |
| `:45` | Parity run detail | "`154171446982` – completed" (no job name) |
| `:64` | Rust run detail | "`154171446982` completed cargo test (Python 3.12)" |

One ID cannot be in both the Parity and Rust runs, and cannot carry both "no name" and "cargo test
(Python 3.12)". At least three of these four attributions are wrong. The name "cargo test (Python
3.12)" is the canonical **Rust**-workflow shape (`rust.yml:24`), which points to the Rust run — but that
does not prove it, because the name could itself be mis-assigned. Cannot resolve offline.

### E2 — `154171448814` duplicated inside the Parity detail
- `:47` — "`154171448814` – completed (ubuntu-latest py3.12 rust=0)"
- `:48` — "`154171448814` etc. – many completed cargo/test/build-wheel jobs."

The same ID is reused as a stand-in for "many jobs" at `:48`. That is not a valid one-ID/one-job
attribution; `:48` assigns one ID to an undefined set of jobs.

### E3 — hybrid/impossible job names (ID-to-name mismatch)
- `:46` — `154171448479` is named "build wheel macos-latest Python 3.14 rust=0". This string matches
  **no** canonical workflow job name: Parity cells are `<os> py<py> rust=<rust>` (`parity.yml:29`) with
  no "build wheel"; Rust wheel cells are `build wheel (maturin, <os>, Python <py>)` (`rust.yml:64`)
  with no `rust` parameter. It is a hybrid of the two and cannot exist as written.
- `:48` — "cargo/test/build-wheel jobs" is a mix of Rust-workflow job families shown under the
  **Parity** run; `parity.yml` defines a single `parity` matrix job, not cargo-test or build-wheel jobs.
- `:64` — "cargo test (Python 3.12)" is a Rust-workflow name (`rust.yml:24`), not a Parity name.

### E4 — review's own line citation is slightly off (accuracy note, not a source error)
Review RC1 states `154171448814` is "build wheel macos-latest Python 3.14" at `:47` and
"ubuntu-latest py3.12 rust=0" at `:48`. In the actual doc the "build wheel macos-latest Python 3.14
rust=0" text is at **`:46`** and belongs to **`154171448479`**; `:47` is the `154171448814` /
"ubuntu-latest py3.12 rust=0" line, and `:48` is the `154171448814` "etc." line. The review's
underlying concerns (an `154171448814` duplicate and a hybrid job name) are real, but its exact
ID↔line↔name mapping conflates `:46` and `:47`. A correction should follow the source lines above,
not the review's off-by-one labels.

### Non-job-ID table errors in the same table (RC2–RC4, listed for completeness)
- `:29` — placeholder artifact ID `170970?? (see below)` is not an ID and "see below" names no list.
- `:29` vs `:30` — Parity `status=queued` / `conclusion=null` yet "Jobs Completed? Yes (multiple
  completed)" with 8 artifacts; Rust `status=queued` but table says "12 jobs … all completed" (`:30`,
  `:70`) while `:68` lists `154171447480` as **queued** — internal status contradiction.
- `:32` — footer "Only the first five rows shown; the API returned 30 runs total" under a 3-row table.

---

## 2. Raw facts available in `plans/work-p5-c13-*` docs to support a correction

No archived raw `/jobs` payload exists in any local artifact — a grep for `1541714*` across `plans/`
and `phase5-results/` finds the IDs **only** in the work doc and its review. The following local raw
facts can still constrain a correction:

| Source | Raw fact | How it supports a correction |
|---|---|---|
| `work-p5-c13-post-push-summary-fix-s24.md:34–36` | Authoritative 09:08Z run facts: `50014301787`=Parity/queued, `50014301802`=Rust/queued, `50014302037`=CI/completed/failure, full head `c53a224015aa...` | Confirms the **run IDs and workflows** are mutually consistent with the work doc (review `Verified` §). Does **not** contain job IDs, so cannot resolve E1/E2. |
| `work-p5-c13-artifact-checklist-s24.md:11–16,32–55` | Canonical Parity job name `${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}`; matrix = os{ubuntu,macos}×py{3.11–3.14}×rust{0,1}=16; 16 enumerated `junit-<os>-py<py>-rust<rust>` artifact names | Grounds the name shapes for `:29/:45–48`; proves the `:46` hybrid "build wheel … rust=0" and `:48` "cargo/build-wheel" labels are not Parity job names. Also gives the real names for the sample artifact IDs at `:50` (all four map to listed cells). |
| `work-p5-c13-artifact-checklist-s24.md:25` | A3 rule: `/jobs` `total_count == len(jobs) == 16`, unique ids, all matching run id/attempt/SHA, all completed/success | Establishes the uniqueness invariant that makes E1/E2 invalid and defines what a corrected re-query must assert. |
| `work-p5-c13-capture-acceptance-fix-s24.md:102–107,327` | Attempt-specific jobs endpoint `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs`; require `total_count==len(jobs)==16`, 16 **unique** job ids, every job's `run_id`/`run_attempt`/`head_sha`/canonical name/`completed`/`success` | Same: the authoritative acceptance rule for re-attributing each ID to exactly one run/one canonical name after a fresh `/jobs` query. |
| `work-p5-c13-capture-acceptance-fix-s24.md:42` | 09:35:03Z read-only GET snapshot: newest branch run `50021707989` at `247412e...` queued; nine newest queued; oldest `49016910869` failed | Confirms branch/run state drift after 09:08Z — supports the review's RC5 that a run SHA is not the branch tip and a fresh query is needed. |
| `work-p5-c13-ci-runs-current-s24.md:52–68,85` | Per-run table with `jobs_url` recorded for each run; explicit note "no jobs payload was fetched, so no job/step evidence is claimed here" | Confirms no offline job-level evidence is archived and identifies the exact `jobs_url` endpoint pattern for the required fresh query. |
| `work-p5-c13-job-matrix-audit-s24.md:3–7` | `parity.yml` defines a `parity` job; 16-cell matrix not programmatically verified; jobs-detail API call "was not performed and cannot be verified read-only" | Reinforces that job-level facts cannot be reconstructed locally. |
| `.github/workflows/parity.yml:29,35–37` / `rust.yml:24,64` / `ci.yml:9–13` | Canonical job-name shapes and matrix dimensions for all three workflows | Direct source for detecting the hybrid names in E3; CI's 3 test jobs (3.11/3.12/3.13) match `154171447872`/`154171448069`/`154171448137` at `:87–89` (names "test (3.13/3.12/3.11)"). |

---

## 3. What cannot be corrected offline

- E1/E2 require re-querying each run's `/actions/runs/<RUN_ID>/jobs` (or attempt-specific `/jobs`) to
  bind each ID to its true run and canonical job name. That is a GitHub call, explicitly out of scope
  here; the review itself says the queued runs have since finished and a fresh query is needed.
- The status contradictions (`:29/:30/:68/:70`) need the same fresh query to determine whether the run
  `status`/`conclusion` fields are stale or the per-job fields are.
- The placeholder `170970??` needs the real artifact IDs from a fresh `/artifacts` listing.
- Review RC1 cites `154171446982` as appearing "twice in the Rust detail"; actually it appears once in
  the Rust detail (`:64`) and twice in Parity (`:29`, `:45`), plus the Rust table (`:30`) — see E1.

**Net:** seven job-ID attribution defects are identifiable offline (E1 four placements, E2 two
placements, E3 name mismatches across `:46/:48/:64`), with E4 being a line-reference inaccuracy in the
review. All share one root cause: no archived per-job payload exists in the local C13 docs, so a
definitive de-duplication requires a fresh authorized `/jobs` query and application of the A3
uniqueness/canonical-name rule (`capture-acceptance-fix-s24.md:327`). No GitHub was called; no mutation.

---

*Prepared for P5-C13-JOBID-DEDUPE-AUDIT (s24). Read-only; no GitHub/API call, no benchmark.*
