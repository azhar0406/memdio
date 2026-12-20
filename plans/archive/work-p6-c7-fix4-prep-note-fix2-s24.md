# P6 C7 fix4 prep note — FIX 2 (session 24)

**Task:** resolve the two required changes of
`plans/review-work-p6-c7-fix4-prep-note-fix-s24.md` (CHANGES_REQUESTED; sha256
`bde47658209df7501e6f37815f58bceb0331d4f11ebc956489d311dd0b6b3bd8`) against
`plans/work-p6-c7-fix4-prep-note-fix-s24.md` (184 lines, 12,870 B, sha256
`e9af957e1280091868278f46918642a6bdb591a2bbc26edf53a6a05d1ac1daa5`). Both items concern §1.3 of
that fix:

1. the causal inference from `/tmp/opencode/c13_runs.json`'s filesystem mtime, and
2. the previous fix's unsupported claim that fix4 itself states no raw response was retained.

Every other part of the fix — the 09:42–09:45 chronology, the RC map, the RC2 approval/authority
analysis and the risk list — is unchanged; the review re-verified it.

**Corrections in one sentence:** the mtime argument is restated provenance-safely (its observed mtime
is **inconsistent with an ordinary write from the later claimed read**, and — absent independent
timestamp/provenance evidence — the file **does not substantiate** the claimed
09:35:03–09:35:45Z window; mtime is settable/preservable and cannot by itself prove when the request
happened); and non-retention of a raw response is now described as an **inference from fix4's header
and the scope of the record**, not as an explicit fix4 statement. A companion headers file in the
same scratch directory supplies a server-side `date` of 09:34:13 GMT, which strengthens the
"inconsistent" reading while still not excluding a separate, unretained later read.

**Mode:** READ-ONLY. This file is the only write. No source, plan, review, decision, evidence,
workflow or checker file was changed; no Git mutation; no test, build, benchmark or network call.
The only non-repository reads are the local scratch files under `/tmp/opencode/`.

**Capture:** 2026-12-17T11:49–11:52Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

**Supersedes:** the audited note's "Captured" block (`:12–15`), its r5 row (`:61`), its parity-row
observation (`:64`), its `decisions.md` row (`:102`), risk 11's read claim (`:184`) and its §5
`c13_runs.json` row (`:244`) — as already corrected by the previous fix — **plus** that fix's
non-retention sentences and mtime-absolutism at `:66,76,81` and its §3 replacement rows for the same
lines. Everything else stands.

---

## 0. RC closure map

| RC | Requirement | Fixed in |
|---|---|---|
| **RC1** | Separate earlier historical commits from the actually observed window (the 09:42–09:45 movement does not "start" at `247412e`/`a10cb34`); distinguish the `c13_runs.json` file capture (mtime 09:34:13Z) from later inspection, and stop calling it an independent 09:35:03–09:35:45Z API read | §1.1–§1.3 (unchanged from the fix), refined in §1.4 |
| **RC2** | Present the r5 self-label ("unapproved / INFERRED") and `decisions.md:63` (USER approval of Phases 1–6 as written in R4, with the Phase 1 execution hold) as a revision/authority question for authorized reconciliation, not an unqualified fact; keep confidence label, plan-revision approval and execution authorization distinct | §2 (unchanged; review-verified) |

## 0.1 Corrections made by this fix (against the review of the fix)

| Review item | Defect in the fix | Correction here |
|---|---|---|
| 1 — qualify the `c13_runs.json` causal inference | "a file cannot be the product of a read that had not begun" treats mtime as proof of request time and ignores copied/touched timestamps | §1.3 revised "why unsupported" row; new §1.4 evidence table; replacement texts in §1.3 and §3 |
| 2 — raw-response non-retention claim | asserted that fix4 "says/states no raw response was retained" and that this is in its header | §1.3 revised row and §1.4: fix4's header records one unauthenticated read + that only its report file was written; it does **not** state non-retention. Non-retention is an inference, and the scratch inventory is disclosed. |

---

## 1. RC1 — corrected capture chronology

### 1.1 The three commits, separated by role

