# P6 C2 — latest state: Q1/Q2/Q5 and required user decisions (s26)

**Task:** consolidate the latest Q1/Q2/Q5 state and user decisions with citations.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no benchmark, no network.
**Cutoff:** 2026-12-17 **14:08:54–14:09:33Z** · branch `phase5-parity` · HEAD `e1b9066`
(`git rev-parse HEAD`). Every verdict/timestamp below is capture-bound; the tree is under
concurrent authoring and shifts between runs.

## 1. Headline

C2 remains **BLOCKED, user-gated**: no Q1/Q2/Q5 ruling exists in `decisions.md` (206 lines at
cutoff; `status.md:1350` records the same finding at 13:26Z, and this task re-verified the tail
13:26→14:09Z — only Phase-5-era entries `v1797482289/…345/…336` exist). A consolidated
**decision package** for the user was logged at `status.md:1403` (14:03Z: "Q1 GEMINI (A
retire-absent vs B banner stub), Q2 memdio-issues (A keep root vs B move to docs/history), Q5
README perf …"). Since the 12:52 readiness snapshot, one material change landed: the **Q5
execution-plan draft fix (s26) is APPROVED**.

## 2. Q1 — GEMINI retire

- **Live state:** `GEMINI.md` absent (no-op removal); Q1 contributes zero link-gate failures,
  but the repo-wide strict gate is red (per `work-p6-c1-gate-facts`/readiness-fix evidence: exit
  2, FAIL=359, unchanged aggregates at 13:40Z).
- **Plan:** `plans/phase6-c2-q1-execution-plan-draft-s25.md:4` — "**Status: `BLOCKED` (Pending
  explicit user ruling)**"; `:17` — "**NO EXPLICIT USER RULING** has been made. The status
  remains 'Recommendation' (Option A) until a formal decision is recorded."
- **Gate wording to answer:** `plans/phase6-c2-rulings-brief.md:39–52` — Q1 Option A (strict:
  keep only `AGENTS.md`) vs Option B (lenient: keep `GEMINI.md` legacy pointer); "documented
  recommendation (not a ruling)" = Option A (consolidation plan L125).
- **Review state:** `review-phase6-c2-q1-gemini-options-s24.md` CHANGES_REQUESTED (07:50:26);
  `review-p6-c2-q1-final-note-s24.md` **APPROVED** (09:09:39) — analysis, not a ruling.
  `phase6-c2-q1-execution-plan-draft-s25.md` (11:47:30): **still unreviewed** at cutoff (no
  matching review file in the `review-*c2*` glob).

## 3. Q2 — memdio-issues placement

- **Approved options analysis:** `review-phase6-c2-q2-memdio-issues-options-fix3-s24.md`
  **APPROVED** (08:54:40); final note `review-p6-c2-q2-final-note-s24.md` **APPROVED** (08:47:50);
  recheck **APPROVED** (08:14:30); prep-fix `review-work-p6-c2-q2-fix3-prep-fix-s24.md`
  **APPROVED** (11:40:41).
- **Open chain:** original execution-plan draft `review-phase6-c2-q2-execution-plan-draft-s24.md`
  **CHANGES_REQUESTED** (11:43:49; four RCs: active-instruction/ownership gap, link-verification
  gate, baseline/inbound claims, status write/verification). Its fix
  `phase6-c2-q2-execution-plan-draft-fix-s24.md` (11:49:29, "corrected Option A execution-plan
  draft … Q2 remains an **open user decision**") was **unreviewed** at cutoff — no
  `review-…q2-execution-plan-draft-fix…` file exists yet.
- **Gate wording:** `phase6-c2-rulings-brief.md:84–98` — Option A keep at root (no change),
  Option B `git mv memdio-issues.md docs/history/` + update 8 refs.

## 4. Q5 — README perf-table banner

- **Live README:** `README.md` 353 lines / 13,663 B / sha256 `0ecf3e35…`, mtime **2026-12-16
  12:27:45Z** — **no `UNVERIFIED` string** (grep count 0). The banner is **not implemented**;
  any claim that it is (the old `work-p6-c2-live-verify-s25.md` §3 claim) was already flagged
  DEFECT by `work-p6-c2-live-verify-check-s26.md:21–29` and the 13:16:44Z CHANGES_REQUESTED
  review of the live-verify note.
- **Plan chain CLOSED-LOOP for planning (but not for execution):** draft s25 review
  **CHANGES_REQUESTED** (13:26:00) → **`review-phase6-c2-q5-execution-plan-draft-fix-s26.md`
  APPROVED** (13:51:30; the placement defect fixed back to the approved in-window L19/L20
  insertion, "single insertion point restored").
- **What approval does NOT do:** `work-p6-c2-q5-state-s26.md` (13:44:51) "Decision boundary":
  the approval approves the **analysis/checklist**, not the edit; Option B remains "a
  recommendation pending the Q5 user decision" (`phase6-c2-q5-perf-table-options-fix-s24.md:11–17,
  217`); the governing execution plan marks the choice a user decision
  (`plans/phase6-execution-plan.md:201`). Expected edit when authorized: pure insertion
  `5 0` numstat → README 358 lines, new hash.
- **Gate wording:** `phase6-c2-rulings-brief.md:119–136` — Option A verify-by-benchmark vs
  Option B banner blockquote.

## 5. Decisions still required from the user (C2)

| Ruling | Question (brief cites) | Status at cutoff |
|---|---|---|
| **Q1** | strict retire vs lenient pointer (`rulings-brief.md:39–52`) | no entry in `decisions.md` → C2 Q1 BLOCKED |
| **Q2** | keep root vs move (`rulings-brief.md:84–98`) | no entry; fix draft also awaits its own review |
| **Q5** | verify vs banner (`rulings-brief.md:119–136`) | no entry; approved fix-plan ready to execute once ruled |

Cross-ruling notes (`rulings-brief.md:164–170`): all three gate **only C2**; C1/C3 may proceed in
parallel; none touches frozen `docs/releases/phase0/*`; none re-introduces the D-007 1.3x claim.
Recording a ruling is a **write** to `decisions.md` — out of scope here; nothing was inferred on
the user's behalf.

## 6. Census method (time-bound)

Verdicts: first `CHANGES_REQUESTED|APPROVED|BLOCKED` marker of each `plans/review-*c2*.md`
(39 files at 14:08:54Z, incl. 5 Phase-5 `p5-c2*` files: rerun-fix2 **APPROVED** 07:50:56,
snapshot-evidence **APPROVED** 06:53:24, byte-parity-s25 **APPROVED** 13:04:23, ci-cells-plan CR
07:08:47, rerun-s23 CR — Phase-5 criterion 2 items, separated from Phase-6 C2 above); mtimes via
`stat`; README facts via `grep`/`stat`/`sha256sum`/`wc`. Snapshot copies under
`phase5-results/source-snapshot*/` excluded. No approval here authorizes any execution.
