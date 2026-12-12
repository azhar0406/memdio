# Phase 6 Docs-Consolidation — Dry-Run Analysis (read-only)

**Date:** 2026-12-12
**Scope:** Analysis only. No files were moved, deleted, or edited for this
report. Source assessed: `plans/phase6-docs-consolidation-plan.md` (DRAFT)
plus the live repo state (`plans/`, `docs/`, root `*.md`).

## 1. What the plan proposes

The plan (§4 checklist, C1–C5) proposes:

- **C1** — root hygiene: verify README performance-table sourcing; decide
  fate of `GEMINI.md` (Option A delete / Option B banner); evaluate
  `memdio-issues.md` disposition.
- **C2** — move `docs/history/` legacy plans into
  `docs/history/legacy-plans/`; add `docs/README.md`.
- **C3** — move ~47 plan files from repo root `plans/` into category
  folders (`plans/archive/phase0/{review,evidence,analysis,verification,
  gates,workflows,phase-plans,phase-specific,addenda}/`); create
  `plans/active/`.
- **C4** — rewrite all references (`git grep` sweep), create
  `plans/reference-manifest.txt`.
- **C5** — validation + `CONSOLIDATION-SUMMARY.md`.

## 2. File inventory touched by the plan

| Group | Count | Examples | Size |
|---|---|---|---|
| Root docs | 4 files + 1 dir | `GEMINI.md` (132 B), `memdio-issues.md` (376 B) | tiny |
| `docs/history/` legacy plans | 4 files | `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md` | part of 136 K `docs/history/` |
| `plans/` moves (C3) | plan targets ~47; **actual review-*.md alone = 54 files; plans/ has 115 entries** | `review-*.md`, `phase-plan*.md`, `e6-*.md`, etc. | `plans/` = 1.9 M total |
| References to rewrite (C4) | ≥ 20 cited paths | `plans/review-*` in `status.md` (≥ 20 refs), `decisions.md` (2+ refs), `plans/phase6-stale-claims-20261212.md` | — |

Note: the plan's "47 pre-consolidation plan files" undercounts. The repo
now has additional post-plan files (e.g. `review-phase4-*` series,
`phase5-*`, `phase6-*`, `phase1-exit-audit-20261212.md`). An automated bulk
move keyed to a stale manifest would silently skip or, worse, move files
the plan never classified.

## 3. Actions that would destroy or break a cited record

| Action | Why it is dangerous |
|---|---|
| **C1.4/C1.5 — delete `GEMINI.md`** | Irreversible delete of a root pointer other agents may resolve; if any doc references it, `git grep` catches it only if run. Low content value (132 B) but deletion is not `git mv`-reversible in audit trails. |
| **C3 bulk moves of `review-*` files** | `decisions.md` cites review artifacts (e.g. `review-phase-plan-r2.md`, `review-verification-d-c.md` at D-records), and `status.md` cites ≥ 20 `plans/review-*` paths. A move that is *not* paired with a verified path rewrite silently orphans the citations — a reviewer following `decisions.md` would land on a dead path. The plan defers rewrites to C4 *after* the move; a failure mid-sequence leaves the tree broken. |
| **C4.4 path rewrite of `decisions.md`** | Editing `decisions.md` rewrites a *decision record*. Any bulk sed over it risks corrupting decision text (e.g. "phase-plan-r2" is both a path fragment and a name). Reference rewrites inside decision records must be append-note style (add "now at plans/archive/..." notes), not in-place path substitution of history. |
| **C3/C4 touching `docs/releases/phase0/*`** | `docs/releases/phase0/` (provenance + gate JSON/MD, e.g. `postfix-gate-a37-long.md`, `provenance.md`) is the *evidence of record* for gate results, also referenced by `memdio-rs/bench/run_repeats.py` doc-context and phase4 docs. The current plan does **not** list it for moves — it MUST stay untouched. Any "archive bloat" cleanup that prunes or rewrites release JSONs would destroy benchmark provenance. |
| **Any move of `status.md`, `backlog.md`, `decisions.md`** | The plan correctly keeps them, but a script-driven "consolidate root .md" pass could catch them. Must be excluded explicitly. |

## 4. Risk / reversibility table

| Action | Files touched | Risk | Reversible? |
|---|---|---|---|
| C1.1–C1.3 README perf-table annotation | `README.md` | Low — additive comment/citation | Yes (git) |
| C1.4 delete `GEMINI.md` | `GEMINI.md` | Medium — destroys record; other tooling may reference | No (unless git history) |
| C1.5 `git grep GEMINI.md` | none | none | — |
| C1.6 move `memdio-issues.md` | `memdio-issues.md` | Low | Yes (git mv) |
| C2.2–C2.7 legacy-plan moves | `docs/history/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md` | Low | Yes (git mv) |
| C3 category moves (~47+ files) | all `plans/review-*`, `phase-plan*`, `e6-*`, `evidence-index.md`, etc. | **High** — bulk rewrite of live citation graph; risk of orphaned references from `decisions.md`/`status.md` | Yes only if every move logged and paired with C4; partial application = broken tree |
| C3.14 bulk `git mv` script | whole `plans/` tree | Same as above; dry-run mandatory | Yes if scripted atomically |
| C4 reference rewrites | `status.md`, `backlog.md`, `decisions.md`, many plans | **High** — editing decision records; risk of corrupting historical text | Partially (git diff), but wrong rewrites propagate |
| C4.7 / C5.7 manifest + summary | new files | none | n/a |
| C5.6 old-path sweep | none | none | — |

## 5. Explicit list — actions that MUST NOT be automated

1. **Deletion of `GEMINI.md`** (or any root doc): if done at all, must be an
   explicit operator-approved edit, never part of a scripted cleanup pass.
2. **In-place rewriting of cited decision text in `decisions.md`**:
   annotations may be *appended* (e.g. "(moved to plans/archive/...)"),
   but existing decision text and paths must not be silently substituted.
3. **Any modification or move of `docs/releases/phase0/*`** — this is the
   benchmark/gate evidence of record; it is referenced by phase4 tooling
   and review docs. Keep frozen.
4. **Bulk `plans/` reorganization applied atomically-blind**: every move
   must be enumerated and reviewed (the plan's stale manifest means the
   current file list does not match C3's assumptions). No
   wildcard `git mv review-*.md …` without a reviewed per-file list.
5. **Rewrites of `status.md` historical entries**: live session state
   should only gain an addendum noting new locations, not be re-edited.

## 6. Recommendation

Proceed with C2 (safe, additive) and C1 only after operator sign-off on
Q1–Q3. For C3/C4, freeze a reviewed file manifest first (the current
`plans/` tree differs from what the plan recorded), apply moves in one
commit per category with the reference rewrites in the same commit, and
keep the "MUST NOT be automated" list above as hard exclusions.
