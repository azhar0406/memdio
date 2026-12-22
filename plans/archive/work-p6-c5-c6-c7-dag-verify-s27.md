# Phase 6 C5/C6/C7 DAG dependency verification — s27 (read-only)

**Task:** verify that the dependency claims in the latest C5/C6/C7 artifacts (plans, status notes,
reviews) are consistent with the governing DAG in `plans/phase6-execution-plan.md`, and flag every
invented dependency or cross-file/ownership claim.
**Mode:** PLANNING / READ-ONLY. Only this file is written. No plan, doc, source, evidence,
`decisions.md` or Git change; no test, build, validator, benchmark or network call.
**Capture:** 2026-12-18 · `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

| Artifact | Size · sha256 (prefix) · mtime UTC | Role |
|---|---|---|
| `plans/phase6-execution-plan.md` | 22,875 B · `6ee16d972a12…` · 12-17 03:42 | **governing plan** (§4 chunk list, §6 DAG, §8 acceptance) |
| `plans/phase6-c5-execution-checklist-fix3-s24.md` | 19,673 B · `f40f611ab1f3…` · 12-17 07:59 | C5 checklist, APPROVED |
| `plans/phase6-c5-checklist-status-s27.md` | 4,437 B · `fa65520a76a2…` · 12-18 09:07 | C5 status note |
| `plans/phase6-c5-checklist-status-fix-s27.md` | 2,052 B · `62972ec22b57…` · 12-18 09:50 | C5 status fix |
| `plans/phase6-c5-checklist-verify-s27.md` | 3,047 B · `24260be4a569…` · 12-18 09:48 | C5 SHA verify |
| `plans/phase6-c4-c5-residual-s27.md` | 6,986 B · `b0078948819e…` · 12-18 09:36 | C4/C5 reconciliation (reviewed APPROVED) |
| `plans/phase6-c6-execution-checklist-fix-s27.md` | 4,748 B · `f2b4fea545e8…` · 12-18 09:05 | C6 checklist fix |
| `plans/phase6-c7-deferred-plan-fix-s27.md` | 7,989 B · `78c5968be983…` · 12-18 08:43 | C7 plan fix 5 |
| `plans/phase6-c7-latest-status-s27.md` | 6,496 B · `8d5bb71b2f3b…` · 12-18 09:32 | C7 status note |
| `plans/review-phase6-c7-latest-status-s27.md` | 2,157 B · `fc48389d908a…` · 12-18 09:59 | review of the C7 status (CHANGES_REQUESTED) |
| `plans/review-phase6-c7-deferred-plan-fix3-s24.md` | 2,489 B · `c7acd63b7d65…` · 12-17 09:17 | operative C7 substantive review (CHANGES_REQUESTED, 3 RCs) |
| `plans/work-p6-readiness-gate-table-s24.md` | 24,006 B · `9a107d3bdb76…` · 12-17 08:26 | prior per-chunk readiness audit |
| `plans/work-p6-blocker-matrix-s27.md` | 2,804 B · `7977acf664e3…` · 12-18 09:52 | s27 blocker matrix with a DAG summary |

---

## 0. Verdict

**Dependency claims are consistent with the governing plan in 5 of 6 places, and wrong in one
decisive place:** `plans/phase6-c7-deferred-plan-fix-s27.md:98` states "C7 runs only after C1–C6",
which the governing plan explicitly denies (`phase6-execution-plan.md:189,191,222`) and which the
operative C7 review already forbade ("without inventing a C5 dependency",
`plans/review-phase6-c7-deferred-plan-fix3-s24.md:7`). It is the same class of defect the C7 status
review caught at 09:59 (`plans/review-phase6-c7-latest-status-s27.md:9`); this verification
independently reproduces it and adds two further dependency-adjacent inventions in the C6 fix.

Findings, by severity:

| # | Severity | Finding | Location |
|---|---|---|---|
| F1 | **High** | Invented dependency: C7 serialized behind C1–C6 | `phase6-c7-deferred-plan-fix-s27.md:98` |
| F2 | **High** | Ownership inverted: "C6 cannot authorize patches for `scripts/check_relative_links.py`", although the governing plan assigns that checker edit to **C6** | `phase6-c6-execution-checklist-fix-s27.md:11-12` vs `phase6-execution-plan.md:263` |
| F3 | Medium | C5 file set cited as settled while the plan names **two** summary targets (flat and `phase0/`); the C5 checklist itself calls the conflict unresolved | `phase6-c5-checklist-status-s27.md:54` vs `phase6-execution-plan.md:92,140,175`; `phase6-c5-execution-checklist-fix3-s24.md:27` |
| F4 | Medium | False cross-file claim: "these failures are duplicated in the source snapshot" — the snapshot tree contains **0** `.cao-tasks` paths | `phase6-c6-execution-checklist-fix-s27.md:24` |
| F5 | Low | "All three operative RCs are answered / no new fix report is needed" while the invented dependency and stale evidence are open | `phase6-c7-latest-status-s27.md:33-43` |
| F6 | Low | Citation ranges that do not delimit the chunk they are cited for (`:160–185`, `:171–205`, `phase6-user-gated-items.md:5-13`) | C5/C6/C7 docs |
| F7 | Low | Four different baselines for the same acceptance gate (86 / 172 / 344 / 360 FAIL) | §5 below |

The governing plan is **not** clean either: it contains three internal contradictions (F2's parent,
the flat-vs-`phase0` audit-trail path, and a filename typo) plus a stale §8 baseline. Those must be
reconciled by an authorized amendment; no chunk doc can settle them unilaterally.

---

## 1. Governing DAG (authoritative text)

| Edge / rule | Source | Verbatim substance |
|---|---|---|
| C1, C2, C3 independent, parallel | `:147` | "Chunks C1, C2, C3 are independent and may run **in parallel**; C4 → C5 → C6 are sequential gates; C7 is gated on a user/E6 decision" |
| C4 ← C1, C2, C3 | `:171` | "**Dependencies:** C1, C2, C3." |
| C5 ← C1, C2, C3, C4 | `:177` | "**Dependencies:** C1, C2, C3, C4." |
| C6 ← C1…C5 | `:183` | "**Dependencies:** C1, C2, C3, C4, C5." |
| C7 ← phase-level gates only | `:189` | "gated on Phase 1 release + D-001 resolved + plan approval + sibling inputs landed/reviewed + planning-only hold lifted; **independent DAG branch (does not depend on C1–C6**, but never touches C1–C6 files)" |
| DAG edges + disjointness | `:191` | "`C1 → C4`, `C2 → C4`, `C3 → C4`, `C4 → C5 → C6`; `C7` branches off the master schedule, gated separately" |
| Rounds | `:218-222` | Round 1 = C1/C2/C3; R2 = C4; R3 = C5; R4 = C6; "**C7** runs only after a user ruling + E6 release" |
| File sets | `:151,157,163,169,175,181,187` | C5 = `plans/reference-manifest.txt` + consolidation summary; C6 = **none** (verification note only on failure); C7 = `docs/release/*` + `scripts/doc_drift_sweep.py` |

Three internal contradictions inside that same plan (root causes of F2/F3):

1. **C5 audit-trail path.** `:175` names `plans/archive/CONSOLIDATION-SUMMARY.md`; `:140` names
   `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`; migration rows `:91` (update flat) and `:92`
   (create `phase0/`) authorise **both**. Live: flat exists (`plans/archive/CONSOLIDATION-SUMMARY.md`,
   draft), `phase0/` absent.
2. **C6 read-only vs C6 checker edit.** `:181` gives C6 no file set; `:263` assigns the remediation
   itself: "**C6 (verification engineer)** — checker-config tweak | Add `"venv"` to `SKIP_DIRS` in
   `scripts/check_relative_links.py`", and `:276` makes that edit a precondition of the exit gate.
   `plans/work-p6-readiness-gate-table-s24.md:223-227` already records that no approved
   "remediation-first scope/owner/order amendment" exists.
3. **C1 filename typo.** `:59,82` write `docs/history/mepio-complete-plan.md`; `:151` writes
   `memdio-complete-plan.md`. Live: the file is `docs/history/memdio-complete-plan.md`; neither name
   exists at repo root. This is the "naming discrepancy" C5/C1 docs hold open
   (`phase6-c5-execution-checklist-fix3-s24.md:23-26`).

---

## 2. Claim-by-claim verification

| # | Claim (live file:line) | Governing check | Verdict |
|---|---|---|---|
| 1 | C5 depends on **C1, C2, C3, C4** — `phase6-c5-checklist-status-s27.md:52-53` | `:177` | **CORRECT** (cite range `:171–205` is loose: the C5 block is `:173-177`) |
| 2 | C5 file set = `plans/reference-manifest.txt` + `plans/archive/CONSOLIDATION-SUMMARY.md` — `:54` | `:175` ✓ but `:92` + `:140` add `phase0/`; `phase6-c5-execution-checklist-fix3-s24.md:27` calls the flat-vs-phase0 path **unresolved** | **SELECTIVE (F3)** — one branch of a conflict presented as settled |
| 3 | Same C5 dependency, "`plans/phase6-execution-plan.md:171–205`" — `phase6-c4-c5-residual-s27.md:94` | `:177` | **CORRECT substance / loose cite (F6)**; the doc is otherwise APPROVED (`review-work-p6-c4-c5-residual-s27.md:3`) |
| 4 | C6 "must be executed **after** the completion of C1, C2, C3, C4, and C5" — `phase6-c6-execution-checklist-fix-s27.md:10` | `:183` | **CORRECT** |
| 5 | C6 "strictly read-only … no edit authority", citing `:160–185` — `:7` | `:181` allows a verification note **only if a check fails**; `:167-171` (C4) is inside the cited range, `:179-183` is C6 | **OVERSTATED** and self-contradicted by its own `:91` ("A verification note is written", unconditional) |
| 6 | "C6 **cannot** authorize patches for `scripts/check_relative_links.py`… Those are the responsibility of the specific Ch[unk]" — `:11-12` | `:263` assigns that exact edit to **C6**; `:103` says "Chunk C6 (and C1/C3) run it" | **INVENTED / contradicts governing plan (F2)** |
| 7 | "Any change to the checker's logic (Patch A) … must be explicitly authorized by the Supervisor" — `:12`, and `:88` "the approved `scripts/check_relative_links.py` (Patch A applied)" | no Supervisor-patch authority exists in the plan; Patch A is unapplied and unowned (`work-p6-readiness-gate-table-s24.md:228-230`) | **UNSOURCED precondition** (adjacent to F2) |
| 8 | "These failures are duplicated in the source snapshot (`phase5-results/source-snapshot-final-s24/`)" — `:24` | snapshot tree: 0 paths matching `*cao-tasks*`; live `.cao-tasks/` exists at repo root only | **FALSE (F4)** |
| 9 | Baseline "7,285 Markdown files, OK=531 WARN=0 FAIL=360" — `:21` | live 12-18 09:45Z capture: **7,351** files, 891 links, `OK=531 WARN=0 FAIL=360` (`/home/node/tmp/opencode/p6-ruling-s27/live.out`) | counts **reproduce**; file count stale (see §5) |
| 10 | "C7 runs only after C1–C6, if ever, and never touches their files" — `phase6-c7-deferred-plan-fix-s27.md:98` | `:189` "does not depend on C1–C6"; `:191` "branches off the master schedule"; `:222` only user ruling + E6 | **INVENTED DEPENDENCY (F1)** |
| 11 | "C7's independence does not decide it. `phase6-execution-plan.md:191` makes C7 a separate branch from C1–C6" — `fix-s27:35-37`; same in `phase6-c7-latest-status-s27.md:50`, `work-p6-readiness-gate-table-s24.md:250`, `work-p6-blocker-matrix-s27.md:56` | `:189,191,222` | **CORRECT** — five documents state independence; only one line contradicts all of them |
| 12 | C7 gate 1b = "Phase 5 (parity) phase-level prerequisite (r5:259; **not** Phase 6 C5)" — `fix-s27:28-31,82` | `phase-plan-r5.md:259` quoted verbatim ("… **and** Phase 5 complete"); `:173-177` is Phase 6 C5 | **CORRECT** (this is the fix for the RC1 confusion) |
| 13 | C7 file set = `docs/release/{runbook,release-state,ops,README,evidence-index}.md` + `scripts/doc_drift_sweep.py`, "not yet created" — `fix-s27:107-109`, `status:57` | `:187`; live: `docs/release/` **absent**, `scripts/doc_drift_sweep.py` **absent** | **CORRECT**, verified live |
| 14 | "No new fix report is needed … all three operative RCs mapped" — `phase6-c7-latest-status-s27.md:33-43` | contradicted by F1 and by the superseded 10-run evidence (review RC2) | **INCORRECT (F5)** |
| 15 | Review's own dependency claim ("remove the newly invented C1–C6 dependency", citing `:189-191`) — `review-phase6-c7-latest-status-s27.md:9` | `:189-191` | **CORRECT** |
| 16 | Review's RC2 evidence citations — `review-…-s27.md:11` → `work-p5-c13-ci-status-s26.md:128-147` (30 runs: 28 queued, 2 failed, **0 success**) and `work-p5-c13-poll-s27.md:38-45` (tip queued 3 h 16 m) | both reproduce live, line for line | **CORRECT** — the review is not inventing evidence |
| 17 | "U1–U5 (`phase6-user-gated-items.md:5-13`)" — `fix-s27:86` | U1–U5 rows are at `:9-13`; `:5-8` are header/rule | **CORRECT substance / off-by-four cite (F6)** |
---

## 3. File-set / ownership cross-check (the "never touches their files" property)

The DAG is only safe if it also holds that no chunk writes another chunk's files. Checked against
the seven file sets at `phase6-execution-plan.md:151,157,163,169,175,181,187`:

| Chunk | Governing file set (`:`) | Live reality | Consistent? |
|---|---|---|---|
| C1 | `docs/README.md` (new) + 4 leaf moves → `docs/history/legacy-plans/` (`:151`) | all 4 source files exist under `docs/history/`; `legacy-plans/` absent | yes, but `:59,82` spell the 4th `mepio-…` (typo) |
| C2 | `GEMINI.md`, `memdio-issues.md`, `README.md` L18–26 only (`:157`) | all present | yes |
| C3 | `plans/README.md` (new) + leaf moves into `plans/archive/` (`:163`) | `plans/archive/` exists (1 file) | yes |
| C4 | `plans/phase-plan.md` via supersession addendum + any kept-live doc with a stale claim, **never** `README.md` (`:169`) | both present | yes |
| C5 | `plans/reference-manifest.txt`, `plans/archive/CONSOLIDATION-SUMMARY.md` (`:175`) | manifest **absent**; summary exists at the **flat** path only | **conflict** (F3) |
| C6 | **none** — read-only, note only if a check fails (`:181`) | — | **conflict** with `:263`/`:276` (F2) |
| C7 | `docs/release/{runbook,release-state,ops,README,evidence-index}.md` + `scripts/doc_drift_sweep.py` (`:187`) | `docs/release/` **absent**; `scripts/doc_drift_sweep.py` **absent** | yes (nothing created yet) |

Two ownership statements in the s27 corpus are therefore wrong in a way that matters:

1. `phase6-c6-execution-checklist-fix-s27.md:11-12` asserts C6 "cannot authorize patches for
   `scripts/check_relative_links.py`" and that such edits belong to "the specific Ch[unk]". The
   governing plan hands exactly that edit to C6 (`:263`, restated at `:266`), and `:181`'s read-only
   rule is about *doc* files, not the checker. The same document then contradicts itself: `:91`
   requires "A verification note is written" unconditionally, while `:7`/`:181` allow one **only if a
   check fails**.
2. `phase6-c5-checklist-status-s27.md:53-54` presents the C5 file set as settled while
   `phase6-execution-plan.md:92` creates `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` and `:140`
   names that `phase0/` path as the audit-trail target, and the approved C5 checklist itself lists the
   flat-vs-`phase0` path as unresolved (`phase6-c5-execution-checklist-fix3-s24.md:27`).

Neither of these is invented from nothing — both are shadows of *real* contradictions in the
governing plan (§1). The defect is that a chunk document resolved them unilaterally instead of
reporting them as an amendment request; an approved remediation-first amendment does not exist
(`plans/work-p6-readiness-gate-table-s24.md:223-227`).

---

## 4. Claims that are correct and should not be "fixed"

Verification is only useful if it clears the accurate claims too. These reproduce exactly:

- **C5 dependency** C1/C2/C3/C4 (`phase6-c5-checklist-status-s27.md:52-53`,
  `phase6-c4-c5-residual-s27.md:94`) = `phase6-execution-plan.md:177`. Correct.
- **C6 dependency** C1…C5 (`phase6-c6-execution-checklist-fix-s27.md:10`) = `:183`. Correct.
- **C7 independence** (`phase6-c7-deferred-plan-fix-s27.md:35-37`, `phase6-c7-latest-status-s27.md:50`,
  `work-p6-readiness-gate-table-s24.md:250`, `work-p6-blocker-matrix-s27.md:56`) = `:189,191,222`.
  Five documents agree with the plan; exactly one line (`fix-s27:98`) contradicts them. The correct
  fix is to delete that line, not to weaken the five.
- **C7 gate 1b = Phase 5 parity, not Phase 6 C5** (`fix-s27:28-31,82`, quoting `phase-plan-r5.md:259`
  "… **and** Phase 5 complete"). This is precisely the RC1 correction from
  `plans/review-phase6-c7-deferred-plan-fix3-s24.md:7`, and it is now right.
- **Review evidence** in `review-phase6-c7-latest-status-s27.md:11` (30 runs / 28 queued / 2 failed /
  0 success; tip queued 3 h 16 m) reproduces line for line from
  `work-p5-c13-ci-status-s26.md:128-147` and `work-p5-c13-poll-s27.md:38-45`.
- **C7 file set** "not yet created" (`fix-s27:107-109`) is literally true on disk.

The remaining medium/low findings are citation hygiene, not dependency errors: `:160–185` cited for
C6 covers C4 and part of C6 (`:179-183`) — the C6 block is `:179-183`; `:171–205` cited for C5
covers four chunks; `phase6-user-gated-items.md:5-13` cited for U1–U5 where the rows are `:9-13`.

---

## 5. One acceptance gate, four different baselines (F7)

Every C5/C6/C7 document quotes a FAIL count for the same `--strict` gate, and no two agree:

| Value | Source | What it actually is |
|---|---|---|
| **86** | `phase6-execution-plan.md:270` ("FAIL delta = 0 vs 86 baseline") | the **plans** subset of 344, not a total |
| **172** | `phase6-c5-execution-checklist-fix3-s24.md:20` | an earlier capture (`OK=264`), superseded |
| **344** | `work-p6-readiness-gate-table-s24.md:223`, `phase6-c2-disposition-analysis-fix3-s24.md:565` (`OK=528`, "258 archive / 86 plans") | 12-17 07:52–07:55Z capture |
| **360** | `phase6-c6-execution-checklist-fix-s27.md:21`; live 12-18 09:45Z run `/home/node/tmp/opencode/p6-ruling-s27/live.out` | the current total |

`phase6-c2-q1-gemini-options-fix-s24.md:221` already states the rule that resolves this: a FAIL count
is "a capture-time observation, not the current result". Since 344 = 258 archive + 86 plans, the
plan's 86 is a *subset denominator*, so "FAIL delta = 0 vs 86" is not comparable to any other number
in the table. C6's acceptance criterion should name the command, the UTC and the exact finding-set
partition, not a bare integer.

Also stale in the same document: `phase6-c6-execution-checklist-fix-s27.md:21` says "Scanned 7285
Markdown files"; the live count is **7,351** (891 links). The OK/WARN/FAIL triple still reproduces
(531/0/360) — the file count moved because files were added, not because the capture was fabricated.

---

## 6. Read-only statement and what this verification does not do

No file was created or modified except this report. No plan, doc, source, evidence, `decisions.md` or
Git write; no test, build, validator, benchmark or network call. All citations were read from the
worktree at HEAD `e1b9066`; the one live checker capture used
(`/home/node/tmp/opencode/p6-ruling-s27/live.out`, 12-18 09:45Z) was produced in an earlier session
and is cited, not re-run.

This report does **not** authorize any change, does not settle the three governing-plan
contradictions, and does not execute C5, C6 or C7. Its scope is the dependency/ownership claims only.
The single actionable conclusion is narrow: **`plans/phase6-c7-deferred-plan-fix-s27.md:98` must be
removed and `plans/phase6-c6-execution-checklist-fix-s27.md:11-12` restated** before either document
can be approved against `plans/phase6-execution-plan.md`.
