# P6 C5 audit-trail prep fix (planning only) — s27

Corrects `plans/work-p6-c5-audit-trail-prep-s24.md` per
`plans/review-work-p6-c5-audit-trail-prep-s24.md` (CHANGES_REQUESTED).

## 0. What was wrong in s24 and what is fixed here

The s24 prep stopped at "the target file could not be read due to size
constraints" and therefore never listed C5's dependencies, scope or readiness
questions. A whole-file read of `plans/phase6-execution-plan.md` (22,875 bytes)
hits the one-read size limit, but a ranged read succeeds. The facts below are
taken from `sed -n` ranges of the live file. The s24 line 3-4 conclusion is
thereby superseded: the limitation was a read-strategy problem, not missing
source facts. No source document was edited (no git mutation, no
`plans/phase6-execution-plan.md` change).

## 1. Chunk dependencies (from `plans/phase6-execution-plan.md`)

- **C4** (`:171`): depends on **C1, C2, C3**.
- **C5** (`:177`): depends on **C1, C2, C3, C4**.
- **C6** (`:183`): depends on **C1, C2, C3, C4, C5** (the plan text reads
  "C1, C2, C3, C4, C5"; the task line abbreviates it as C1-C5).
- **DAG** (`:191`): `C1 → C4`, `C2 → C4`, `C3 → C4`, `C4 → C5 → C6`; C7
  branches off the master schedule, gated separately.

So in DAG form: `C1/C2/C3 → C4 → C5 → C6`, with C7 independent and gated.

## 2. C5 scope (`plans/phase6-execution-plan.md:173-176`)

- **Owner role:** Audit-trail scribe (**Dev E**).
- **Writable paths (disjoint, no other file):**
  1. `plans/reference-manifest.txt`
  2. `plans/archive/CONSOLIDATION-SUMMARY.md` (append execution log)
- **Three verification checks:**
  1. `grep -c "^" plans/reference-manifest.txt` lists every `current→target`
     move.
  2. `ls plans/archive/CONSOLIDATION-SUMMARY.md` present.
  3. `python3 scripts/check_relative_links.py` → `missing=0`.

## 3. Preparatory questions / readiness assessment

From `plans/phase6-execution-plan.md:195-205` (section "Blocked on user
decisions"), the items affecting C5's **upstream inputs** and its **final
commit**:

- **C2 disposition rulings (two):** `GEMINI.md` keep-or-move (`:197`),
  `memdio-issues.md` keep-or-move (`:198`). Both affect C2, whose outputs C5
  records.
- **Deletion authorization** for files the project did not create
  (`docs/history` legacy roadmaps, `docs/releases/phase0` artifacts,
  `.cao-tasks/*`) (`:199`): affects C1/C3 (D-006 default is move, not delete;
  deletion is user-gated).
- **Publishing** (`:200`): per D-010/D-011 the round is local-only, no
  push/PR until authorized; affects every chunk's final commit step.
- **C2 `README.md` performance table** (`:201`): verify numbers against a
  ≥5-repeat median+IQR report or mark "UNVERIFIED"; affects C2.
- **C3 `plans/` restructure depth** (`:202`): lean (index + leaf-move archive)
  or full `active/` + `archive/phase0/{9 categories}`; affects C3.

**C7-only / no-action items** (`:203-205`): `phase6-ops-docs.md` fate (C7),
`LICENSE` location (no move planned; user-gated if flagged), Claude
`Co-Authored-By` trailers (already ruled D-010; no history rewrite).

## 4. Readiness assessment

- C5 reuses no file owned by another chunk (C2 owns `README.md`, C1
  `docs/README.md`, C7 `docs/release/`), so there is no ownership conflict.
- C5 **cannot inventory the actual moves yet**: the real `current→target`
  pairs are produced by C1-C4. Until C1-C4 have completed, C5 can only prepare
  the format of `plans/reference-manifest.txt` and of the
  `CONSOLIDATION-SUMMARY.md` execution-log section, not its content.
- Blocking user decisions for C5's final commit: the publishing decision
  (`:200`, local-only until authorized). Upstream decisions at `:197-202`
  must be settled by C1-C4 owners before C5 records them.
- C5 is a sequential gate: it must not start its inventory until C4 (and
  therefore C1-C3) reports done.

Nothing here executes C5; this is preparation only. No source edit, no git
mutation.
