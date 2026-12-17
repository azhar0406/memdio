# P5 C13 — Recorded GitHub Job / Artifact ID Raw Facts (s24)

**Task:** extract every recorded GitHub job ID (with claimed run/workflow attribution, status/
conclusion, and artifact IDs) from existing `plans/work-p5-c13-*` and review files, build an
evidence-only fact table, and flag unresolved duplicates such as `154171446982`.

**Mode:** Read-only, **no GitHub/API/network call** was made and no benchmark was run. Facts below
are transcribed **only** from the local plan/review files named in the source legend. They are the
documents' recorded claims, not a fresh GitHub verification. Only this output file was written.

**Extraction capture:** 2026-12-17T10:13:47Z · branch `phase5-parity` · HEAD
`46c43757b53778048c166179a1d10a89426b99e5` (shared worktree; HEAD changes frequently).

## 0. Source legend and coverage

Scope scanned: `plans/work-p5-c13-*.md`, `plans/review-p5-c13-*.md`, and
`plans/review-c13-*.md` (33 files). Long numeric tokens were extracted and classified; all 42 job
IDs, 24 run IDs, and 4 concrete artifact IDs recorded in those files are covered below.

| Short name | File | Claimed capture / role |
|---|---|---|
| status-s24 | `work-p5-c13-status-s24.md` | Read-only GitHub query claimed 2026-12-17T04:38:04Z; historical runs/jobs. |
| status-fix | `work-p5-c13-status-fix-s24.md` | Recapture claimed 07:49:00Z; says historical identifiers/job tables identical. |
| latest-run-track | `work-p5-c13-latest-run-track-s24.md` | New 08:51:36Z runs/jobs/artifacts; **no capture timestamp in the doc** (review says file mtime 09:36Z). |
| dedupe-audit | `work-p5-c13-jobid-dedupe-audit-s24.md` | Local 10:05:22Z audit of latest-run-track errors; no GitHub call. |
| post-push-fix | `work-p5-c13-post-push-summary-fix-s24.md` | Records 09:08Z authoritative run facts. |
| ci-runs-current | `work-p5-c13-ci-runs-current-s24.md` | Read-only run list claimed 08:36:55Z; says no jobs payload fetched. |
| post-push-status | `work-p5-c13-post-push-status-s24.md` | Run list claimed 08:31:32–08:31:55Z. |
| capture-fix | `work-p5-c13-capture-acceptance-fix-s24.md` | 09:35:03Z status snapshot; acceptance/spec text. |
| review-latest | `review-p5-c13-latest-run-track-s24.md` | CHANGES_REQUESTED; flags job-ID and status contradictions. |
| review-status | `review-p5-c13-status-s24.md` | Independently verified all historical job IDs/names/conclusions. |
| review-status-fix | `review-p5-c13-status-fix-s24.md` | Verified historical job counts/conclusions and response hashes. |
| review-presence | `review-p5-c13-evidence-presence-audit-s24.md` | Reproduced historical run/job facts from saved responses. |
| review-capture-fix | `review-c13-capture-acceptance-fix-s24.md` | Records 09:40:19Z queued run `50022835593`. |

Non-job numeric tokens excluded: `1797497336` (rate-limit reset epoch = 2026-12-17T08:48:56Z) and
`1702857600` (example rate-limit reset in `work-p5-c13-access-s23.md:61`); neither is an artifact or
job ID.

**Counts:** 24 distinct run IDs; **42 unique job IDs** = 31 historical (`150769…` generation) + 11
new (`154171…` generation); 4 concrete artifact IDs plus one placeholder (`170970??`). No job-ID
string occurs in both generations. The 31 historical IDs are each recorded once in the status-s24
job tables and are corroborated by three review files. The 11 new IDs appear only in
latest-run-track (plus its review and dedupe-audit), with internal attribution conflicts.

## 1. Run-level context for runs carrying job or artifact IDs

