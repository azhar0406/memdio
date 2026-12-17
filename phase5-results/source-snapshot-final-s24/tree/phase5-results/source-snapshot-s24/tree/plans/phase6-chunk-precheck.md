# Phase 6 execution plan — chunk precheck

Source: `plans/phase6-execution-plan.md` (DRAFT, PLANNING-ONLY, 276 lines, 2026-12-12).
Mode: read-only precheck of each chunk's file set against the live tree.
Outcome: C1 and C3 are executable **today**; C2 is **user-gated** on three rulings; C4→C5→C6 are sequential; C7 stays deferred (D-009/E6 gate not released).

## Chunk table

| Chunk (owner) | Files it edits / creates | Exists? (1-line proof) | User-gated? | Edits frozen `docs/releases/phase0/*`? | D-007 safe? |
|---|---|---|---|---|---|
| **C1** Docs archivist | `docs/README.md` (new); `docs/history/legacy-plans/` (new dir); `git mv` of `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md` | All 4 source files present in `docs/history/` (`ls docs/history/` lists them, plus existing `artifacts-2026-12-11/`); dir + README are new (to-create, not a blocker) | No (move-not-delete = D-006 default) | No (file set is entirely under `docs/README.md` + `docs/history/legacy-plans/`) | Yes |
| **C2** Root-docs maintainer | `GEMINI.md` (edit/delete + 16 ref updates); `memdio-issues.md` (keep/move + 8 ref updates); `README.md` L18-26 perf table (sourcing per §3.3) | All 3 present at root; `README.md` L28 footnote already says "single-run measurements … Provenance not found … see `phase4-results/mac/results/`" and that target dir exists | **Yes** — 3 user rulings: Q1 (GEMINI delete-or-banner), Q2 (memdio-issues keep-or-move), Q5 (perf-table sourcing vs "UNVERIFIED" banner) | No | Yes — grep finds no "1.3"/"speedup" in any C2 edit-zone |
| **C3** Plans librarian | `plans/README.md` (new); `plans/archive/` (new dir); leaf-move ~90 `plans/*.md` (filenames preserved); §8.5 extension: fix `plans/phase3-linux-targets.md:320` typo `phase3-wheel极matrix.md`→`phase3-wheel-matrix.md`; §2-row10 shared: optionally fix `plans/review-phase-plan-r4-staleness-20261212.md:75` ("11 live"→"8 live") | Both fix-target files exist (sed-confirmed: L320 shows `极` typo, count=2; L75 shows stale "11 live"); new files are to-create by C3 | No (leaf-moves keep filenames → all 49 `phase-plan` refs stay valid) | No | Yes (typo + 11→8 fixes are not D-007-related) |
| **C4** Claim corrector | `plans/phase-plan.md` (D5 row only, L55 = "**READY, NOT DELETED**"); plus any kept-live doc whose re-grep finds a stale claim (currently only `phase-plan.md`, per `plans/stale-claims-recheck.md` claim #6) | `plans/phase-plan.md` exists (L55 confirmed); `plans/stale-claims-recheck.md` exists | No | No | Yes (no speedup wording in file) |
| **C5** Audit-trail scribe | `plans/reference-manifest.txt` (new); `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (new under `plans/`, not `docs/`) | Both to-create by C5 | No | **No** — target `plans/archive/phase0/` is distinct from frozen `docs/releases/phase0/`. **Flag:** "phase0" suffix causes name-collision; recommend rename or explicit scope-note | Yes |
| **C6** Verification engineer | `scripts/check_relative_links.py` (add bare `"venv"` to `SKIP_DIRS` L29 — currently only `.venv` skipped; bare `venv/` dir exists, contains `site-packages/onnxruntime/Privacy.md` matching §8.3 rows 2-5); everything else read-only (rerun §3 acceptance) | Script exists (L29 `SKIP_DIRS = {".git", ".venv", …}` confirmed); bare `venv/` dir confirmed present | No | No | Yes (skipping onnx links changes counts only, not any D-007 wording) |
| **C7** Ops-docs owner (deferred) | `docs/release/{runbook,release-state,ops,README,evidence-index}.md` (all new under not-yet-existing `docs/release/` dir); `scripts/doc_drift_sweep.py` (new); **`README.md`** (existing) | New files to-create by C7; **`README.md` already exists → ownership conflict with C2** (C2 is declared sole owner of `README.md` in §4) | **Yes** — D-009/E6 gate release + user go (Q7) | No | Yes (C7's declared docs contain no superlative/perf claim) |

## Missing-reference scan

New outputs declared by the plan that do not yet exist (all correctly assigned for creation — not a blocker):
- `docs/history/legacy-plans/` (dir), `docs/README.md`, `plans/README.md`, `plans/reference-manifest.txt`, `plans/archive/`, `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`, `docs/release/` (dir) + its 5 files, `scripts/doc_drift_sweep.py`.

All files that must **already exist** were verified present: 4 legacy plans, `decisions.md`, `README.md`, `status.md`, `backlog.md`, `AGENTS.md`, `rust-ai-tooling.md`, `GEMINI.md`, `memdio-issues.md`, `LICENSE`, `plans/phase-plan.md`, `plans/review-phase-plan-r4-staleness-20261212.md`, `plans/phase6-docs-consolidation-plan.md`, `plans/phase6-ops-docs.md`, `plans/stale-claims-inventory.md`, `plans/stale-claims-recheck.md`, `plans/readme-link-check-20261212.md`, `plans/phase3-linux-targets.md`, `scripts/check_relative_links.py`, `.venv/bin/python`, `phase4-results/mac/results/`.

**Plan-internal typo to fix before C1 runs:** §1c (L59) and §2 row 3 (L82) write `docs/history/mepio-complete-plan.md`; the real file is `memdio-complete-plan.md`. C1's `git mv` will fail on the mistyped name. Fix the plan text (no source change).

## Flagged issues (resolve before execution)

1. **C2 is gated** behind 3 user rulings (Q1 GEMINI, Q2 memdio-issues, Q5 perf-table). C1 and C3 can start immediately without waiting.
2. **C3↔C4 ownership overlap** on `plans/review-phase-plan-r4-staleness-20261212.md:75` (§2 row 10 = "C4/C3"). Assign once, single owner; exclude from the other chunk's file-set.
3. **C7↔C2 ownership conflict** on `README.md` — §4's "no chunk writes a file owned by another (…all disjoint)" is false as written. Fix: C7 drops `README.md`, or write an explicit scope split (C2 owns everything except a release-section anchor; C7 writes only that section).
4. **C5 name-collision flag** — `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` vs frozen `docs/releases/phase0/`. Path is distinct (not a frozen-gate edit) but rename to `plans/archive/CONSOLIDATION-SUMMARY.md` to avoid reviewer confusion.
5. **Working tree not clean at handoff.** `git status --short` shows `M` on 8 `memdio-rs/bench/*` files (bench tooling, none under any Phase 6 file set). Not a blocker; C6's baseline `git status` snapshot should be captured at start of round 4.
6. **D-007 (1.3x semantic speedup re-introduction):** `grep -rn '1\.3x\|speedup' plans/phase6-execution-plan.md` returns only heading-number matches (`### 1.3` = subsection label, not a claim). `README.md` perf-table footnote (L28) already says "single-run measurements … Provenance not found." No chunk adds a "1.3x" string. **All 7 chunks are D-007 safe.**

## Recommended "do first" order

DAG (§4): `C1→C4`, `C2→C4`, `C3→C4`, `C4→C5→C6`; `C7` is a separate gated branch.

1. **C1 (Docs archivist) — do first.** No gate, no dep, largest surface (4 `git mv`s + new dir + `docs/README.md`). Fix plan-text typo (flag 4) before running.
2. **C3 (Plans librarian) — parallel with C1.** No gate. Create `plans/README.md` + `plans/archive/` skeleton; fix `phase3-linux-targets.md:320` typo; do §2-row10 "11→8" fix if flag 2 assigns it to C3; then leaf-move ~90 files.
3. **C2 (Root-docs) — RUN GATED.** Hold until user rules Q1/Q2/Q5; then execute chosen dispositions + `uv pip install -e . --dry-run` check.
4. **C4 (Claim corrector) — after C1+C2+C3 all done.** Re-grep `plans/stale-claims-recheck.md` ACTIVE list; fix in kept-live docs only (never `README.md` — C2's).
5. **C5 (Audit-trail scribe) — after C4.** Write `plans/reference-manifest.txt` + `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (or renamed path per flag 4).
6. **C6 (Verification engineer) — after C5.** Add `venv` to `SKIP_DIRS`; capture `git status` baseline; run §3 acceptance suite; report pass/fail.
7. **C7 (Ops-docs) — deferred.** Do not start in this execution window; re-scope once D-009/E6 released and flag 3's README split is written.

**Summary:** Start C1 first; C3 in parallel. C2 waits for the 3 user rulings. C4→C5→C6 strictly sequential. C7 strictly deferred until E6 gate is released.