| Commit | Committed (UTC) | Subject (short) | Contains fix4? | Role relative to the 09:42–09:45 read |
|---|---|---|---|---|
| `247412e` | 09:33:19 | "wip(s24): batch queue fixes for c7/c13/c12/ledger/c4 reviews" | **No** — `247412e:plans/phase6-c7-deferred-plan-fix4-s24.md` does not exist | **Historical**: fix4's own stated capture HEAD (fix4 was written but uncommitted at its 09:35–09:38 capture) |
| `a10cb34` | 09:39:43 | "wip(s24): refill developer queue with c4 rewrite fix3 and closure audits" | **Yes** — 432 lines / 33,625 B / sha256 `58bd5d52187e2636af6b36933c5c64769ece7cbed1fac52b3d80a498e9159427` | **Historical**: the first commit that preserved fix4; it was HEAD at the read window's start |
| `0bd1886` | 09:43:34 | "wip(s24): checkpoint c13 acceptance fix2 and c9/c10/c15 review tasks" | **Yes** — 436 lines / 33,957 B / sha256 `5caa3143c9e417ccef79c394c9458d463148a0e44f5d551994ab1ef8388e1ad8` | **The only commit inside the 09:42–09:45 window** |

Re-verified at this capture with `git show -s --format='%H %cI %s'` and
`git show <commit>:<path> | wc -l -c | sha256sum`; the 432↔436 delta is the four-line
concurrent-session note, as the audited note's risk 1 already states. The worktree copy of fix4 is
still the 436-line / `5caa3143…` version.

### 1.2 Replacement for the audited "Captured" block (`:12–15`)

> **Captured:** 2026-12-17T09:42–09:45Z, branch `phase5-parity`. At the window's start HEAD was
> `a10cb34` (committed 09:39:43Z, **before** the window); the only commit that landed **inside** the
> window was `0bd1886` (09:43:34Z); at 09:45:31Z HEAD was
> `0bd188692aeb4c03c99bad0493457ae638bb4277`. Two earlier commits are historical context, not
> in-window movement: `247412e` (09:33:19Z) is fix4's own stated capture HEAD — fix4's capture is
> 09:35–09:38Z, and fix4 is absent from `247412e` — and `a10cb34` is the first commit that preserved
> fix4 (432 lines). Line references and counts below are time-bound and must be re-checked at the
> reviewer's own capture.

Why this matters: the audited list (`247412e → a10cb34 (09:39:43Z) → 0bd1886 (09:43:34Z)`) reads as
a single sequence "during the read", but two of its three entries predate the stated window by 2–8
minutes and cannot be observations of it. The only observed transition is `a10cb34 → 0bd1886`.

### 1.3 `/tmp/opencode/c13_runs.json` — file capture vs later inspection (revised)

| Fact | Value |
|---|---|
| File | `/tmp/opencode/c13_runs.json`, 146,726 B, sha256 `f42757c05254428c70c8c2540e779cfc53da850410c183524b437514bf3df8b6` |
| File mtime | **2026-12-17T09:34:13.110Z** (nanoseconds `110487861`) |
| Companion headers | `/tmp/opencode/c13_runs_headers.txt`, 1,258 B, sha256 `ccf4c57c5e3745278e4da07173af613c7249b1e67ed86224baee9912bca2bee5`, mtime **09:34:13.092Z**: `HTTP/2 200`, `date: Thu, 17 Dec 2026 09:34:13 GMT`, `content-type: application/json`, `etag: W/"b054ffeb…b172"`, `x-github-request-id: DD3E:0C80:796092:B8B1D3:6B23AC95` |
| Content (read now) | `total_count` = 10; 10 rows: **9 `queued`** with `conclusion: null` (`247412e3` 09:33:28Z, `fba10873` 09:15:53Z, `c53a2240` 08:51:36Z, `b413cdf8` 08:38:52Z, `e7c2381f` 08:36:45Z, `2ec4c702` 08:35:35Z, `387ac31f` 08:31:53Z, `d468cfc5` 08:30:25Z, `dfdef82e` 08:28:19Z) and **1 `completed` / `failure`** (`49016910869`, `8a16bade`, created 2026-12-12T19:34:12Z) |
| Request time | **Unrecorded** — no file records who requested it or at what instant the request left. The response itself is dated 09:34:13Z by the header above and by mtime |
| Claimed in the audited note | "from an independent 09:35:03–09:35:45Z read" (`:64`); "our read at 09:35:45Z matched" (`:184`); "Independent read-only parity API snapshot" (`:244`) |
| Why that is unsupported (revised) | The observed mtime **09:34:13.110Z** is **before** the claimed 09:35:03Z start, and the companion headers file dates the response **09:34:13 GMT**. An ordinary write produced by a read in the claimed 09:35:03–09:35:45Z window is therefore **inconsistent** with the observed file. That is the whole of the inference: mtime and scratch headers can be copied with preserved timestamps or reset (`cp -p`, `touch -d`), the header/body pairing is inferred rather than recorded, and nothing here excludes a *separate* later read whose output was not retained. Accordingly, **absent independent provenance showing a separate later read, this file does not substantiate the claimed window**; its own request time is unrecorded, and it is not proof of a later independent read. |

