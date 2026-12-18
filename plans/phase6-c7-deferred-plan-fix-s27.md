# Phase 6 — C7 deferred plan, fix 5 (s27)

**Task:** resolve every CHANGES_REQUESTED item of
`plans/review-phase6-c7-deferred-plan-fix3-s24.md` (substance identical to
`plans/review-phase6-c7-deferred-plan-fix2-s24.md` revision B) against the
current plan `plans/phase6-c7-deferred-plan-fix4-s24.md`.
**Mode:** planning only, read-only. No docs/source/evidence/plan edit except this
file; no git mutation; no benchmark; no network read (facts are file content or
local git objects). C7 is **not** executed and stays **DEFERRED**.

## 0. Provenance and review chain (live-verified)

| # | Path | State today | Durable reference |
|---|---|---|---|
| 1 | `plans/review-phase6-c7-deferred-plan-s24.md` | CHANGES_REQUESTED, 4 RCs | tracked |
| 2 | `plans/review-phase6-c7-deferred-plan-fix-s24.md` | **APPROVED** | tracked at HEAD |
| 3 | `plans/review-phase6-c7-deferred-plan-fix2-s24.md` rev A | CHANGES_REQUESTED, 2 RCs | `2ec4c70` (2026-12-17 08:35:29Z, ancestor of HEAD) |
| 4 | same path, rev B = current file (13 L, md5 `b5a30d410f04858e917c66fadc1e45d0`) | CHANGES_REQUESTED, 3 RCs | `fba1087` (09:15:46Z); `git show fba1087:…` has the same md5 |
| 5 | `plans/review-phase6-c7-deferred-plan-fix3-s24.md` | CHANGES_REQUESTED, 3 RCs (same substance as #4) | `247412e` (09:33:19Z) |
| 6 | `plans/phase6-c7-deferred-plan-fix4-s24.md` (436 L) | plan under repair, **UNREVIEWED** (no `review-…-fix4-s24` exists) | tracked; a 432-line version is byte-identical in `a10cb34` |

The named `…-fix-s24.md` review (#2) is APPROVED and certifies only that fix 1
resolved #1's four RCs. The operative requirements are #4/#5. No item is
claimed closed here; closure is the reviewer's verdict.

## 1. RC1 — the Phase 5 prerequisite (review #5 RC1)

- **Separation.** Phase 5 = Rust/Python parity hardening, a *phase-level*
  prerequisite (`plans/phase-plan-r5.md:230-250`). Phase 6 chunk C5 = audit-trail
  scribe (`plans/phase6-execution-plan.md:173-177`). They are distinct; fix 2's
  "C5 is Phase 5" and fix 3's "C5 lives in Phase 5" (`fix3:85`) are withdrawn.
- **The clause.** `plans/phase-plan-r5.md:259` reads: "Entry (matching edge 9):
  Phase 1 ends at the release cut **or the release scope is explicitly
  declined** (OQ-7) — **and** Phase 5 complete."
- **C7's independence does not decide it.** `phase6-execution-plan.md:191` makes
  C7 a separate branch from C1–C6; that says nothing about the phase-level
  clause. Neither statement entails the other.
- **Evidence, captured 2026-12-17T09:35:53Z** (unauth. REST, `parity.yml`,
  branch `phase5-parity`): 10 runs, **0 successful**, 9 queued, 1 failed
  (`8a16bade`, 2026-12-12). Criterion 13 BLOCKED/NOT GREEN
  (`work-p5-c13-status-fix-s24.md`, 07:49Z); criterion 11 PARTIAL 3/8
  (07:59Z). r5's checklist `:245` still says MSRV 1.79.0 while the approved pin is
  1.85.0 (`memdio-rs/rust-toolchain.toml`, vote `v1797491336`; `dfdef82`).
- **Status:** "Phase 5 complete" is **UNRESOLVED / NOT EVIDENCED** — not
  satisfied, not failed (the matrix never concluded).
- **Authorized clarification requested:** whether r5:259 binds C7's entry, and
  if so how completion is evidenced (the 16 `phase5-exit-criteria.md` items with
  r5's checklist corrected to 1.85.0); or, if not, why C7's C1–C6 independence
  covers the phase-level clause. The decision may not invent a C5 dependency and
  may not declare Phase 5 complete without evidence.
- **Visible in the operative gate** (row 1b of §3), in the checklist and in the
  status line.

## 2. RC2 — the whole inherited gate replaced consistently

**Supersession declaration.** This fix supersedes, wholesale, every gate,
checklist, trigger, conclusion and residual-status statement in fixes 1–4,
including fix 1 `:219–220` status line, fix 2's and fix 3's gate sections, and
fix 4 §2.5/§3 where it differs below. No inherited wording remains operative.

- **E6, stated exactly.** Four runs were **ACCEPTED under D-007** with raw
  exit 1 and `gate.passed=false` (`phase-plan-r5.md:131,144`;
  `decisions.md:60`). They were **not** raw PASS. ops-docs `:186` ("E6 four runs
  PASS") and `:95`/`:59` (pass = exit 0 ∧ gate.passed) are **stale** and flagged
  for authorized reconciliation.
- **Release branch.** No mandatory new release is asserted. If the authorized
  decision rules the existing record is not Phase 1 evidence, it must first
  determine the applicable entry rule and acceptable evidence, or separately
  approve a new act; `v0.2.0` (annotated tag, object
  `2e64101f8aee52457fc71c81962aa1258fa443c4`, dereferences to `b2467ac`) is not
  reused without approval. r5's **conditional release-scope-declined** alternative
  (OQ-7) is preserved.
- **Disputed gate wording.** The Phase 1 release/evidence gate is described as
  **UNRESOLVED — not counted met**. The "inapplicable" wording of fixes 2–4 is
  withdrawn (it settled the dispute in the opposite direction).

## 3. Operative gate table (the only live version)

| # | Gate | Status | Evidence |
|---|---|---|---|
| 1 | Phase 1 release event/evidence (ops-docs §6 entry 1; r5:121-136; `status.md:400-418`) | **UNRESOLVED — not counted met** | E6 4/4 accepted under D-007 (raw exit 1, `gate.passed=false`); evidence `336714b`; plans `b2467ac`; tag `v0.2.0` → `b2467ac` (locally verified); 12-asset Release **as recorded** (`status.md:406-408`, `decisions.md:84-85`). Phase label disputed: `status.md` "Phase 0 is released" vs r5 "Phase 1 COMPLETE". |
| 1b | Phase 5 (parity) phase-level prerequisite (r5:259; **not** Phase 6 C5) | **UNRESOLVED / NOT EVIDENCED COMPLETE** | §1: 0 green parity runs (09:35:53Z); criterion 13 blocked, 11 partial; MSRV checklist stale. |
| 2 | D-001 ruled | **SATISFIED — CLOSED/ACCEPTED** | `decisions.md:6-16,59` |
| 3 | Plan approval + C7/ops-docs review | **PARTIAL** | `decisions.md:63` approves r4; r4:12/r5:15 still say unapproved |
| 4 | P-inputs landed and reviewed (P7/P8/P11/P12) | **LANDED, REVIEW UNCONFIRMED** | files exist; P12 generated 2026-12-11 at `62096dd`, predates release cut |
| 5 | D-003 hold lifted + per-action authorizations | **UNMET** | `decisions.md:26-30`; U1–U5 (`phase6-user-gated-items.md:5-13`) |

All rows are conjunctive; elapsed time never relaxes any of them.

## 4. Pre-execution checklist

1. Gate 1 ruled by an authorized decision (no unilateral resolution).
2. Gate 1b ruled: does r5:259 bind C7? Evidence if it does.
3. Plan approval/review gap resolved (gate 3).
4. P7/P8/P11/P12 inputs re-verified current (gate 4).
5. D-003 hold lifted and per-action authorizations obtained (gate 5).
6. Publishing decision recorded (local-only per D-010/D-011 until authorized).
7. C7 runs only after C1–C6, if ever, and never touches their files.

## 5. Re-evaluation trigger

Re-check every row with dated evidence whenever a decision lands or a parity run
concludes. A queued run is neither failed nor green. Time never satisfies a gate.

## 6. Conclusion and status

- C7 is **DEFERRED**. No gate is waived. `docs/release/` does not exist in the
  worktree (verified), so C7's file set (`docs/release/{runbook,release-state,ops,README,evidence-index}.md`
  + `scripts/doc_drift_sweep.py`) is not yet created.
- **Status line (single residual):** DEFERRED — gate 1 UNRESOLVED (not counted
  met); gate 1b UNRESOLVED (Phase 5 not evidenced); approval/review gap; P-input
  review; D-003 hold and missing per-action authorizations. Not DONE.

## 7. Change map (review #5 → this fix)

| Review #5 RC | Correction |
|---|---|
| RC1 Phase 5 prerequisite | §1 (separation, r5:259 clause, live parity evidence 09:35:53Z, authorized-clarification request, gate 1b) |
| RC2 whole inherited gate | §2 (wholesale supersession incl. fix1:219), §3 (operative table), §4, §5, §6 |
| RC3 provenance / closure map | §0 (review chain by content and commit; APPROVED #2 distinguished from #4/#5; no closure claimed) |

No source, docs, plan, evidence or git state was changed by this task; only this
file was written.

