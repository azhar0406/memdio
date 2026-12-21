# Erratum to `plans/stale-claims-inventory.md` — P11 sibling-review gap (s46)

Reviewer `116082cb` (review-c7-g4-p7-p8-p11-siblings-s46.md) found `plans/stale-claims-inventory.md`
(**P11**, Date 2026-12-11) **NOT CONFIRMED** pending one internal-consistency correction. This erratum
corrects that internal contradiction. It does **not** modify the inventory (P11 is out of U8 scope).

## (a) Dated erratum — Executive Summary line 15

**Erroneous phrase (inventory line 15):**
> `2. **E5/E6 status contradictions** — phase-plan.md claims "NOT STARTED" but evidence files show them DONE`

**Why it is wrong:** Section 3 (inventory lines 46–52) finds E6's "NOT STARTED" claim **accurate** —
E6 has NOT started and is HELD on D-001 (Mac locale deviation); each E6 row is marked "No fix needed —
claim is accurate". So E6 is **not** a contradiction. Only E5 (section 2, lines 34–42; e.g. phase-plan.md
L47/L70) is the true contradiction. Grouping E5/E6 and asserting "evidence files show them DONE" is false
for E6 even inside the inventory's own 2026-12-11 frame.

**Corrected wording (line 15):**
> `2. **E5 status contradiction** — phase-plan.md claims "NOT STARTED" for E5, but handoff/ledger evidence shows E5 DONE/executed (GREEN 18/18, awaiting Mac locale ruling). E6 excluded: its "NOT STARTED" claim is accurate (section 3, inventory lines 48–52; E6 HELD on D-001, not started).`

## (b) HEAD-specific disposition (HEAD 27f04b5, 2026-12-21) — action items inventory lines 303–316

The inventory is a **dated 2026-12-11 snapshot** (`Date: 2026-12-11`; `Mode: PLANNING-ONLY`, 31 claims across
7 source files per its line 13). It is **not** a current register. Its action-priority list (lines 303–316,
P0/P1/P2) records the 2026-12-11 fix plan for `plans/phase-plan.md` and
`gate-ledger-recheck-20261211.md`. Those are historical. **At HEAD 27f04b5 (2026-12-21) these items require a
fresh disposition** before being treated as current; later r4/r5 changes to those files fall outside this
snapshot and are not covered here. The 31 claims are to be read as a 2026-12-11 historical snapshot.

## (c) Scope statement

`plans/stale-claims-inventory.md` is **preserved unmodified** (out of scope). This erratum is the
authoritative correction and should be read **alongside** the inventory.

## (d) Evidence: commands / UTC / exit codes / citations
- `git rev-parse --short HEAD` → `27f04b5` (rc 0); `git rev-parse HEAD` → `27f04b54…`; branch `phase6-archive`.
- `date -u` → `2026-12-21T…Z`. Inventory `Date: 2026-12-11` (inventory line 3).
- `git diff --check` over working tree → rc 0 (no existing files modified by this task).
- Citations: inventory line 15 (erroneous), lines 46–52 (E6 section 3, accurate), lines 303–316 (action items).