**Non-retention of fix4's raw response (corrected claim):** fix4's header (`:8–11`) records that the
task was read-only, that **only its report file was written**, and that it made **one**
unauthenticated, read-only GitHub REST read at **09:35:53Z**. It does **not** explicitly say whether
any raw response was retained, and it cites no saved response path. The prep note's risk 11
(`:182–184`) asserts "no raw response was retained", but that is the prep note's own inference, not
independent support. Direct evidence for non-retention was not found. What the available record
shows: no file is attributed to fix4's 09:35:53Z read; the scratch directory contains several
parity-related JSON files — `c13-review-runs.json` 09:10:43Z, `c13_runs.json` 09:34:13Z,
`c13_old_artifacts.json` 09:35:03.827Z, `c13_old_jobs_a1.json` 09:35:11.589Z, `c7parity.json`
10:08:10Z, `c13_snapshot_runs.json` 10:39:14Z — none of which fix4 cites or attributes, and the last
two of which post-date fix4's capture and cannot be its artifacts. Non-retention is therefore an
**inference from fix4's write scope, the absence of any cited raw-response path, and the fact that
no file predating/around the read can be attributed to it** — not a fix4 statement and not a proof
of global absence.

**Corrected treatment:** the JSON is a **saved parity-run response whose response time is
09:34:13Z** (header + mtime) and whose request time and requester are unrecorded. Its content matches
fix4's row (10 runs, 0 successful, 9 queued, 1 completed failure `8a16bade`), so it corroborates the
*content*; it does **not** substantiate a 09:35:03–09:35:45Z independent read, and — being a
09:34:13Z response that fix4's write scope does not include — it is not evidence of fix4's
09:35:53Z endpoint read either. Reading the file at 09:42+ is an inspection of an older response,
not a new capture. A reviewer must re-query at review time and label any fresh response with its own
UTC and source.

Other scratch writes fall inside the claimed read window — `c13_old_artifacts.json`
(artifacts listing, 09:35:03.827Z) and `c13_old_jobs_a1.json` (jobs listing, 09:35:11.589Z) — so some
parity fetches did occur then; but neither is a runs listing, neither is the file the prep note
describes, and the prep note does not cite them. They neither date `c13_runs.json` to the window nor
support the "independent read" wording.

**Replacement text for `:64` (observation column):** "`/tmp/opencode/c13_runs.json` (146,726 B;
response dated 09:34:13Z by its saved headers and mtime; request time unrecorded) has 10 rows: nine
`queued` and `49016910869` / `8a16bade` completed failure 2026-12-12T19:34:12Z. It matches the row
content, but its observed timestamp is inconsistent with an ordinary write from the claimed
09:35:03–09:35:45Z read and, absent independent provenance for that later read, it does not
substantiate it."

**Replacement for `:184`:** "the saved file (response dated 09:34:13Z) matches the row; its request
time is unrecorded, and no retained raw response is attributed to fix4's 09:35:53Z read."

**Replacement for `:244`:** "Saved parity API response (response dated 09:34:13Z; request time
unrecorded) for corroboration only".

### 1.4 Provenance evidence — what the timestamps do and do not establish