| Run ID | Claimed workflow | Head SHA | Claimed run status / conclusion | Claimed jobs | Claimed artifacts | Source |
|---|---|---|---|---|---|---|
| `49016910869` | Parity | `8a16badee49ac874dcc51eecb162cc4f638e57c5` | completed / **failure** | 16 jobs, all conclusion failure (step 9 Golden vector check) | none recorded | status-s24:69,84–107; status-fix:40,45; review-status:13 |
| `49016910833` | CI | `8a16bade…` | completed / **failure** | 3 jobs, all conclusion failure (step 5 Ruff) | none recorded | status-s24:70,109–117; status-fix:41,46 |
| `49016911088` | Rust | `8a16bade…` | completed / **success** | 12 jobs, all conclusion success, no failing steps | none recorded | status-s24:71,119–136; status-fix:42,47 |
| `50014301787` | Parity | `c53a224015aa183161aeaf70db6a567ad420819e` | **queued** / none (null); created & updated 2026-12-17T08:51:36Z | claims 16 jobs, ≥1 completed; only 3 distinct IDs listed; table says “Jobs Completed? Yes (multiple completed)” | claims **8 artifacts**; 4 concrete IDs + placeholder recorded | latest-run-track:29,34–51; post-push-fix:34; review-latest:8,14–15 |
| `50014301802` | Rust | `c53a224015aa183161aeaf70db6a567ad420819e` | **queued** / none; created & updated 2026-12-17T08:51:36Z | claims 12 jobs, “all completed” (table/line 70), but line 68 lists `154171447480` **queued**; 6 distinct IDs listed | 0 / none | latest-run-track:30,53–72; post-push-fix:35; review-latest:14 |
| `50014302037` | CI | `c53a224015aa183161aeaf70db6a567ad420819e` | completed / **failure**; created 08:51:36Z, updated 08:52:10Z; run_number 86, event push | 3 jobs, all listed as completed; per-job conclusion not recorded | 0 / none | latest-run-track:28,74–92; post-push-fix:36 |

## 2. Historical job-ID facts (31 rows, old `150769…` generation)

All rows below are recorded in `status-s24` §3; `status-fix:49` says the full job tables were
re-verified identical at 07:49Z (same IDs, names, conclusions; 16/3/12 counts equal
`total_count`). `review-status:13` says fresh reads reproduced every listed job ID/name/conclusion;
`review-status-fix:12` says the saved responses confirm 16 parity failures, 3 CI failures, 12 Rust
successes; `review-presence:21–23` reproduces the same. These rows have no recorded duplicate ID.

| Job ID | Claimed run (workflow) | Claimed job name | Job conclusion | Failing step | Run status / conclusion | Artifact IDs recorded | Source |
|---|---|---|---|---|---|---|---|
| `150769089228` | `49016910869` (Parity) | `ubuntu-latest py3.12 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:90 |
| `150769089399` | `49016910869` (Parity) | `ubuntu-latest py3.12 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:91 |
| `150769089402` | `49016910869` (Parity) | `macos-latest py3.11 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:92 |
| `150769089426` | `49016910869` (Parity) | `ubuntu-latest py3.11 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:93 |
| `150769089441` | `49016910869` (Parity) | `macos-latest py3.13 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:94 |
| `150769089446` | `49016910869` (Parity) | `ubuntu-latest py3.13 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:95 |
| `150769089464` | `49016910869` (Parity) | `macos-latest py3.13 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:96 |
| `150769089523` | `49016910869` (Parity) | `macos-latest py3.11 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:97 |
| `150769089525` | `49016910869` (Parity) | `ubuntu-latest py3.11 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:98 |
| `150769089528` | `49016910869` (Parity) | `macos-latest py3.14 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:99 |
| `150769089556` | `49016910869` (Parity) | `ubuntu-latest py3.13 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:100 |
| `150769089567` | `49016910869` (Parity) | `ubuntu-latest py3.14 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:101 |
| `150769089572` | `49016910869` (Parity) | `macos-latest py3.12 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:102 |
| `150769089573` | `49016910869` (Parity) | `macos-latest py3.12 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:103 |
| `150769089594` | `49016910869` (Parity) | `ubuntu-latest py3.14 rust=1` | failure | 9 Golden vector check | completed / failure | none | status-s24:104 |
| `150769089692` | `49016910869` (Parity) | `macos-latest py3.14 rust=0` | failure | 9 Golden vector check | completed / failure | none | status-s24:105 |
| `150769088843` | `49016910833` (CI) | `test (3.11)` | failure | 5 Ruff | completed / failure | none | status-s24:113 |
| `150769089032` | `49016910833` (CI) | `test (3.12)` | failure | 5 Ruff | completed / failure | none | status-s24:114 |
| `150769089212` | `49016910833` (CI) | `test (3.13)` | failure | 5 Ruff | completed / failure | none | status-s24:115 |
| `150769089589` | `49016911088` (Rust) | `cargo test (Python 3.13)` | success | — | completed / success | none | status-s24:125 |
| `150769089778` | `49016911088` (Rust) | `build wheel (maturin, ubuntu-latest, Python 3.14)` | success | — | completed / success | none | status-s24:126 |
| `150769089794` | `49016911088` (Rust) | `build wheel (maturin, ubuntu-latest, Python 3.13)` | success | — | completed / success | none | status-s24:127 |
| `150769089811` | `49016911088` (Rust) | `build wheel (maturin, macos-latest, Python 3.11)` | success | — | completed / success | none | status-s24:128 |
| `150769089824` | `49016911088` (Rust) | `build wheel (maturin, macos-latest, Python 3.13)` | success | — | completed / success | none | status-s24:129 |
| `150769089832` | `49016911088` (Rust) | `build wheel (maturin, ubuntu-latest, Python 3.12)` | success | — | completed / success | none | status-s24:130 |
| `150769089896` | `49016911088` (Rust) | `cargo test (Python 3.14)` | success | — | completed / success | none | status-s24:131 |
| `150769089902` | `49016911088` (Rust) | `cargo test (Python 3.11)` | success | — | completed / success | none | status-s24:132 |
| `150769089909` | `49016911088` (Rust) | `build wheel (maturin, ubuntu-latest, Python 3.11)` | success | — | completed / success | none | status-s24:133 |
| `150769089937` | `49016911088` (Rust) | `build wheel (maturin, macos-latest, Python 3.14)` | success | — | completed / success | none | status-s24:134 |
| `150769089957` | `49016911088` (Rust) | `cargo test (Python 3.12)` | success | — | completed / success | none | status-s24:135 |
| `150769090026` | `49016911088` (Rust) | `build wheel (maturin, macos-latest, Python 3.12)` | success | — | completed / success | none | status-s24:136 |

