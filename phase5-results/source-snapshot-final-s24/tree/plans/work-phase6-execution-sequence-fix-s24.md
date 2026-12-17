# Phase 6 Execution Sequence Audit (session 24, FIX of S23)

**Date:** 2026-12-17 · **Mode:** READ-ONLY audit; no source edit, no Git-mutating command,
no file move.
**Owns / writes:** this file only.
**Purpose:** revise `plans/work-phase6-execution-sequence-s23.md` to satisfy every required change
in `plans/review-phase6-execution-sequence-s24.md` (verdict CHANGES_REQUESTED). The high-level DAG
(`C1/C2/C3 → C4 → C5 → C6`, C7 on a separately gated branch) is confirmed correct by the review and
is retained. The readiness labels and acceptance gates are corrected here; a change-to-change map
is in **§6**.

**Primary sources (exact):**
- `plans/phase6-execution-plan.md` — §3 gates 1–6 (lines **133–141**), §4 chunks C1–C7
  (**148–190**), §5 user decisions (**195–205**), §6 DAG (**210–216**).
- `plans/review-phase6-execution-sequence-s24.md` — required changes 1–4 and "Verified portion".
- `plans/phase6-link-baseline-s23.md` — strict-gate semantics (**37–46**), C3/C6 ownership (**222–223**),
  fail-closed checks (**233–252**): baseline `OK=132 WARN=0 FAIL=86`, exit 2, absolute gate **blocked**.
- `plans/phase6-c6-checker-fix-prep-s23.md` — §0 Patch A/B proposal and measured counts (draft, not applied).
- `plans/review-phase6-c3-prep-s23.md` — required changes 1–7 (no dynamic manifest, live controls,
  user gates, link delta, manifest/C5 sequencing, gate statement).
- `plans/review-phase6-c4-prep-s23.md` — blocking findings 1–3 + independent recheck 1–4.
- `plans/phase6-c5-prep-s23.md` — status/§10 validators/§11 gate/§12 summary path.
- `plans/review-phase6-c5-prep-fix-s24.md` and `plans/review-phase6-c5-contingency-audit-s24.md`
  — both **CHANGES_REQUESTED**.
- `plans/phase6-c7-deferred-plan-s24.md` §1–§2 — four external gating conditions.
- `plans/phase6-c2-disposition-analysis-fix-s24.md` — GEMINI/AGENTS absence and C2 boundary.

---

## 1. Execution sequence (DAG) — unchanged, ownership explicit

```
   ┌──► C1 (Dev A, docs archivist) ─┐
   ├──► C2 (Dev B, root-docs maint.) ─┼──► C4 (Dev D, claim corrector) ─► C5 (Dev E, scribe) ─► C6 (Dev F, verification)  [terminal gate]
   └──► C3 (Dev C, plans librarian) ─┘
                      C7 (Dev G, ops-docs owner)  [separate, BLOCKED/DEFERRED branch — not in C1–C6 window]
```

Edges (`execution-plan.md:190`): `C1→C4`, `C2→C4`, `C3→C4`, `C4→C5→C6`; C7 branches off the
master schedule and never touches C1–C6 files. Top-level owner roles are disjoint as the review
verified. **The DAG itself is not in dispute; only readiness and gates are.**

**Gate convention (applies to every chunk below):** the acceptance gate for relative links is the
absolute one — `python3 scripts/check_relative_links.py --root . --strict` must exit **0** with
**FAIL=0 WARN=0**, and newly broken-link identities must be rejected. A `FAIL delta = 0` / "no new
failures" comparison is **diagnostic only** and never a substitute. Until that absolute gate can
pass, no chunk that lists `missing=0` in its own verification command can honestly be signed off.

---

## 2. Round 1 — C1 / C2 / C3 (parallel in principle; C2 and C3 currently BLOCKED)

| Chunk | Owner | Target file set | Real prerequisites / blockers |
|---|---|---|---|
| **C1** | Dev A | `docs/README.md` (new) + 4 leaf moves into `docs/history/legacy-plans/` | Its own `missing=0` check cannot pass on the red baseline; see **B-C6-BASELINE**. Not "Ready" until checker remediation is sequenced (§5). |
| **C2** | Dev B | `GEMINI.md` (absent/ignored — no edit), `memdio-issues.md`, `README.md` L18–26 | **B-C2-RULING: BLOCKING** — all three user rulings (Q1 GEMINI, Q2 memdio-issues, Q5 README sourcing) outstanding; plus its own `missing=0` gate (§5). |
| **C3** | Dev C | `plans/README.md` (new) + the **approved frozen manifest** of leaf moves (not a dynamic set) | **B-C3-MANIFEST: BLOCKING** — no approved per-file manifest, restructure-depth decision, collision/untracked policy or rewrite authorization; not an unqualified parallel bootstrap item (§3). |

