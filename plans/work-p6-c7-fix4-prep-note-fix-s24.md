# P6 C7 fix4 prep note — FIX (session 24)

**Task:** resolve the two required changes of
`plans/review-work-p6-c7-fix4-prep-note-s24.md` (CHANGES_REQUESTED) against
`plans/work-p6-c7-fix4-prep-note-s24.md`: RC1 — correct the capture chronology (the claimed
09:42–09:45 HEAD movement begins with `247412e` and `a10cb34` at 09:39:43Z, both before the stated
window) and the `c13_runs.json` provenance; RC2 — disambiguate the plan's self-label from recorded
user approval (`decisions.md:63`).
**Mode:** READ-ONLY. This file is the only write. No source, plan, review, decision, evidence or Git
change; no test, build, benchmark or network call.
**Capture:** 2026-12-17T10:28–10:33Z · branch `phase5-parity` · HEAD `3c78fc2` (moving).
**Supersedes:** the audited note's "Captured" block (`:12–15`), its r5 row (`:61`), its parity-row
observation (`:64`), its `decisions.md` row (`:102`), risk 11's read claim (`:184`) and its §5
`c13_runs.json` row (`:244`). Everything else in the note — the RC map, the review-chain identities
and the risk list — stands.

---

## 0. RC closure map

| RC | Requirement | Fixed in |
|---|---|---|
| **RC1** | Separate earlier historical commits from the actually observed window (the 09:42–09:45 movement does not "start" at `247412e`/`a10cb34`); distinguish the `c13_runs.json` file capture (mtime 09:34:13Z) from later inspection, and stop calling it an independent 09:35:03–09:35:45Z API read | §1 |
| **RC2** | Present the r5 self-label ("unapproved / INFERRED") and `decisions.md:63` (USER approval of Phases 1–6 as written in R4, with the Phase 1 execution hold) as a revision/authority question for authorized reconciliation, not an unqualified fact; keep confidence label, plan-revision approval and execution authorization distinct | §2 |

---

## 1. RC1 — corrected capture chronology

### 1.1 The three commits, separated by role

| Commit | Committed (UTC) | Subject (short) | Contains fix4? | Role relative to the 09:42–09:45 read |
|---|---|---|---|---|
| `247412e` | 09:33:19 | "wip(s24): batch queue fixes for c7/c13/c12/ledger/c4 reviews" | **No** — `247412e:plans/phase6-c7-deferred-plan-fix4-s24.md` does not exist | **Historical**: fix4's own stated capture HEAD (fix4 was written but uncommitted at its 09:35–09:38 capture) |
| `a10cb34` | 09:39:43 | "wip(s24): refill developer queue with c4 rewrite fix3 and closure audits" | **Yes** — 432 lines / 33,625 B / sha256 `58bd5d52187e2636af6b36933c5c64769ece7cbed1fac52b3d80a498e9159427` | **Historical**: the first commit that preserved fix4; it was HEAD at the read window's start |
| `0bd1886` | 09:43:34 | "wip(s24): checkpoint c13 acceptance fix2 and c9/c10/c15 review tasks" | **Yes** — 436 lines / 33,957 B / sha256 `5caa3143c9e417ccef79c394c9458d463148a0e44f5d551994ab1ef8388e1ad8` | **The only commit inside the 09:42–09:45 window** |

Verified with `git show -s --format='%H %cI %s'` and `git show <commit>:<path> | wc -l -c | sha256sum`;
the 432↔436 delta is the four-line concurrent-session note, as the audited note's risk 1 already
states.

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

### 1.3 `/tmp/opencode/c13_runs.json` — file capture vs later inspection

| Fact | Value |
|---|---|
| File | `/tmp/opencode/c13_runs.json`, 146,726 B |
| File mtime | **2026-12-17T09:34:13Z** |
| Content (read now) | `total_count` = 10; 10 rows: **9 `queued`** with `conclusion: null` (`247412e3` 09:33:28Z, `fba10873` 09:15:53Z, `c53a2240` 08:51:36Z, `b413cdf8` 08:38:52Z, `e7c2381f` 08:36:45Z, `2ec4c702` 08:35:35Z, `387ac31f` 08:31:53Z, `d468cfc5` 08:30:25Z, `dfdef82e` 08:28:19Z) and **1 `completed` / `failure`** (`49016910869`, `8a16bade`, created 2026-12-12T19:34:12Z) |
| Request time | **Unrecorded** |
| Claimed in the audited note | "from an independent 09:35:03–09:35:45Z read" (`:64`); "our read at 09:35:45Z matched" (`:184`); "Independent read-only parity API snapshot" (`:244`) |
| Why that is unsupported | The file's mtime (**09:34:13Z**) is **before** the claimed 09:35:03 start; a file cannot be the product of a read that had not begun. fix4 itself states that **no raw response was retained** (`work-p6-c7-fix4-prep-note-s24.md` risk 11, matching fix4's header), so this file is not fix4's retained 09:35:53Z response either. |