| Evidence | Value | What it establishes | Limit |
|---|---|---|---|
| Body mtime | 2026-12-17T09:34:13.110Z | The body file was last written at that time under an ordinary write | mtime is settable and copy-preservable (`touch -d`, `cp -p`); not a record of request time |
| Companion headers file | 1,258 B, mtime 09:34:13.092Z; `date: Thu, 17 Dec 2026 09:34:13 GMT`; JSON content type; weak ETag; GitHub request id | **If** it is the companion of the body (same second, JSON content type, body written 18 ms later), the response was served by GitHub at 09:34:13Z | Pairing is inferred, not recorded by any task; scratch headers are mutable and not signed; the request id cannot be resolved without a network call (none made) |
| Body content | `total_count=10`; 10 rows; 9 `queued`; 1 `completed/failure` `8a16bade` 2026-12-12 | Content matches fix4's gate row | A content match dates nothing |
| fix4 header `:8–11` | Read-only; only the report file written; one unauthenticated REST read at 09:35:53Z | The read and write scope fix4 records | No explicit non-retention statement and no saved-response path; still compatible with a later read whose output is not retained |
| Scratch inventory | parity JSON at 09:10:43Z, 09:34:13Z, 09:35:03.827Z (artifacts), 09:35:11.589Z (jobs), 10:08:10Z, 10:39:14Z | Other fetches happened before, during and after the window | None is attributed by fix4; the 10:08 and 10:39 files post-date its capture; attribution is unrecorded |

**Net:** the file is shown **not to be** the product of an ordinary write from the claimed
09:35:03–09:35:45Z read; it is **not** shown to be impossible that some other, unretained read
occurred then. The prep note's "independent 09:35:03–09:35:45Z read" attribution remains
unsupported, and the request time remains unrecorded.

---

## 2. RC2 — plan self-label versus recorded user approval (unchanged; re-verified)

### 2.1 What each source actually says

| Source | Text | Kind of statement |
|---|---|---|
| `plans/phase-plan-r5.md:15` | "This document remains **unapproved** until the user accepts it. **Phases 1–6 remain INFERRED and unapproved.**" | Plan **self-label** (confidence/revision status in the document) |
| `plans/phase-plan-r4.md:12` | same sentence | Plan self-label on the approved revision |
| `decisions.md:63` (USER RULINGS 2026-12-11) | "**Phases 1-6 — APPROVED by USER** as written in `plans/phase-plan-r4.md` (Phases 1-6 remain INFERRED where marked). Next: E6 runbook final re-review, then **HOLD for explicit user go before Phase 1 execution**." | Recorded **plan-revision approval** + **execution hold** |
| `decisions.md:62` | "Push / tag / release — **NOT AUTHORIZED.**" | Default remote-action authorization |
| `decisions.md:73–75` | D-009: E6 execution authorized (four gate runs) | Scoped execution authorization |
| `decisions.md:78–86` | Release cut "go", **limited to the 2026-12-11 acts** | Dated, scoped release approval |

All five records were re-read at this capture and are unchanged.

### 2.2 The revision/authority question (replaces `:61` as unqualified fact)