### 2.1 C2 — all three rulings, and the absent GEMINI file

The S23 table listed only Q2 (`memdio-issues`) and Q5 (`README` sourcing); it omitted **Q1
`GEMINI.md`**. Add it, with the file's actual state: `plans/phase6-c2-disposition-analysis-fix-s24.md`
records that **both `GEMINI.md` and `AGENTS.md` are absent, untracked and gitignored**, with no
commits in checked refs, and that the consolidation-plan:420 one-pointer criterion is therefore
**not** satisfied (zero pointers). Consequences for the sequence:

- Do **not** schedule an edit to a nonexistent `GEMINI.md`, and do **not** recreate it without
  authorization; creating/tracking `AGENTS.md` is outside C2's file set.
- C2's Q1 "disposition" is a recorded decision, not a file operation inside C2.
- Preserve all user-only gates: `execution-plan.md:195–205` items 1 (GEMINI keep-or-move), 2
  (memdio-issues keep-or-move), 3 (D-006 non-owned deletions), 4 (local-only publishing, no push),
  and 5 (README perf-table source). Keep C2's **separate** verification commands intact
  (`execution-plan.md:158`: strict link check + `uv pip install -e . --dry-run` exit 0 + consistent
  `git grep`), and do not fold them into C1/C3 sign-offs.

### 2.2 C3 — frozen manifest, not dynamic regeneration (B-C3-MANIFEST)

The S23 "Manifest refresh (Current count: 236 files)" and any "fresh dynamic regen" are **not**
approval, and the absolute number is not a stable basis for a gate. `plans/review-phase6-c3-prep-s23.md`
required changes 1–7 prohibit treating a `find`/exclusion-derived list as an approved manifest.
Replace with **one explicit, reviewed, per-file manifest** carrying, for every row: source,
destination, owner, scope (move vs content edit), and status. Requirements:

- **Protect live controls and new work products.** Do not archive live Phase 5/6 controls
  (`phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`,
  C2 ruling records) or newly added review/work products (`phase6-c1-prep-s23.md`,
  `work-phase6-c2-live-check-s23.md`, readiness/review files). Keep the merge map live unless a
  reviewed replacement/path-update plan is approved; keep unresolved user-gate evidence live or
  record an approved disposition.
- **Resolve the restructure-depth user decision** (`execution-plan.md:205` §5 item 6: lean vs full
  `active/` + `archive/phase0/{9 categories}`) before fixing destinations; the full form touches
  the 49 `phase-plan` refs and risks archive-bloat.
- **Define destination-collision and untracked-file handling** (pre-existing destination,
  both-present, missing source, tracked vs untracked) explicitly; the prep's 203-row snapshot is
  historical, not authoritative.
- **Obtain explicit approval for reference-rewrite edits** (the 57 resolving `../` links, inbound
  link, and typo repair) — these are content edits **outside** C3's original leaf-move-only file
  set (`execution-plan.md:162`). Any set or content change after sign-off requires renewed review.
- **C3 stays BLOCKED** until all of the above are resolved; it is not an unqualified parallel
  bootstrap item. Its own `missing=0` check is additionally gated on the checker issue in §5.

---

## 3. Round 2 — C4 (state correction) — BLOCKED on own review findings plus C1–C3

**B-C4-SOP is NOT resolved** merely because `execution-plan.md:167` now says the D5 row is handled
"via supersession addendum". `plans/review-phase6-c4-prep-s23.md` (CHANGES_REQUESTED) still requires
an **approved resolution** of each of the following before C4 can be scheduled as executable:

1. D5 edit-vs-addendum policy conflict (`phase6-ops-docs.md` §4.3: dated addendum, not in-place
   rewrite) and reconciliation of the C4 scope/acceptance criterion.
2. The stale-claim check: `plans/stale-claims-recheck.md` still requires the corrected sentence to
   include "copies remain in `.cao-tasks/20261205-phase0-resume/`", yet that directory is absent —
   the proposed line cannot satisfy the ACTIVE check verbatim, and editing the recheck file is
   outside C4's D5-row-only scope. Define the approved resolution and its owner.
3. The unavailable historical citation `d5-deletion-readiness-20261211.md` — locate it or mark it
   explicitly as an unavailable historical citation; do not imply it is followable.
4. **All** current D5 statements, not just `phase-plan.md:55`: `:63` (same three duplicates await
   deletion / task-dir copies stay) and `:86` (D5 deletion in the work order) remain contradictory
   if only `:55` is replaced; `:75` is conditional. Inventory and disposition them.
5. Row 10 ownership/no-op: preserve the historical quotes in
   `review-phase-plan-r4-staleness-20261212.md:75,98` (including the three "11 live" occurrences),
   document actual pre/post-move paths, and **resolve the `C4/C3` owner cell** in the execution plan
   before either chunk runs.