**Corrected treatment:** the JSON is a **saved parity-run response of unrecorded request time**
(file written 09:34:13Z). Its content matches fix4's row (10 runs, 0 successful, 9 queued, 1
completed failure `8a16bade`), so it corroborates the *content*; it does **not** prove a
09:35:03–09:35:45Z independent read, nor fix4's 09:35:53Z endpoint read. Reading the file at 09:42+
is an inspection of an older response, not a new capture. A reviewer must re-query at review time
and label any fresh response with its own UTC.

**Replacement text for `:64` (observation column):** "`/tmp/opencode/c13_runs.json` (146,726 B,
file mtime 09:34:13Z; request time unrecorded; fix4 retained no raw response) has 10 rows: nine
`queued` and `49016910869` / `8a16bade` completed failure 2026-12-12T19:34:12Z. It matches the row
content but predates the claimed 09:35:03–09:35:45Z window, so it is not proof of that read."

**Replacement for `:184`:** "the saved file (mtime 09:34:13Z) matches the row; its request time is
unrecorded, and fix4 says no raw response was retained".

**Replacement for `:244`:** "Saved parity API response (mtime 09:34:13Z; request time unrecorded)
for corroboration".

---

## 2. RC2 — plan self-label versus recorded user approval

### 2.1 What each source actually says

| Source | Text | Kind of statement |
|---|---|---|
| `plans/phase-plan-r5.md:15` | "This document remains **unapproved** until the user accepts it. **Phases 1–6 remain INFERRED and unapproved.**" | Plan **self-label** (confidence/revision status in the document) |
| `plans/phase-plan-r4.md:12` | same sentence | Plan self-label on the approved revision |
| `decisions.md:63` (USER RULINGS 2026-12-11) | "**Phases 1-6 — APPROVED by USER** as written in `plans/phase-plan-r4.md` (Phases 1-6 remain INFERRED where marked). Next: E6 runbook final re-review, then **HOLD for explicit user go before Phase 1 execution**." | Recorded **plan-revision approval** + **execution hold** |
| `decisions.md:62` | "Push / tag / release — **NOT AUTHORIZED.**" | Default remote-action authorization |
| `decisions.md:73–75` | D-009: E6 execution authorized (four gate runs) | Scoped execution authorization |
| `decisions.md:78–86` | Release cut "go", **limited to the 2026-12-11 acts** | Dated, scoped release approval |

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

| Location | Current text | Corrected text |
|---|---|---|
| `:12–15` | "HEAD moved during the read: `247412e` → `a10cb34` (09:39:43Z) → `0bd1886` (09:43:34Z)" | the replacement block in §1.2 — historical commits listed separately; only `a10cb34 → 0bd1886` is in-window |
| `:61` | "r5 still unapproved / INFERRED" | the replacement row in §2.2 (revision/authority question) |
| `:64` | "from an independent 09:35:03–09:35:45Z read" | the replacement in §1.3 (file mtime 09:34:13Z; request time unrecorded; not proof of that read) |
| `:102` | "`:62` default and `:78–86` release-cut approval limited to 2026-12-11 acts" | the replacement row in §2.3 (four distinct records, `:63` included) |
| `:184` | "our read at 09:35:45Z matched" | "the saved file (mtime 09:34:13Z) matches; request time unrecorded" |
| `:244` | "Independent read-only parity API snapshot" | "Saved parity API response (mtime 09:34:13Z; request time unrecorded)" |

Risk 1 (`:114–124`) needs no correction: its `a10cb34` 432-line / `0bd1886` 436-line identities and
the "byte-for-byte as written here" objection reproduce and are the right reviewer check.

---

## 4. What does not change

- The three prior-review RCs remain correctly mapped (`:22–36`) and fix4's closure map is still the
  thing to verify.
- The historical review A/B hashes, the 432-line vs 436-line fix4 identities, and the noted
  source-attribution, overbroad DELIVERABLES and parity-history risks all reproduce (review
  `:12`; re-verified here).
- This fix still gives **no verdict** on fix4 and authorizes nothing; the approval-chain question in
  §2.2 is referred for authorized reconciliation, not answered here.

---

## 5. Read-only statement and limits

- Only reads were performed (`git show`, `git cat-file`, `sed`, `grep`, `wc`, `sha256sum`, `ls`, and
  a local JSON read). No write other than this file; no Git mutation, test, build, benchmark or
  network call.
- Commit times are committer dates (`%cI`); the worktree moves, so later reads can differ (HEAD was
  `3c78fc2` at this capture).
- The `c13_runs.json` content was read, not fetched: no new API call was made, and the file's
  request time cannot be recovered from it.

*Read-only; only this file was written.*