The audited row labels the fact "r5 still unapproved / INFERRED" and quotes only `r5:15`/`r4:12`.
That is the documents' own text, but it is **not the whole record**: `decisions.md:63` records USER
approval of Phases 1–6 **as written in R4**, keeps the INFERRED markers "where marked", and retains
the explicit **Phase 1 execution hold**. fix4 already reflects this: gate 3 (`:262`) cites
`decisions.md` L63 as approving "Phases 1-6 … as written in `plans/phase-plan-r4.md`", and fix4
`:297–298` lists the approval-chain question ("which revision is approved; whether the r4/r5
'unapproved until the user accepts / INFERRED' caveat is lifted for Phases 1–6") as an open item for
authorized reconciliation.

**Replacement row for `:61`:**

> r5 self-label vs recorded user approval — r5 `:15` (and r4 `:12`) says the document "remains
> unapproved" and Phases 1–6 "remain INFERRED and unapproved", **but** `decisions.md:63` records
> USER approval of Phases 1–6 as written in R4 (INFERRED where marked) with the Phase 1 execution
> hold. Treat as a **revision/authority question for authorized reconciliation**: which revision
> governs (R4-approved vs R5 self-labelled), whether R5's self-label is stale relative to that
> approval, and that approval of phase content is not execution authorization. Do not assert "r5
> still unapproved / INFERRED" as the current fact.

### 2.3 The distinction that must survive (replaces the flattening at `:102`)

The audited `:102` row reduces the decision record to "`:62` default and `:78–86` release-cut
approval limited to 2026-12-11 acts", omitting `:63`. The three layers are not interchangeable:

1. **Confidence label in the plan** — R4/R5 still carry "INFERRED where marked" (the user approval
   explicitly preserves the markers). This is document confidence, not authority.
2. **Plan-revision approval** — `decisions.md:63` approves Phases 1–6 *as written in R4*. Whether R5
   (a later revision that self-labels "unapproved") inherits, needs acceptance, or supersedes R4 is
   exactly what authorized reconciliation must decide.
3. **Execution authorization** — separate from (1) and (2): `:63` keeps the Phase 1 execution hold;
   `:62` keeps push/tag/release unauthorized by default; `:73–75` authorizes only the four E6 runs;
   `:78–86` approves only the executed 2026-12-11 release acts.

**Replacement row for `:102`:**

> `decisions.md` authorization records — `:62` push/tag/release NOT AUTHORIZED (default); `:63`
> Phases 1–6 APPROVED as written in R4, INFERRED where marked, with HOLD before Phase 1 execution;
> `:73–75` D-009 E6 execution authorization; `:78–86` release-cut approval limited to the
> 2026-12-11 acts. Keep the four distinct: plan-revision approval is not execution authorization,
> and a dated release-cut approval is not standing remote permission.

---

## 3. Line-level corrections to the audited note

These are the corrections to `plans/work-p6-c7-fix4-prep-note-s24.md`; the replacement wordings are
in §1.2, §1.3 and §2.2–§2.3 above.

| Location | Current text | Corrected text |
|---|---|---|
| `:12–15` | "HEAD moved during the read: `247412e` → `a10cb34` (09:39:43Z) → `0bd1886` (09:43:34Z)" | the replacement block in §1.2 — historical commits listed separately; only `a10cb34 → 0bd1886` is in-window |
| `:61` | "r5 still unapproved / INFERRED" | the replacement row in §2.2 (revision/authority question) |
| `:64` | "from an independent 09:35:03–09:35:45Z read" | the replacement in §1.3 — response dated 09:34:13Z; request time unrecorded; not proof of that read |
| `:102` | "`:62` default and `:78–86` release-cut approval limited to 2026-12-11 acts" | the replacement row in §2.3 (four distinct records, `:63` included) |
| `:184` | "our read at 09:35:45Z matched" | "the saved file (response dated 09:34:13Z) matches; request time unrecorded; no retained raw response is attributed to fix4's read" |
| `:244` | "Independent read-only parity API snapshot" | "Saved parity API response (response dated 09:34:13Z; request time unrecorded) for corroboration only" |
| fix `:66` | "a file cannot be the product of a read that had not begun… fix4 itself states that no raw response was retained" | **withdrawn** — see §1.3 "why unsupported (revised)" and the non-retention paragraph |
| fix `:76` | "…request time unrecorded; fix4 retained no raw response" | "…response dated 09:34:13Z; request time unrecorded; no retained raw response is attributed to fix4" |
| fix `:81` | "…and fix4 says no raw response was retained" | "…and no retained raw response is attributed to fix4's read" |

Risk 1 (`:114–124`) needs no correction: its `a10cb34` 432-line / `0bd1886` 436-line identities and
the "byte-for-byte as written here" objection reproduce and are the right reviewer check.

---

## 4. What does not change

- The three prior-review RCs remain correctly mapped (`:22–36`) and fix4's closure map is still the
  thing to verify.
- The historical review A/B hashes, the 432-line vs 436-line fix4 identities, and the noted
  source-attribution, overbroad DELIVERABLES and parity-history risks all reproduce (review
  `:12`; re-verified here).
- The RC2 approval/authority analysis in §2 is unchanged; the fix2 review re-checked it against
  live files.
- This file still gives **no verdict** on fix4 and authorizes nothing; the approval-chain question in
  §2.2 is referred for authorized reconciliation, not answered here.

---

## 5. Read-only statement and limits

- Only reads were performed (`git show`, `git cat-file`, `sed`, `grep`, `wc`, `sha256sum`, `stat`,
  `ls`, and local JSON/header reads). No write other than this file; no Git mutation, test, build,
  benchmark or network call.
- Commit times are committer dates (`%cI`); the worktree moves, so later reads can differ (HEAD was
  `e1b9066` at this capture).
- The `c13_runs.json` and `c13_runs_headers.txt` contents were read from `/tmp/opencode/`, not
  fetched; no API call was made. The headers file's `x-github-request-id` is quoted but not resolved.
  Scratch files are outside the repository and can be written/removed by other sessions; their
  pairing with the body is inferred from timestamps and content type, not from a recorded fetch log.
- The non-retention finding is bounded: it checks fix4's text and the local scratch directory only;
  it does not prove that no raw response was retained anywhere.

*Read-only; only this file was written.*