## 3. New job-ID facts (11 unique IDs, `154171…` generation)

Every value in this section is from `latest-run-track` (later repeated/analysed in `review-latest`
and `dedupe-audit`). The source doc itself has **no capture timestamp**; its queued/completed
claims are time-scoped and contradicted internally (flagged below).

| Job ID | Claimed run (workflow) | Claimed job name (as recorded) | Claimed job status / conclusion (exact wording) | Run status / conclusion | Artifacts recorded for run | Source | Flag |
|---|---|---|---|---|---|---|---|
| `154171446982` | `50014301787` (Parity) **and** `50014301802` (Rust) | Parity detail: *(no name recorded)*; Rust detail: `cargo test (Python 3.12)`; table examples under both runs | `completed` (Parity :45); `completed` (Rust :64) | Parity queued/null; Rust queued/none | Parity claims 8 (sample IDs below); Rust 0 | latest-run-track:29,30,45,64; review-latest:13; dedupe:20–31,94 | **D1 duplicate across runs** |
| `154171448479` | `50014301787` (Parity) | `build wheel macos-latest Python 3.14 rust=0` | `completed` | queued/null | claims 8 | latest-run-track:29,46; dedupe:41–44,50–55 | **D3 hybrid name; resembles Rust `154171447479`** |
| `154171448814` | `50014301787` (Parity) | `ubuntu-latest py3.12 rust=0`; then `etc. – many completed cargo/test/build-wheel jobs.` | `completed` (:47); “many completed” (:48) | queued/null | claims 8 | latest-run-track:47–48; review-latest:13; dedupe:33–38,50–55 | **D2 duplicate/stand-in for many jobs** |
| `154171447399` | `50014301802` (Rust) | `cargo test (Python 3.13)` | `completed` | queued/none | 0 | latest-run-track:30,65 | single attribution |
| `154171447470` | `50014301802` (Rust) | `build wheel (maturin, macos-latest, Python 3.13)` | `completed` | queued/none | 0 | latest-run-track:66 | none stated |
| `154171447479` | `50014301802` (Rust) | `build wheel (maturin, macos-latest, Python 3.14)` | `completed` | queued/none | 0 | latest-run-track:67 | **D3 one digit different from `154171448479`** |
| `154171447480` | `50014301802` (Rust) | `build wheel (maturin, macos-latest, Python 3.11)` | **queued** | queued/none | 0 | latest-run-track:68; review-latest:14; dedupe:62 | **D4 status conflict** with “all completed” (:30,:70) |
| `154171447502` | `50014301802` (Rust) | `build wheel (ubuntu-latest, Python 3.12)` | `completed` | queued/none | 0 | latest-run-track:69 | none stated |
| `154171447872` | `50014302037` (CI) | `test (3.13)` | `completed` | completed/**failure** | 0 | latest-run-track:28,87 | per-job conclusion not recorded; run failure |
| `154171448069` | `50014302037` (CI) | `test (3.12)` | `completed` | completed/**failure** | 0 | latest-run-track:28,88 | per-job conclusion not recorded; run failure |
| `154171448137` | `50014302037` (CI) | `test (3.11)` | `completed` | completed/**failure** | 0 | latest-run-track:28,89 | per-job conclusion not recorded; run failure |

Listed-vs-claimed counts: Parity run claims 16 jobs but only **3 distinct IDs** are recorded
(`154171446982`, `154171448479`, `154171448814`; one of those is also claimed under Rust); Rust
claims 12 jobs but only **6 distinct IDs** are recorded; CI claims 3 jobs and all 3 IDs are
recorded. The remaining job IDs are not recorded anywhere in the scanned files.

## 4. Artifact ID facts

Only one run has recorded artifact IDs: `50014301787` (Parity, queued/null at listing), which
claims **8 artifacts** but gives only four concrete IDs and one non-ID placeholder. No artifact IDs
are recorded for any other run (the 2026-12-12 runs have none recorded; `50014301802` and
`50014302037` record 0 artifacts).

| Artifact ID | Claimed run (workflow) | Claimed artifact name | Source | Flag |
|---|---|---|---|---|
| `17097726122` | `50014301787` (Parity) | `junit-ubuntu-latest-py3.11-rust0` | latest-run-track:29,50 | sample; 4 of claimed 8 |
| `17097820839` | `50014301787` (Parity) | `junit-ubuntu-latest-py3.12-rust1` | latest-run-track:29,50 | sample; 4 of claimed 8 |
| `17097636467` | `50014301787` (Parity) | `junit-ubuntu-latest-py3.13-rust1` | latest-run-track:29,50 | sample; 4 of claimed 8 |
| `17096613059` | `50014301787` (Parity) | `junit-ubuntu-latest-py3.13-rust0` | latest-run-track:29,50 | sample; 4 of claimed 8 |
| `170970??` (placeholder) | `50014301787` (Parity) | *(none; “see below” names no list)* | latest-run-track:29; review-latest:15; dedupe:59,93 | **D6 not an ID**; must not be treated as an artifact ID |

## 5. Unresolved duplicates and conflicts (flagged, not resolved here)

No GitHub call was made and no raw `/jobs` or `/artifacts` payload is present in the scanned plan
files; the following cannot be resolved from these files alone.

- **D1 — `154171446982` attributed to two different runs (4 placements).**
  Latest-run-track:29 (Parity table row, example), :30 (Rust table row, example), :45 (Parity
  detail: `completed`, no job name), :64 (Rust detail: `completed cargo test (Python 3.12)`). A job
  ID is unique to one run and one job; at least three placements must be wrong. The name
  “cargo test (Python 3.12)” is a Rust-workflow job shape, which points toward Rust, but that does
  not prove attribution. `dedupe-audit:28–31` says cannot resolve offline. Review wording correction:
  `review-latest:13` says the ID appears “twice in the Rust detail”; actually it appears **once** in
  the Rust detail (:64), once in the Rust table (:30), and twice in Parity (:29 table, :45 detail) —
  see `dedupe-audit:49–56,94`.
- **D2 — `154171448814` duplicated/generalized within Parity `50014301787`.**
  Latest-run-track:47 gives it the single job name `ubuntu-latest py3.12 rust=0`; :48 reuses the same
  ID for “etc. – many completed cargo/test/build-wheel jobs.” One ID cannot name a set of jobs, and
  `cargo`/`build-wheel` are not canonical Parity job names (`dedupe-audit:33–38,45–48`). Unresolved.
- **D3 — `154171448479` hybrid name and near-collision with `154171447479`.**
  Latest-run-track:46 labels `154171448479` “build wheel macos-latest Python 3.14 rust=0”: a hybrid
  of the Rust wheel name shape (canonical form seen at :67 for `154171447479`:
  `build wheel (maturin, macos-latest, Python 3.14)`) and Parity's `rust=` parameter. The IDs
  `154171448479` (claimed Parity) and `154171447479` (claimed Rust) differ by one digit; a
  transcription confusion is possible but unproven (`dedupe-audit:40–44`).
- **D4 — Run status vs job/artifact status contradictions.**
  - Parity `50014301787`: run row says `status=queued`, `conclusion=null`, yet the table says
    “Jobs Completed? Yes (multiple completed)” and lists 8 artifacts; detail :45 says `completed`
    and :49 says at least one job completed (`latest-run-track:29,34–51`; `review-latest:14`).
  - Rust `50014301802`: run row says `queued`/`none`, table (:30) and line :70 say “all completed”,
    while detail :68 lists `154171447480` as **queued** (`latest-run-track:30,68,70`;
    `review-latest:14`; `dedupe-audit:62`).
  - CI `50014302037`: run says completed/**failure** (:28,:80,:92) while all three job details say
    only `completed` (:87–89); per-job conclusions are not recorded.
  - Historical runs have consistent run-level and job-level values (`status-s24:69–136`): Parity
    failure/16 failed, CI failure/3 failed, Rust success/12 success.
- **D5 — Incomplete job lists vs claimed totals.** Parity claims 16 jobs but only 3 distinct IDs;
  Rust claims 12 jobs but only 6 distinct IDs; CI lists all 3. For Parity, one of its 3 distinct
  IDs (`154171446982`) is also claimed by Rust, leaving only 2 unambiguously Parity-attributed IDs
  listed. This alone cannot satisfy the workflow's 16-unique-job requirement
  (`dedupe-audit:76–78`; `capture-fix:327,329`).
- **D6 — Artifact placeholder.** `170970?? (see below)` is not an ID and “see below” has no
  artifact list (`review-latest:15`; `dedupe-audit:59,93`). Only 4 concrete artifact IDs exist for 8
  claimed artifacts. Fresh `/artifacts?per_page=100` data would be required to resolve.
- **D7 — No archived raw job payload in the local plans.** `dedupe-audit:69–71` records that the
  `1541714*` IDs occur only in latest-run-track/review/dedupe files, and `ci-runs-current:85`
  explicitly says no jobs payload was fetched. The raw endpoint URLs are recorded
  (`…/actions/runs/<RUN_ID>/jobs` etc.), but fetching them is outside this task.

## 6. Other recorded run IDs (no job IDs or artifact IDs in these sources)

These 18 run IDs complete the 24-run set; none has a recorded job ID or artifact ID, so they do not
appear in the job/artifact tables. Statuses are the claimed snapshot values at the cited capture.

| Head SHA | Runs recorded (workflow: status / conclusion) | Source |
|---|---|---|
| `e7c2381ffd96f4ae1d5177663639bd1d79624a24` | `50011811232` Rust queued; `50011811125` CI queued; `50011811262` Parity queued | ci-runs-current:54–56 |
| `2ec4c702fd78e026eff4211adf811d6901a62d2a` | `50011616752` CI failure; `50011616784` Parity queued; `50011616758` Rust queued | ci-runs-current:57–59 |
| `387ac31fa45069b437ff7d47cb100afa133f1846` | `50010982689` Parity queued; `50010982749` Rust queued; `50010982677` CI failure | ci-runs-current:60–62 |
| `d468cfc521fa4dc4585dc77243c09093387bfe8d` | `50010727197` CI failure; `50010727122` Rust queued; `50010727234` Parity queued | ci-runs-current:63–65; post-push-status:50–52 |
| `dfdef82edec067880cca8b6592adbfaa01eddc3f` | `50010370720` Rust queued; `50010370782` Parity queued; `50010370698` CI failure | ci-runs-current:66–68; post-push-status:53–55 |
| `fba10873a37b6ecf585b06e0208407b73e48578a` | `50018575849` queued (newest branch run; workflow not stated in source) | capture-fix:41; review-capture:9 |
| `247412e387676cc0f71b90ed9de1ebdb94fe47e2` | `50021707989` queued, created 09:33:28Z, event push, run_attempt 1 (newest branch run; workflow not stated) | capture-fix:42 |
| `a10cb349d3444e9e6f0ec408d0634701372550c6` | `50022835593` queued (latest branch run; workflow not stated) | review-capture-fix:13; capture-acceptance-prep:77,106 |

Also recorded: 15 of these appear in ci-runs-current (08:36:55Z, `total_count=18`, page returned
15; three oldest were the 2026-12-12 trio above, `ci-runs-current:45–48`), and 3 are later
time-scoped branch-run observations. `post-push-status:88–89` notes queued runs still report
workflow-defined total counts (16 Parity / 12 Rust / 3 CI), which are not execution evidence.

## 7. Bottom line

- The **31 historical job IDs** have consistent, multi-document corroborated run attribution, job
  names, and failure/success conclusions; no duplicate job ID among them.
- The **11 new job IDs** are only from `latest-run-track` (uncaptured raw payload, no timestamp) and
  contain the unresolved conflicts D1–D6; they must not be cited as settled job-level facts.
- The **artifact IDs** are four sampled IDs (`17097726122`, `17097820839`, `17097636467`,
  `17096613059`) plus invalid placeholder `170970??`, all attached only to Parity run
  `50014301787` (claimed 8 artifacts).
- Resolving D1–D6 requires a fresh authorized GitHub `/jobs` and `/artifacts` read; that was **not**
  performed here. This document is evidence-only extraction from existing local files.
