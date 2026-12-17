# Phase 6 Execution Sequence Audit — session 24, FIX2

**Date:** 2026-12-17 · **Mode:** READ-ONLY audit; no source edit, no Git-mutating command,
no file move, no benchmark.
**Owns / writes:** this file only.
**Purpose:** second revision of `plans/work-phase6-execution-sequence-s23.md`, addressing every
required change in `plans/review-phase6-execution-sequence-s24.md` (verdict CHANGES_REQUESTED)
and superseding `plans/work-phase6-execution-sequence-fix-s24.md` where that draft is stale or
incomplete. The high-level DAG (`C1/C2/C3 → C4 → C5 → C6`, with C7 on a separately gated branch)
was confirmed correct by the review and is retained; readiness labels and gates are corrected
below. A review-to-fix map is in **§9**.

**Primary sources (exact, read-only; live state captured 2026-12-17):**
- `plans/phase6-execution-plan.md` (sha256 `6ee16d972a12d09082b8b4f1c2537227e298abb8f47f1eada70ecb5077fc3860`)
  — §3 gates 1–6 (lines **133–141**), §4 chunks C1–C7 (**145–191**), §5 user decisions
  (**195–205**), §6 DAG (**209–222**). Note that the plan's own C6 row (180–182) is read-only
  terminal and its C3 row (163–164) is leaf moves only.
- `plans/review-phase6-execution-sequence-s24.md` — required changes 1–4 and "Verified portion".
- `plans/phase6-link-baseline-s23.md` — strict-gate semantics (**37–46**), C3/C6 ownership
  (**216–252**), baseline `OK=132 WARN=0 FAIL=86`, exit 2, absolute gate **blocked**.
- `plans/review-p6-link-baseline-recheck-s24.md` — recorded re-run `OK=264 WARN=0 FAIL=172`,
  exit 2 (includes one snapshot tree; the review's classification is 85 `.cao-tasks` targets
  plus one typo per tree, not 86 task targets per tree).
- `plans/review-phase6-c6-checker-fix-prep-s23.md` — prep **APPROVED** (Patch A/B draft only;
  not applied; segment-membership vs root-only is an open design choice).
- `plans/review-phase6-c6-execution-checklist-s24.md`,
  `plans/review-phase6-c6-test-matrix-fix-s24.md` — **CHANGES_REQUESTED**.
- `plans/review-phase6-c3-prep-fix-s24.md` and `plans/review-phase6-c3-live-inventory-fix-s24.md`
  — prep and live-inventory documents **APPROVED** as documents only; no approved frozen move
  manifest exists. `plans/review-phase6-merge-map-fix4-s24.md` and
  `plans/review-p6-c3-recount-s24.md` are **CHANGES_REQUESTED**; the merge map still ends at §4.
- `plans/review-phase6-c4-prep-fix-s23.md` — prep **APPROVED**, but its execution gates
  (supervisor decisions / execution-plan amendments) remain open; see §3.
- `plans/review-phase6-c5-prep-fix-s24.md`,
  `plans/review-phase6-c5-contingency-audit-s24.md`,
  `plans/review-phase6-c5-execution-checklist-fix-s24.md` — all **CHANGES_REQUESTED**;
  `plans/phase6-c5-execution-checklist-fix2-s24.md` is revision 2, **unreviewed** and marked
  BLOCKED.
- `plans/review-phase6-c7-deferred-plan-s24.md` — deferred plan **CHANGES_REQUESTED**;
  `plans/phase6-c7-deferred-plan-s24.md` §1–§2 and `decisions.md` USER RULINGS / D-003.
- `plans/phase6-c2-rulings-brief.md`, `plans/review-phase6-c2-vote-prep-fix-s24.md`
  (APPROVED), `plans/review-phase6-c2-q1-gemini-options-s24.md` and
  `plans/review-phase6-c2-disposition-analysis-fix-s24.md` (CHANGES_REQUESTED).