6. Other ACTIVE `phase-plan.md` entries (branch state, E5, D4, local test, E2) must be assigned or
   explicitly deferred with gate impact; do not claim all other ACTIVE claims are archived.
7. Fail-closed checks must be run with captured exits; the strict link gate is currently red, so
   no C4/global green claim is warranted.

**Prerequisites:** completion of C1, C2, C3 **and** an approved resolution of the items above.
Do not present C4 as sign-off-ready on the strength of the addendum wording alone.

---

## 4. Round 3 — C5 (audit trail) — BLOCKED; input is the complete actual record

The S23 statement "Needs the final `git mv` list to produce the manifest" is insufficient. C5 must
reconcile the **complete actual execution record**, not a single move list:

- C1 **and** C3 actuals, plus **contingent C2** actuals (only if the relevant option is approved —
  `phase6-c5-prep-s23.md:409` defines the contingent C2-b row);
- **untracked filesystem moves** (nine in the prep), which `git status`-based checks cannot see —
  compare the filesystem and the C3 execution log, not just `git status` counts
  (`phase6-c5-prep-s23.md:246–247`);
- **approved reference edits** (all rewrite rows, including the R4 typo on the moved
  `phase3-linux-targets.md` and the two R2 repoints), with occurrence-aware reconstruction;
- **exceptions**, the governing summary path, and **actual execution dates** (not the plan date).

**C5 prep is under review and NOT approved.** Both `plans/review-phase6-c5-prep-fix-s24.md` and
`plans/review-phase6-c5-contingency-audit-s24.md` are **CHANGES_REQUESTED**: the five purported
actual-log sources cannot all describe the same set in any single valid execution state; V1 calls
undefined helpers; V3 omits R4; V7 conflicts with §7.1 ownership; and the governing summary path
conflict (`plans/archive/phase0/CONSOLIDATION-SUMMARY.md` vs the flat
`plans/archive/CONSOLIDATION-SUMMARY.md`) is unresolved — the execution plan itself names **both**
(`execution-plan.md:91–92/140` vs `:173–176`), and the phase0 path is not in C5's declared file set.
Therefore **C5 is not mechanically unblocked by C4 alone**; it stays BLOCKED until those reviews
are satisfied, an approved summary path/ownership amendment is recorded, and real validators (not
prose assertions) are shown to fail closed. Its gate remains the strict zero gate of §1.

---

## 5. Round 4 — C6 (terminal verification) and the checker-remediation ordering conflict

### 5.1 Restore the absolute gate

C6's acceptance is `python3 scripts/check_relative_links.py --root . --strict` exit **0** with
**FAIL=0 WARN=0**; new/broken-link identities must be rejected. The measured baseline is
`OK=132 WARN=0 FAIL=86`, exit 2 (`phase6-link-baseline-s23.md:9–12`), and the contingency audit
observed `OK=264 WARN=0 FAIL=172` when the snapshot tree's `plans/` is included. **B-C6-BASELINE
stays BLOCKED** — it is not "RESOLVED" by adopting "no new failures". It clears only when a
**classified `.cao-tasks` policy** is decided by the named repository owner (exact finding
identities, not a segment filter; new/altered links still fail), the **real** typo/link repairs land
through an approved owner, and a **fresh clean `--strict` run** returns `FAIL=0 WARN=0` exit 0.
A count drop from an exclusion is not a repair and does not pass the gate.

### 5.2 Resolve the ownership / sequencing conflict

