# Phase 6 — C7 deferred plan, fix 5 re-issue (s40)

**Task:** re-issue `plans/phase6-c7-deferred-plan-fix-s27.md` (the document the review under
address titled "Fix5", sha `78c5968be983…`) with the two required corrections of
`plans/review-phase6-c7-latest-status-s27.md` (11 lines, **CHANGES_REQUESTED**, sha `fc48389d908a…`)
applied, as authorized by APPROVED Phase 7 plan chunk **P7-1** (`plans/phase7-plan-s40.md`; vote
**v1797794409 A** — bounded planning; C7 execution excluded).
**Mode:** planning only, read-only re-reads of retained local files. No source/docs/evidence/plan
edits except this file; no git mutation; no push; no network read (§0 note); no benchmark.
**Outcome unchanged:** C7 remains **DEFERRED**; every gate below stays open.

## 0. Provenance and review chain (re-read from retained files; no fresh GitHub reads this task)

| # | Path | State today | Durable reference |
|---|---|---|---|
| 1 | `plans/review-phase6-c7-deferred-plan-s24.md` | CHANGES_REQUESTED, 4 RCs | tracked |
| 2 | `plans/review-phase6-c7-deferred-plan-fix-s24.md` | **APPROVED** (certifies fix 1 only) | tracked at HEAD |
| 3 | `plans/review-phase6-c7-deferred-plan-fix2-s24.md` rev B | CHANGES_REQUESTED, 3 RCs | `fba1087` (2026-12-17 09:15:46Z) |
| 4 | `plans/review-phase6-c7-deferred-plan-fix3-s24.md` | CHANGES_REQUESTED, 3 RCs (same substance as #3) | `247412e` (09:33:19Z) |
| 5 | `plans/phase6-c7-deferred-plan-fix4-s24.md` (436 L) | plan under repair, UNREVIEWED | tracked |
| 6 | `plans/phase6-c7-deferred-plan-fix-s27.md` — self-titled "fix 5 (s27)" | **CHANGES_REQUESTED** (2 required changes; reviewed by #7) | tracked; sha `78c5968be983…` |
| 7 | `plans/review-phase6-c7-latest-status-s27.md` | the review under address; governing verdict | sha `fc48389d908a…` |
| 8 | **this file** — fix 5 re-issue applying #7 | awaiting independent review | new, s40 |

No item is claimed closed here; closure is the reviewer's verdict.

## 1. RC1 — the Phase 5 prerequisite: kept OPEN; invented sequencing removed (review #7 RC1)

- **Separation (unchanged from fix-s27 `:28-31`).** Phase 5 = Rust/Python parity hardening, a
  *phase-level* prerequisite (`plans/phase-plan-r5.md:230-250`). Phase 6 chunk C5 = audit-trail scribe
  (`plans/phase6-execution-plan.md:173-177`). Distinct; fix 2's "C5 is Phase 5" is withdrawn.
- **The clause (unchanged, fix-s27 `:32-34`).** `plans/phase-plan-r5.md:259`: "Phase 1 ends at the
  release cut **or the release scope is explicitly declined** (OQ-7) — **and** Phase 5 complete."
- **Independence does not decide it (fix-s27 `:35-37` restated token-clean).**
  `plans/phase6-execution-plan.md` — DAG sentence observed at `:201` (fix-s27 `:35` cites it as
  `:191`) — makes C7 a separate branch from its sibling chunks; that says nothing about the
  phase-level clause. Neither statement entails the other.
- **Correction applied:** fix-s27 `:98` ("C7 runs only after C1 through C6, if ever…") is **deleted**
  — it invented a sequencing condition contradicting the separation above. See §4 item 7.
- **Historical evidence (fix-s27 `:38-43`; label applied per review #7 RC2).** The
  2026-12-17T09:35:53Z unauthenticated REST capture (10 runs, 0 successful, 9 queued, 1 failed
  `8a16bade`) is **historical/superseded** — retained, no longer the live picture.
- **Current retained evidence (newer, pre-dating the status report):**
  1. `plans/work-p5-c13-ci-status-s26.md:128-147,174-185` (sha `f3596bb54147…`): at 12:56Z,
     `total_count: 30` parity runs on `phase5-parity` — **28 queued, 2 completed/failure, 0 success**;
     the two failures are runs `50010370782` (`dfdef82`, failed 2026-12-17T12:36:36Z) and
     `49016910869` (`8a16bad`, 2026-12-12); repo-wide successful parity runs `total_count: 0`;
     criterion 13 verdict **NOT PROVEN / BLOCKED**; tip `e1b9066` run `50034004995` still queued,
     8/8 macOS jobs unscheduled.
  2. `plans/archive/work-p5-c13-poll-s27.md:38-45` (sha `4e5eac5ba971…`) — a still later retained
     queued-state capture at 13:57:22Z: run `50034004995` `status=queued`, `updated == created ==
     10:41:32Z` (no scheduling movement in 3 h 16 m), 8 queued macOS jobs with no runner assigned,
     repo-wide `status=queued` `total_count: 50`. *Drift note:* review #7 cites this file at its
     pre-archive path `plans/work-p5-c13-poll-s27.md`; only the archive path exists today
     (`rg --files -g "*poll*"` → single hit).
- **Status (unchanged either way):** "Phase 5 complete" is **UNRESOLVED / NOT EVIDENCED** — neither
  satisfied nor failed; the matrix never concluded. No claim of live re-verification is made for any
  capture here; a fresher authorized read is a pre-execution step (§4 item 4b).
- **Authorized clarification requested (carried from fix-s27 `:46-50`):** whether r5:259 binds C7's
  entry and how completion is evidenced; the decision may not invent a C5 dependency and may not
  declare Phase 5 complete without evidence. Visible in gate 1b below.

## 2. Supersession declaration (extends fix-s27 §2)

This re-issue supersedes, wholesale, every gate, checklist, trigger and status statement in fixes 1–5
— fix 1 `:219–220`, fix 2/3's gate sections, fix 4, and fix-s27 — replacing them with §3–§6 below.
The earlier supersession of fix 4's "settled" verdict stands (it settled in the wrong direction).

## 3. Operative gate table (the only live version — updated row-wise from fix-s27 §3: rows 1, 1b, 5
carry this re-issue's corrections; rows 2–4 and the conjunctive sentence are unchanged)

| # | Gate | Status | Evidence |
|---|---|---|---|
| 1 | Phase 1 release event/evidence (ops-docs §6 entry 1; r5:121-136; `status.md:400-418`) | **UNRESOLVED — not counted met** | Full fix-s27 evidence restored: E6 4/4 accepted under D-007 with raw exit 1 and `gate.passed=false`; evidence commit `336714b`; plans `b2467ac`; annotated tag `v0.2.0` → `b2467ac` (tag object `2e64101f8aee…`, locally re-verified 20:19Z); 12-asset GitHub Release **as recorded** (`status.md:406-408`, `decisions.md:80-85`); Phase-label/applicability dispute open (`status.md` "Phase 0 is released" vs r5 "Phase 1 COMPLETE"). A recorded `v0.2.0` release event therefore exists, yet whether it answers THIS gate remains disputed — neither side resolved here; E6 acceptance alone does not equal a release event for gate purposes |
| 1b | Phase 5 (parity) phase-level prerequisite (r5:259; **not** Phase 6 C5) | **UNRESOLVED / NOT EVIDENCED COMPLETE** | §1: 0 successful parity runs historically (09:35:53Z, historical) and in retained newer captures (12:56Z; 13:57:22Z); criterion 13 blocked, 11 partial |
| 2 | D-001 ruled | **SATISFIED — CLOSED/ACCEPTED** | `decisions.md:6-16,59` |
| 3 | Plan approval + C7/ops-docs review | **PARTIAL** | `decisions.md:63` approves r4; r4:12/r5:15 still say unapproved |
| 4 | P-inputs landed and reviewed (P7/P8/P11/P12) | **LANDED, REVIEW UNCONFIRMED** | files exist; P12 generated 2026-12-11 at `62096dd`, predates release cut |
| 5 | D-003 hold lifted + per-action authorizations | **UNMET** | `decisions.md:26-30`; U1–U10 (`plans/phase6-user-gated-items.md:9-18`) |

All rows are conjunctive; elapsed time never relaxes any of them.

## 4. Pre-execution checklist

1. Gate 1 ruled by an authorized decision (no unilateral resolution).
2. Gate 1b ruled: does r5:259 bind C7? Evidence if it does.
3. Plan approval/review gap resolved (gate 3).
4. P7/P8/P11/P12 inputs re-verified current (gate 4).
   4b. Parity state re-read fresh under authorization (all §1 captures are retained-file re-reads).
5. D-003 hold lifted and per-action authorizations obtained (gate 5).
6. Publishing decision recorded (local-only per D-010/D-011 until authorized).
7. ~~C7 runs only after sibling chunks~~ → **C7 has no sequencing dependency on any sibling chunk**:
   it is an independent DAG branch whose entry is governed solely by the §3 rows (execution-plan
   `:201`; fix-s27 `:35-37,48-50`). It may run before, with, or after them, **if ever**, and never
   writes a file owned by another chunk (§6 boundary).

## 5. Re-evaluation trigger

Re-check every row with dated evidence whenever a decision lands or a parity run concludes. A queued
run is neither failed nor green. Time never satisfies a gate. Every capture quoted here is dated;
any future status report must replace them or state their age.

## 6. Conclusion and status

- C7 is **DEFERRED**. No gate is waived. `docs/release/` does not exist in the worktree (re-verified
  20:21Z, `ls docs/release` → absent) and none of C7's ops-docs outputs exist, so C7 execution has not
  started. **Path-set correction (review #8 §5):** the C7 file set is no longer wholly absent —
  `scripts/doc_drift_sweep.py` now exists (birth 2026-12-20T20:00:24Z, before this file's
  20:03:16Z birth; untracked, `test -f` rc 0 at 20:22Z) as the independently approved **P7-2
  preparatory-tool deliverable under P7-2 ownership**. That is a preparatory handoff, **not** C7
  execution, and its existence satisfies **no** C7 gate; this plan neither edits nor rolls it back.
  The remaining C7-owned paths (`docs/release/{runbook,release-state,ops,README,evidence-index}.md`)
  are not created. Disjoint-file boundary with the handoff made explicit: C7 owns those
  `docs/release/` files; the drift script belongs to P7-2 unless/until C7 and the reviewer agree a
  handoff; C1 owns `docs/README.md`; C2 owns `README.md`; C4 never touches it.
- **Status line (single residual):** DEFERRED — gate 1 UNRESOLVED (not counted met); gate 1b
  UNRESOLVED (Phase 5 not evidenced; newest retained captures still show queue-blocked parity);
  approval/review gap; P-input review; D-003 hold and missing per-action authorizations. Not DONE.

## 7. Change map (review #7 → this re-issue)

| Review #7 required change | Correction here |
|---|---|
| RC1: keep RC1 open; remove invented C1-through-C6 dependency (fix-s27 `:98` vs `:35-37,48-50`, exec-plan DAG) | §1 correction bullet + §4 item 7 rewritten as independence statement; gate 1b stays open |
| RC2: use current Phase 5 evidence; label 10-run figures historical; do not claim blanket live re-verification | §1 historical label + retained newer captures (12:56Z, 13:57:22Z) + explicit no-fresh-read note + checklist 4b; gate 1b row evidence updated accordingly |
| (drift observed this task) | review #7 cites `plans/work-p5-c13-poll-s27.md`; file exists only under `plans/archive/` — recorded in §1, no edit made to the review |

**Corrections from review #8 (`plans/review-phase6-c7-deferred-plan-fix5-s40.md`, sha `6a492ca6053f…`,
CHANGES_REQUESTED — this revision):**

| Review #8 correction | Correction here |
|---|---|
| A: restore full fix-s27 gate-1 evidence (raw E6 result, tag/Release record, label dispute); stop claiming verbatim carriage | §3 heading now "updated row-wise"; row 1 restored in full (E6 raw exit 1 + `gate.passed=false`; `336714b`/`b2467ac`; tag `v0.2.0`→`b2467ac`, object `2e64101f8aee…`; 12-asset Release as recorded; Phase-label dispute), gate 1 kept UNRESOLVED either way; rows 1b/5 carry the intended RC2 and U1–U10 changes; rows 2–4 + conjunctive sentence unchanged |
| B: acknowledge the P7-2 script instead of claiming the whole C7 path set absent | §6 corrected: `docs/release/` + ops-docs outputs absent (verified 20:21Z), but `scripts/doc_drift_sweep.py` exists under P7-2 ownership/handoff (birth 20:00:24Z per review §5 stat; `test -f` rc 0 at 20:22Z); not C7 execution; satisfies no C7 gate; boundary lists the handoff explicitly; no rollback/edit of the P7-2 file |

No source, docs, plan, evidence or git state was changed by this task; only this file was written.

## 8. Evidence (read-only commands run, UTC, results)

| UTC | Command | Result |
|---|---|---|
| 19:57Z | `sed -n '9,11p' plans/review-phase6-c7-latest-status-s27.md` | the two required changes, verbatim (fold-wrapped re-read at 20:00Z) |
| 19:57–19:59Z | `sed -n '28,56p;75,124p' plans/phase6-c7-deferred-plan-fix-s27.md`; `rg -n "Dependency edges" plans/phase6-execution-plan.md` | §1/§3/§4/§5–§7 captured; DAG sentence at exec-plan `:201` |
| 19:57Z | `sed -n '128,147p;174,185p' plans/work-p5-c13-ci-status-s26.md` | 30 runs @12:56Z: 28 queued / 2 failure / 0 success; repo-wide success 0; criterion 13 NOT PROVEN |
| 20:01Z | `sed -n '30,48p' plans/archive/work-p5-c13-poll-s27.md` | §3 live state @13:57:22Z: still queued, 3 h 16 m no movement, repo-wide queue 50 |
| 20:01Z | `ls plans/ \| rg poll`; `rg --files -g "*poll*" .` | no plans/-level poll file; single hit `plans/archive/work-p5-c13-poll-s27.md` |
| 20:01–20:02Z | `sha256sum` (review, fix-s27, poll, ci-status) | `fc48389d908a…` / `78c5968be983…` / `4e5eac5ba971…` / `f3596bb54147…` |
| 20:21Z | `ls docs/release` | absent — C7 ops-docs outputs not created (path-set nuance in §6: the drift script now exists under P7-2 ownership) |
| 20:04Z | `rg -c "C1[-–]C6" plans/phase6-c7-deferred-plan-fix5-s40.md` (bracket form of the acceptance pattern, to avoid this row self-matching) | 0 matches after correction; the removed fix-s27 `:98` claim is quoted only as "C1 through C6", so sequencing-context matches are 0 by construction |
| 20:19Z | `sed -n '81p' plans/phase6-c7-deferred-plan-fix-s27.md`; `sed -n '80,86p' decisions.md`; `git cat-file -t v0.2.0`; `git rev-parse v0.2.0`; `git rev-parse 'v0.2.0^{}'` | full gate-1 evidence line recovered (E6 raw exit 1 + `gate.passed=false`; `336714b`; `b2467ac`; tag→`b2467ac`; 12-asset Release "as recorded" with `status.md:406-408`/`decisions.md:84-85`; label dispute `status.md` "Phase 0 is released" vs r5 "Phase 1 COMPLETE"); locally `v0.2.0` is a tag object `2e64101f8aee…` dereferencing to commit `b2467acacb42…` — no network claim |
| 20:19Z / 20:22Z | `ls -l scripts/doc_drift_sweep.py`; `test -f scripts/doc_drift_sweep.py`; `sha256sum plans/review-phase6-c7-deferred-plan-fix5-s40.md` | script exists (untracked, P7-2 deliverable; birth 2026-12-20T20:00:24Z per review §5 stat; mtime 20:19Z — P7-2 still updating it, so this plan cites the review's stat line rather than a single snapshot); `test -f` rc 0; review sha `6a492ca6053f…` (149 L) |