- Live read-only checks during this audit: the four C1 sources exist under `docs/history/` and
  `docs/history/legacy-plans/` is absent; `GEMINI.md` and `AGENTS.md` are absent/untracked/
  gitignored; D5 lines are `plans/phase-plan.md` lines **55, 63, 75, 86**; the citation
  `d5-deletion-readiness-20261211.md` is absent from the tree; `plans/stale-claims-recheck.md`
  line 86 still requires the absent "copies remain in `.cao-tasks/20261205-phase0-resume/`"
  clause and cites the stale anchor L50; `plans/review-phase-plan-r4-staleness-20261212.md`
  contains "11 live" at L75 (twice) and L98 (once); execution-plan row 10 still lists owner
  `C4/C3`; `scripts/doc_drift_sweep.py` and `docs/release/` are absent; no user ruling for
  Q1/Q2/Q5 was found in `decisions.md`.

---

## 1. Execution sequence (DAG), gate convention, and explicit sequencing resolution

```
   ┌──► C1 (Dev A, docs archivist) ─┐
   ├──► C2 (Dev B, root-docs maint.) ─┼──► C4 (Dev D, claim corrector) ─► C5 (Dev E, scribe) ─► C6 (Dev F, verification)  [terminal gate]
   └──► C3 (Dev C, plans librarian) ─┘
                      C7 (Dev G, ops-docs owner)  [separate, BLOCKING/DEFERRED branch — not in C1–C6 window]
```

Edges (`execution-plan.md:190`): `C1→C4`, `C2→C4`, `C3→C4`, `C4→C5→C6`; C7 branches off the
master schedule and never touches C1–C6 files. Top-level owner roles are disjoint as the review
verified. **The DAG itself is not in dispute; readiness and gates are.**

### 1.1 Gate convention (absolute)

The relative-link acceptance gate is the absolute one:

```bash
python3 scripts/check_relative_links.py --root . --strict
```

It must exit **0** with **FAIL=0 WARN=0**, and any newly broken-link identity must be rejected.
Capture the checker exit code before any other command, verify the JSON / typed counters / finding
arrays against stdout, reject missing or malformed reports, and never let `jq`, `cat`, or a
pipeline mask a nonzero checker exit. `FAIL delta = 0` / "no new failures" is **diagnostic only**
and is never a substitute. The snapshot trees are immutable inputs/evidence and must not be
mutated; live and snapshot findings must be classified separately. Counts drift as the shared
worktree grows (observed `FAIL=86` baseline, `FAIL=172` with one snapshot tree, and `FAIL=344`
at a later read-only full-root run after another snapshot tree existed; each run exited 2);
the invariants are exit 0 / FAIL=0 / WARN=0 and exact finding identities, not a frozen count.
Until that gate can pass, no chunk listing `missing=0` in its own verification command can honestly
be signed off.

### 1.2 Checker-remediation ownership and sequencing conflict — resolved explicitly