The execution plan makes C6 **read-only and terminal** (`execution-plan.md:180–182`: "none —
read-only runs … may write a verification note only if a check fails"; depends on C1–C5), while
`plans/phase6-c6-checker-fix-prep-s23.md` §0 drafts a checker edit (Patch A, `SKIP_DIRS` / target
skip) **owned by C6**. Meanwhile every chunk from C1 through C5 lists
`check_relative_links.py → missing=0` in its own verification command (`execution-plan.md:152,
158, 164, 170, 176`) — commands that cannot pass on the known-red baseline. Labelling **C1 ready**
and **C6 terminal** while those gates are mutually unreachable is not acceptable.

Resolution — choose one explicitly before any sign-off; do not leave both labels standing:

- **(preferred) Schedule approved remediation before the affected chunk sign-offs.** Decide and
  authorize the checker/config change and the real link/typo repairs (with their owner — C6 for
  the checker file, C3 for the content edits), land and review them, produce the fresh clean strict
  run, and only then let C1–C5 `missing=0` checks and C6's terminal gate be evaluated. This treats
  remediation as a prerequisite, not as C6's terminal act.
- **or obtain a reviewed execution-plan change** that reassigns the checker edit out of terminal
  C6 (or explicitly grants C6 the edit and redefines its dependency order), reconciling the
  `missing=0` commands accordingly. A draft prep document alone is not that change.

C6 remains **BLOCKED** until one of these is adopted and the absolute gate is demonstrably clean.

---

## 6. Deferred C7 — keep BLOCKING/DEFERRED, not "RESOLVED"

`plans/phase6-c7-deferred-plan-s24.md` §1 gives four external gating conditions: (1) Phase 1
release artifact exists, (2) D-001 resolved, (3) user plan approval, (4) sibling inputs (C1–C6)
complete and reviewed/landed; the verification command is `python3 scripts/doc_drift_sweep.py`
exit 0 with runbook §A–§F reproducible from a clean checkout (`execution-plan.md:187–188`). The S23
blocker table marked **B-C7-GATE "RESOLVED (in plan)"** — that is wrong. It stays
**BLOCKING / DEFERRED** until those prerequisites **and** the sibling-input/planning-hold conditions
("planning-only hold lifted", `execution-plan.md:188`) are actually satisfied. Note that D-009
authorized E6 runs, not a generic Phase 1 release; do not treat it as satisfying condition (1).

---

## 7. Critical blockers summary (corrected)

| Blocker ID | Chunk | Description | Status |
|---|---|---|---|
| **B-C2-RULING** | C2 | Q1 GEMINI (absent/ignored — record disposition, no edit), Q2 memdio-issues keep/move, Q5 README sourcing; all user-only per §5 items 1/2/5, plus publishing item 4. | **BLOCKING** |
| **B-C3-MANIFEST** | C3 | No approved per-file frozen manifest, restructure-depth decision, collision/untracked policy or rewrite authorization; live controls/new products must be protected. | **BLOCKING** |
| **B-C4-SOP** | C4 | Addendum wording alone insufficient; stale-recheck predicates, missing citation, all D5 statements, row-10 C3/C4 ownership/no-op are unresolved (review CHANGES_REQUESTED). | **BLOCKING** (was wrongly RESOLVED) |
| **B-C5-ACTUALS** | C5 | Complete actual record (C1/C3 + contingent C2, untracked moves, approved edits, exceptions, dates, summary path) not reconciled; prep reviews CHANGES_REQUESTED. | **BLOCKING** |
| **B-C6-BASELINE** | C6 | Absolute strict gate `FAIL=0 WARN=0` exit 0 not met (baseline FAIL=86 / 172 with snapshot); classified `.cao-tasks` policy + real repairs + fresh clean run required. Checker-edit ownership/order conflict unresolved. | **BLOCKING** (was wrongly RESOLVED) |
| **B-C7-GATE** | C7 | Phase 1 release + D-001 + plan approval + sibling inputs + planning-hold; local-only publishing gate retained for C1–C6 completion. | **BLOCKING / DEFERRED** (was wrongly RESOLVED) |

**Publishing gate (retained):** `execution-plan.md:199` item 4 — this round is local-only; no
`git push`/PR until the user authorises. Applies to the final commit step of C1–C6.

---

## 8. Verification path

Sign-off requires, in order: `C1, C2, C3 → C4 → C5 → C6`, but **none of those chunks can sign off
while the strict link gate is red** — so the remediation decision in §5.2 is a practical prerequisite
to the whole path, not an afterthought. C7 remains a separate, separately gated branch and does not
participate in this sign-off. Any failure in C4 (claim correction) or C5 (audit trail) prevents C6
from starting. The absolute zero gate, not a failure delta, decides C6.

---

## 9. Change-to-change map (review → this fix)

| # | Required change | Where addressed |
|---|---|---|
| 1 | Restore absolute C6 gate; reconcile checker remediation with chunk order; keep C6 blocked; resolve C6-read-only vs C6-checker-edit conflict; don't label C1 ready/C6 terminal with mutually unreachable gates | §1 gate convention, §5.1 (**B-C6-BASELINE**), **§5.2** |
| 2 | Replace dynamic C3 regen with reviewed frozen manifest + complete gates; restructure-depth decision, collision/untracked, rewrite approval; C3 blocked not parallel bootstrap | **§2.2**, §7 B-C3-MANIFEST |
| 3 | Carry all C2/C4 decisions; add GEMINI (absent/ignored, no edit/recreate); preserve user-only gates and C2's separate commands; B-C4-SOP still blocked on stale-recheck predicates, missing citation, all D5 statements, row-10 ownership/no-op | **§2.1**, **§3**, §7 B-C2-RULING / B-C4-SOP |
| 4 | C5 input = complete actual record; C5 under review, not mechanically unblocked by C4; C7 stays BLOCKING/DEFERRED; retain local-only publishing gate | **§4**, **§6**, §7 B-C5-ACTUALS / B-C7-GATE, publishing note |

---

*Prepared for session 24 (fix of the session 23 Phase 6 execution sequence audit). Read-only: no
source file, move, or Git-mutating command in this task.*