The execution plan makes C6 **read-only and terminal**
(`execution-plan.md:180–182`: "none — read-only runs … may write a verification note only if a
check fails"; depends on C1–C5), while `plans/phase6-c6-checker-fix-prep-s23.md` §0 drafts a
checker edit (Patch A) owned by C6, and the C6 execution checklist/test-matrix reviews require
authorized scope/owner/ordering decisions for the checker patch, typo fix, permanent tests and
snapshot treatment. Meanwhile C1–C5 each list `check_relative_links.py → missing=0` in their own
verification commands (`execution-plan.md:152,158,164,170,176`), which cannot pass on the known-red
baseline.

**This sequence explicitly adopts the remediation-first resolution (the review's preferred
option): approved remediation is a prerequisite before the affected chunk sign-offs, not C6's
terminal act.** No chunk sign-off (C1–C6) occurs until all of the following are authorized,
landed, reviewed and measured:

1. **Classified `.cao-tasks` policy** decided by the named repository owner on exact finding
   identities (not a broad segment filter); new or altered links must still fail. The open
   segment-membership vs root-only design choice is recorded and approved.
2. **Authorized owners/scope for every edit** — because the governing plan currently grants
   C6 no edit and C3 leaf moves only: the checker change, the real typo/link repairs, and any
   regression tests each need an explicit reviewed owner/scope amendment (or execution-plan
   change). A draft prep or checklist is not that authorization.
3. **Approved snapshot treatment** that does not mutate immutable evidence and enumerates exact
   skipped finding identities (including copied snapshot findings).
4. **Land and review** the policy change and real repairs; verify the A-only state keeps the
   typo broken and drops only the exact approved task-target identities, then verify repairs.
5. **Fresh full-root strict run** exits 0 with FAIL=0 WARN=0 and no new/altered broken-link
   identity; capture stdout, stderr, JSON, UTC and exit durably without clobbering.
6. **Only then** evaluate C1–C5 `missing=0` checks and C6's terminal gate.

The alternative — a reviewed execution-plan change reassigning the checker edit out of terminal
C6 (or explicitly granting C6 the edit and redefining its dependency order) and reconciling all
`missing=0` commands — is not adopted or approved today; if chosen it must be a durable reviewed
amendment before any sign-off. **C6 remains BLOCKED until one resolution is approved and the
absolute gate is demonstrably clean.**

---

## 2. Round 1 — C1 / C2 / C3 (parallel in principle; all currently BLOCKED or gated)

| Chunk | Owner | Target file set | Real prerequisites / blockers |
|---|---|---|---|
| **C1** | Dev A | `docs/README.md` (new) + 4 leaf moves `docs/history/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md` → `docs/history/legacy-plans/` | Its own `missing=0` check cannot pass on the red baseline; §1.2 remediation gate applies. Source files exist under `docs/history/` and `legacy-plans/` is absent. Not "Ready" until the checklist/remediation prerequisites in §1 are satisfied. |
| **C2** | Dev B | `GEMINI.md` (absent/ignored — **no edit/recreate**), `memdio-issues.md`, `README.md` L18–26 only | **B-C2-RULING: BLOCKING** — all three user rulings (Q1 GEMINI, Q2 memdio-issues, Q5 README sourcing) outstanding; plus its own `missing=0` gate (§1.2). |
| **C3** | Dev C | `plans/README.md` (new) + the **approved frozen manifest** of leaf moves (not a dynamic set) | **B-C3-MANIFEST: BLOCKING** — no approved per-file frozen manifest, restructure-depth decision, collision/untracked policy or rewrite authorization; live review/work products must be protected; not an unqualified parallel bootstrap item (§2.2). |

### 2.1 C2 — all three rulings, preserved user gates, and the absent GEMINI file

The S23 table listed only Q2 (`memdio-issues`) and Q5 (`README` sourcing); it omitted **Q1
`GEMINI.md`**. Add it with the file's actual state:

- **Q1 `GEMINI.md`:** `GEMINI.md` and `AGENTS.md` are **absent, untracked and gitignored**;
  `plans/phase6-c2-rulings-brief.md:22–27` and the disposition analysis record this, and no
  reachable ref has content for them. The consolidation-plan one-pointer criterion is therefore
  **not** satisfied (zero pointers). Do **not** schedule an edit to a nonexistent `GEMINI.md`,
  do **not** run `git rm`, and do **not** recreate it or create/track `AGENTS.md` without separate
  authorization (outside C2's file set).
- **Q2 `memdio-issues.md`:** keep at root as live tracker **or** move to `docs/history/`; user-only.
- **Q5 `README.md` perf-table source (L18–26):** verify against a ≥5-repeat median+IQR report
  **or** mark the table UNVERIFIED; user-only. No UNVERIFIED banner is present today.
- **No user ruling is recorded** for Q1/Q2/Q5 in `decisions.md`; a recommendation, vote-prep or
  developer status note is not the ruling. C2's Q1 disposition is a recorded decision after the
  ruling, not a file operation inside C2.
- Preserve all user-only gates from `execution-plan.md:195–205`: item 1 (GEMINI keep-or-move),
  item 2 (memdio-issues keep-or-move), item 3 (D-006 non-owned deletions), item 4 (local-only
  publishing, no push/PR), and item 5 (README perf-table source). Creating/tracking
  `AGENTS.md`/`GEMINI.md` or `.gitignore` changes are conditional, separately authorized actions.
- Keep C2's **separate** verification commands intact (`execution-plan.md:158`):
  `python3 scripts/check_relative_links.py` → `missing=0`; `uv pip install -e . --dry-run` exit 0;
  `git grep -n "GEMINI\|memdio-issues"` consistent with the chosen disposition. Do not fold them
  into C1/C3 sign-offs, and do not claim them green on the current baseline.

**C2 is BLOCKED** on the three user rulings, its own gate in §1.2, and authorized outside-C2
owners for decision recording/superseding active instructions.

### 2.2 C3 — one reviewed frozen manifest, not dynamic regeneration (B-C3-MANIFEST)

The S23 "Manifest refresh (Current count: 236 files)" and any "fresh dynamic regen" are **not**
approval; a numeric count is not a stable basis for a gate. The execution plan still contains
the dynamic row 11 (`~236 flat plans/*.md (candidates regen dynamically)`) and the s24 C3
execution checklist still drafts a `find`-based 375-file move list. Both are invalid as execution
authority. `plans/review-phase6-c3-prep-s23.md` required changes 1–7 prohibit treating a
`find`/exclusion-derived list as an approved manifest. Replace with **one explicit, reviewed,
per-file, hash/revision-signed frozen manifest** carrying for every row: **source, destination,
owner, scope (move vs content edit), and status**. Require:

- **Protect live controls and new work products.** Do not archive live Phase 5/6 controls
  (`phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`,
  `phase6-c2-rulings-brief.md`, execution/ops/prep/readiness records, C2 ruling records) or newly
  added review/work products (`phase6-c1-prep-s23.md`, `work-phase6-c2-live-check-s23.md`,
  readiness/review/evidence files). Keep the merge map live unless a reviewed replacement/path-update
  plan is approved; keep unresolved user-gate evidence live or record an approved disposition.
- **Resolve the restructure-depth user decision** (`execution-plan.md:202` §5 item 6: lean vs full
  `active/` + `archive/phase0/{9 categories}`) before fixing destinations; the full form touches
  the 49 `phase-plan` refs and risks archive-bloat.
- **Define destination-collision and untracked-file handling explicitly** (pre-existing destination,
  both-present, missing source, tracked vs untracked): a present destination is a collision and
  blocks; untracked files cannot be `git mv`ed and need an explicit disposition; the prep's
  203-row snapshot and any later census are historical, not authoritative.
- **Obtain explicit approval for reference-rewrite edits** (the 57 resolving `../` links, inbound
  link, and typo repair) — content edits **outside** C3's original leaf-move-only file set
  (`execution-plan.md:163`). Any set or content change after sign-off requires renewed review.
- **Current document status:** the C3 prep fix and live-inventory fix are APPROVED as documents,
  but the merge-map fix4 and C3 recount are CHANGES_REQUESTED, the merge map still ends at §4
  with no approved per-file disposition manifest, and no user restructure-depth ruling exists.
  C3's own `missing=0` check is also gated on the remediation in §1.2.

**C3 stays BLOCKED** until all of the above are resolved; it is not an unqualified parallel
bootstrap item.

---

## 3. Round 2 — C4 (state correction) — BLOCKED on supervisor gates and C1–C3

**B-C4-SOP is NOT resolved** merely because `execution-plan.md:169` says the D5 row is handled
"via supersession addendum" or because the prep itself passed review
(`plans/review-phase6-c4-prep-fix-s23.md` verdict APPROVED). All of the following must be
durably decided/amended and the chunks completed before C4 is executable:

1. **Supervisor gates in `plans/phase6-c4-execution-checklist-s24.md` §1 are open**
   (status DRAFT awaiting execution order): dated supersession addendum approved in place of a
   rewrite; widened C4 boundary approved ("D5 row + its adjacent dated addendum block");
   independent owner assigned for the stale-claims recheck amendment; execution plan amended for
   row 9 wording, check 2 wording, and the row-10 owner cell; row-10 BUMP/no-op confirmed.
2. **D5 edit-vs-addendum policy** (`phase6-ops-docs.md` §4.3: dated addendum, not in-place
   rewrite) must be reconciled with the C4 scope/acceptance criterion. Historical rows are
   preserved; the dated supersession block is inserted after the Phase 0 table's last row
   (pre-insertion L57) before the L59 heading.
3. **Stale-recheck predicates are still unsatisfied live:** `plans/stale-claims-recheck.md:86`
   requires the absent clause "copies remain in `.cao-tasks/20261205-phase0-resume/`" and cites
   the wrong anchor L50 (actual D5 row L55). The addendum supersedes the clause, and the recheck
   entry must be amended by the assigned independent owner (not C4 — editing the recheck file is
   outside C4's D5-row-only scope); until it lands, a mapping-decision reference is required.
4. **Unavailable historical citation:** `d5-deletion-readiness-20261211.md` is absent from the
   checkout. Mark it explicitly as an **unavailable historical citation**; do not imply it is
   followable. Preserve the available evidence (`status.md:159` and
   `plans/stale-claims-recheck.md` §4) and quote D-006 accurately (move, not delete).
5. **All current D5 statements, not just `plans/phase-plan.md:55`:** lines **63** ("task-dir
   copies stay" / delete duplicates) and **86** (D5 deletion work order) remain contradictory if
   only L55 is replaced; line **75** is conditional. The addendum must disposition all four
   (55, 63, 75, 86) and the fail-closed validator must prove all four historical lines preserved
   exactly once and exactly four whole-word D5 lines.
6. **Row 10 ownership/no-op:** preserve historical quotes in
   `plans/review-phase-plan-r4-staleness-20261212.md:75,98` (including the three "11 live"
   occurrences: twice at L75, once at L98), document actual pre/post-move paths, and **resolve
   the `C4/C3` owner cell** in the execution plan (row 10) to an approved owner/C3 no-op before
   either chunk runs.
7. **Other ACTIVE `phase-plan.md` entries** (branch state, E5, D4, local test, E2) must be
   assigned or explicitly deferred with gate impact; do not claim all other ACTIVE claims are
   archived. All checks must be fail-closed with captured exits; the strict link gate is red, so
   no C4/global green claim is warranted. Note `plans/work-p6-c4-d5-line-recheck-s24.md` records
   a failed verification (wrong target path) and is not drift evidence; the live lines above were
   re-verified directly.

**Prerequisites:** completion (or authorized state) of C1, C2, C3 **and** an approved resolution
of the items above, plus the §1.2 remediation gate. Do not present C4 as sign-off-ready on the
strength of addendum wording or the prep review alone. **C4 is BLOCKED.**

---

## 4. Round 3 — C5 (audit trail) — BLOCKED; input is the complete actual record

The S23 statement "Needs the final `git mv` list to produce the manifest" is insufficient. C5
must reconcile the **complete actual execution record**, not a single move list:

- C1 **and** C3 actuals, plus **contingent C2** actuals (only if the relevant option is approved —
  `phase6-c5-prep-s23.md` defines the contingent C2-b row);
- **untracked filesystem moves** (nine in the prep), which `git status`-based checks cannot see —
  compare the filesystem and the C3 execution log, not just `git status` counts;
- **approved reference edits** (all rewrite rows, including the R4 typo on the moved
  `phase3-linux-targets.md` and the two R2 repoints), with occurrence-aware reconstruction;
- **exceptions**, the governing summary path, and **actual execution dates** (not the plan date);
- all declared outputs and evidence paths, with fail-closed validators (real runnable code, not
  prose assertions) and exact typed inventory/no-overlap invariants covering C1/C2/C3 sources,
  destinations, live files and generated outputs.

**C5 remains under review and NOT approved.** `plans/review-phase6-c5-prep-fix-s24.md` and
`plans/review-phase6-c5-contingency-audit-s24.md` are **CHANGES_REQUESTED**; the execution
checklist fix1 review (`plans/review-phase6-c5-execution-checklist-fix-s24.md`) is also
**CHANGES_REQUESTED** (acceptance command masking nonzero exit status, overlapping
`FROZEN_MOVES`/`ARCHIVE_PRESENT`, incomplete staged/unstaged/untracked verification, wrong
86-task-target classification, C1 source-contract hold). Revision 2
(`plans/phase6-c5-execution-checklist-fix2-s24.md`) exists at capture but is **unreviewed** and
itself marked BLOCKED; it is not approval. The governing summary path conflict is unresolved:
the execution plan names **both** `plans/archive/CONSOLIDATION-SUMMARY.md` (lines 91–92, 140,
175) and `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (line 92), and the phase0 path is not in
C5's declared file set (line 175 names only the flat path). C5 requires an approved summary
path/ownership amendment; any interim checklist also treats the C1 source-contract discrepancy
as a hold not to be guessed around.

Therefore **C5 is not mechanically unblocked by C4 alone**; it stays BLOCKED until the reviews are
satisfied, an approved summary path/ownership amendment is recorded, the C1/C2/C3 actuals and
checker remediation are settled, and real validators fail closed. Its gate remains the strict zero
gate of §1.1.

---

## 5. Round 4 — C6 (terminal verification)

### 5.1 Absolute gate restored

C6's acceptance is `python3 scripts/check_relative_links.py --root . --strict` exit **0** with
**FAIL=0 WARN=0**; new/broken-link identities must also be rejected, and the JSON/stdout/exit are
captured and verified fail-closed. The measured baseline is `OK=132 WARN=0 FAIL=86`, exit 2
(`phase6-link-baseline-s23.md:9–12`); later observations are `OK=264 WARN=0 FAIL=172` exit 2
with one snapshot tree, and `OK=528 WARN=0 FAIL=344` exit 2 at a still later full-root read-only
run with additional snapshot content. All are time-bound observations; the absolute gate is
**not met**. **B-C6-BASELINE stays BLOCKED** — it is not "RESOLVED" by adopting "no new failures".
It clears only when:

- a **classified `.cao-tasks` policy** is decided by the named repository owner on exact finding
  identities (not a segment filter; new/altered links still fail);
- the **real** typo/link repairs land through an approved owner (the typo file
  `plans/phase3-linux-targets.md:320` is a C3-owned content edit outside the current leaf-move
  scope and needs authorization; immutable snapshot copies are not silently mutated);
- any regression tests/snapshot treatment are authorized and the exact skipped identities are
  validated against frozen pre-patch, A-only and A+B states (the latest C6 test-matrix review is
  CHANGES_REQUESTED for equating aggregate pre/post delta with the skip set and an incorrect
  post-C3 fixture);
- a **fresh clean `--strict` run returns FAIL=0 WARN=0 exit 0**.

A count drop from an exclusion is not a repair and does not pass the gate. The C6 execution
checklist and test matrix are both under CHANGES_REQUESTED; no checker or test edit is yet
authorized.

### 5.2 Ownership / sequencing conflict — resolved as a blocker

Per §1.2, this sequence adopts remediation-before-sign-off: the checker-policy decision, real
repairs, snapshot treatment, authorized owners/edits and fresh clean strict run land and are
reviewed **before** affected C1–C5 `missing=0` sign-offs and before C6's terminal verification.
Because the execution plan makes C6 read-only and terminal while the approved checker prep assigns
C6 the checker edit, the supervisor must either authorize that remediation as a prerequisite
(assigning each edit owner and recording the plan reconciliation) or approve a reviewed
execution-plan change redefining C6's scope/order. Neither is currently approved. **C6 remains
BLOCKED** until then and until the absolute gate is demonstrably clean.

---

## 6. Deferred C7 — BLOCKING/DEFERRED, not "RESOLVED"

**B-C7-GATE remains BLOCKING / DEFERRED.** The execution plan's dependency row (`:189`) names
"Phase 1 release + D-001 resolved + plan approval + sibling inputs landed/reviewed + planning-only
hold lifted", and the sequence review requires C7 stay blocked until those prerequisites and the
sibling-input/planning-hold conditions are actually satisfied. Current live facts correct some
labels and must be reflected rather than copied blindly:

- **D-001 is CLOSED by USER — ACCEPTED** (`decisions.md` line 6 and USER RULINGS line 59; the Mac
  locale-ruling decision). It is **already satisfied**, not a current blocker; do not prescribe
  content for an unresolved state.
- **Phase 1 release event/evidence** is required per `plans/phase6-ops-docs.md` §6 entry criteria
  (v0.2.0 evidence is the Phase 0 release; do not invent a Phase 1 artifact inside C7's not-yet-
  created `docs/release/`). D-009 authorized E6 runs, not a generic Phase 1 release.
- **Plan approval:** Phases 1–6 were approved as written in `plans/phase-plan-r4.md`, but the
  specific C7/ops-docs deferred plan is **CHANGES_REQUESTED**
  (`plans/review-phase6-c7-deferred-plan-s24.md`) and current execution approval is outstanding.
  No execution is authorized while the plan review and/or approval is open.
- **Sibling inputs** per that review are P7 release-cut workflow, P8 risk register, P11
  stale-claims inventory and P12 evidence index — **not completion of C1–C6** (execution plan
  line 189 says "sibling inputs landed/reviewed"; C7 is an independent branch). They are not
  landed/reviewed yet.
- **D-003 planning-only hold:** while E is held, workers plan later phases only — no source-code
  changes, no remote access, no benchmarks, no commits. The hold must be lifted by the proper
  authority before C7 execution; `scripts/doc_drift_sweep.py` and `docs/release/` are absent, and
  `doc_drift_sweep.py` exit 0 is a future acceptance criterion, not a current result.
- **User-only / publishing guards:** C7 completion does not imply push/tag/release/PyPI; retain
  U1–U5 and local-only publishing rules (`plans/phase6-user-gated-items.md`), plus separate
  authorization for remote/credential/destructive actions. C7 may edit only its five
  `docs/release/` files and `scripts/doc_drift_sweep.py` under the plan; no `docs/history/`
  post-action and no DONE before independent/user reviews.

**C7 does not participate in the C1–C6 sign-off** and stays BLOCKING / DEFERRED until all actual
gates are met.

---

## 7. Critical blockers summary (corrected)

| Blocker ID | Chunk | Description | Status |
|---|---|---|---|
| **B-C2-RULING** | C2 | Q1 GEMINI (absent/ignored — record disposition, no edit/recreate), Q2 memdio-issues keep/move, Q5 README sourcing; all user-only per §5 items 1/2/5, plus deletions item 3 and publishing item 4; separate C2 verification commands retained; no recorded ruling found. | **BLOCKING** |
| **B-C3-MANIFEST** | C3 | No approved per-file frozen hash/revision-signed manifest, restructure-depth decision, collision/untracked policy or rewrite authorization; dynamic `find`/count lists (236/375/203) are not approval; live controls/new products must be protected; merge-map fix4/recount reviews CHANGES_REQUESTED. | **BLOCKING** |
| **B-C4-SOP** | C4 | Prep review APPROVED but supervisor gates/plan amendments open; stale-recheck predicates, unavailable citation, all D5 statements (55/63/75/86), row-10 C4/C3 ownership/no-op, and other ACTIVE claims unresolved; C1–C3 completion also required. | **BLOCKING** |
| **B-C5-ACTUALS** | C5 | Complete actual record (C1/C3 + contingent C2, untracked moves, approved edits, exceptions, dates, summary path, validators) not reconciled; prep/audit/checklist reviews CHANGES_REQUESTED; revision 2 unreviewed/blocked; flat-vs-phase0 summary path conflict unresolved. | **BLOCKING** |
| **B-C6-BASELINE** | C6 | Absolute strict gate exit 0 / FAIL=0 / WARN=0 not met (observed FAIL=86, 172, 344; all exit 2); classified `.cao-tasks` policy + real repairs + authorized tests/snapshot treatment + fresh clean run required. C6 read-only vs checker-edit ownership/ordering conflict unresolved; remediation-first path adopted in §1.2. | **BLOCKING** |
| **B-C7-GATE** | C7 | Phase 1 release event/evidence, specific C7 plan review/execution approval, sibling P7/P8/P11/P12 inputs, D-003 planning-only hold lift, and user-only/publishing guards; D-001 already closed/accepted. | **BLOCKING / DEFERRED** |

**Publishing gate (retained):** `execution-plan.md:200` item 4 — this round is local-only; no
`git push`/PR until the user authorises. Applies to the final commit step of C1–C6. **(Line 200
is the publishing row; §5 item 4.)**

---

## 8. Verification path

Sign-off requires, in order: `C1, C2, C3 → C4 → C5 → C6`, but **none of those chunks can sign off
while the strict link gate is red**, so the remediation decision in §1.2 is a practical
prerequisite to the whole path, not an afterthought. Any failure in C4 (claim correction) or
C5 (audit trail) prevents C6 from starting. C7 remains a separate, separately gated branch and
does not participate in this sign-off. The absolute zero gate, not a failure delta, decides C6.
No user ruling or approval is implied by this read-only audit.

---

## 9. Review-to-fix map (required change → this revision)

| # | Required change in `review-phase6-execution-sequence-s24.md` | Where addressed |
|---|---|---|
| 1 | Restore absolute C6 gate (`strict` exit 0, FAIL=0 WARN=0, reject new identities); keep B-C6-BASELINE blocked; reconcile C1/C2/C3 `missing=0` gates and C6 read-only vs C6 checker-edit conflict explicitly; don't label C1 ready/C6 terminal | §1.1 gate convention, §1.2 explicit remediation-first resolution, §2, §5.1, §5.2, §7 |
| 2 | Replace dynamic C3 regen with one explicit reviewed per-file frozen manifest (source/destination/owner/scope/status), protect live controls/work products, renewed review for changes; include restructure-depth, collision/untracked, rewrite approval; C3 blocked not parallel bootstrap | §2.2, §7 B-C3-MANIFEST |
| 3 | Carry all C2/C4 decisions: add GEMINI absent/ignored, no edit/recreate; preserve user-only gates and separate C2 commands; B-C4-SOP blocked on stale-recheck predicates, unavailable citation, all D5 statements, row-10 ownership/no-op, supervisor gates | §2.1, §3, §7 B-C2-RULING / B-C4-SOP |
| 4 | C5 input = complete actual record (C1/C3 + contingent C2, untracked moves, edits, exceptions, dates, summary path); C5 under review not mechanically unblocked by C4; C7 stays BLOCKING/DEFERRED; retain local-only publishing gate | §4, §6, §7 B-C5-ACTUALS / B-C7-GATE and publishing note |

**Changes from `work-phase6-execution-sequence-fix-s24.md`:**
- selected the remediation-first resolution explicitly in §1.2 instead of leaving the two
  options unresolved;
- updated C4 status to the APPROVED prep plus open supervisor gates/execution-plan amendments
  (instead of citing the superseded prep CHANGES_REQUESTED review);
- updated C5 status to the latest CHANGES_REQUESTED checklist review plus unreviewed blocked
  revision 2 and the flat-vs-phase0 summary-path conflict;
- updated C6 facts to the current reviewed statuses (execution checklist/test-matrix
  CHANGES_REQUESTED, no authorized edits, time-bound FAIL counts and immutable snapshot rule);
- corrected C7 gate facts (D-001 closed, actual P7/P8/P11/P12 sibling inputs, D-003 hold,
  Phase 1 evidence per ops-docs §6, specific C7 plan CHANGES_REQUESTED) while keeping it
  BLOCKING/DEFERRED;
- added current document-review statuses for C3 (prep/live reviews APPROVED, merge-map fix4 and
  recount CHANGES_REQUESTED, map only §§1–4, no manifest) and C2 (no recorded ruling).

---

*Prepared for session 24 (FIX2 of the Phase 6 execution sequence audit). Read-only: no source
file, plan edit, move, benchmark, or Git-mutating command was performed in this task; this file
is the only output.*
