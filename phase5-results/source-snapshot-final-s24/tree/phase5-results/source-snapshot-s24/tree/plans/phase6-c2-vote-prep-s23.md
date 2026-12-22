# Phase 6 C2 Vote Prep — Session 23

**Task:** Draft precise decision questions and options for Q1 GEMINI, Q2 memdio-issues, and Q5 README perf-table. No edits to source files; CRITICAL no git mutations.
**Date:** 2026-12-16 (session 23)
**Mode:** VOTE PREP (analysis only, no choice made)
**Chunk:** C2 "Root-docs maintainer" (Dev B) in `plans/phase6-execution-plan.md` §4 (L155-158).

---

## Overview of Current State

**Owned file set (§4 L157):** `GEMINI.md` (edit/delete/banner), `memdio-issues.md` (edit/move), `README.md` (perf-table edit at L18-26 only). No other file.

**Critical live facts (verified 2026-12-16, read-only):**
- `GEMINI.md` is **ABSENT** on disk, **gitignored** (`.gitignore` L200)
- `AGENTS.md` is **ABSENT** on disk at repo root
- `memdio-issues.md` is present, 376 B, tracked, dated log (session 4, 2026-12-11 entry)
- `README.md` perf table: L18-26 (5 rows), footnote L28
- Phase 4 evidence dirs exist: `phase4-results/mac2/results/`, `mac/results/`, `composed2/results`

**Reference counts (live tree, not planning assumptions):**
- `GEMINI` references: **158** lines across files (not 16 as brief stated)
- `memdio-issues` references: **75** lines across files (not 8 as brief stated)

---

## Q1 — GEMINI live disposition

**Exact question (execution plan §5 item 1, L197; consolidation plan §7 Q1, L407; merge map L198):**
`GEMINI.md` keep-or-move: **strict delete** (→ single-pointer convention) **or** **banner in-place** as a secondary/legacy pointer?

**Options as written:**

### Option A (Strict Delete)
- **Action:** `git rm GEMINI.md` (file already absent, so would fail; needs restore first)
- **Refs to update:** 158 `GEMINI` references across files (execution plan L72, L85; today's live hits: `status.md` L284, `.gitignore` L200, 13 files under `plans/`)
- **Gitignore impact:** `.gitignore` L200 still lists `GEMINI.md`; would need update to remove entry
- **Success criterion (consolidation plan L420):** "Root contains exactly one agent pointer (`AGENTS.md`)"
- **Status:** `AGENTS.md` is absent, so this criterion is **not met** by deletion alone
- **Consequences:**
  - Single agent pointer convention; no legacy pointer remains
  - `status.md` L284 claim that root set includes `GEMINI.md` becomes stale (needs correction)
  - Refs cleanup done now; 158 references become dead links
  - `.gitignore` L200 entry removed
  - Requires restoring `GEMINI.md` first to `git rm` it, then deleting it

### Option B (Lenient Banner)
- **Action:** Keep `GEMINI.md` (it's absent, gitignored) → must re-create with banner, or banner is moot
- **Refs to update:** **Zero** mass ref updates required; 158 refs keep resolving if file exists
- **Banner text:** Two versions exist (merge map L56 vs consolidation plan L247)
  - Merge map: `> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**`
  - Consolidation plan: `UNVERIFIED — needs Phase 4 benchmark data`
  - Exact string needs fixing when ruling
- **Gitignore impact:** `.gitignore` L200 would keep it untracked unless changed (outside C2's file set)
- **Success criterion (L420):** becomes "two pointers (`AGENTS.md` + bannered `GEMINI.md` per operator decision)"
- **Consequences:**
  - No mass ref updates; cleanup deferred
  - Banner requires re-creating `GEMINI.md` (outside C2's file set)
  - `.gitignore` L200 entry remains (or needs separate owner)
  - 158 references stay valid

**Documented recommendation (not a ruling):** consolidation plan L125 recommends Option A ("strict single pointer convention"); calls `GEMINI.md` byte-identical redundant content per HANDOFF-2026-12-11-supervisor-restart.md observations.

**Exact doc lines involved:**
- `plans/phase6-execution-plan.md`: L25, L50, L72, L85, L157, L158, L197, L213
- `plans/phase6-docs-consolidation-plan.md`: L31, L101, L121, L123, L125, L150, L248-249, L336, L381, L407, L420
- `plans/phase6-docs-merge-map.md`: L45, L198, L209
- `plans/phase6-chunk-precheck.md`: C2 row, flag 1
- `.gitignore`: L200
- `status.md`: L284

---

## Q2 — memdio-issues disposition

**Exact question (execution plan §5 item 2, L198; consolidation plan §7 Q3, L409; merge map L199):**
`memdio-issues.md` disposition: **keep at root as live tracker** **or** **move to `docs/history/`** (if static archival content)?

**Options as written:**

### Option A (Keep at Root)
- **Action:** No change
- **Refs to update:** **Zero** ref churn
- **File size:** 376 B, dated log with one session entry ("## 2026-12-11 (session 4)")
- **Content:** Worker CRC-mismatch report, "Not a blocker; flagged for a future store-integrity check."
- **Evidence on static vs live:** Consolidation plan L444 notes author did not read file to decide; either reading is defensible
- **Consequences:**
  - Root keeps one more `.md`
  - `docs/history/` stays free of it
  - `status.md`/`phase-plan*.md` descriptions of it as untracked are stale (it is tracked)
  - If file is actually live, moving it would hide tracker → future issues filed at wrong place (but we're not moving)

### Option B (Move to docs/history/)
- **Action:** `git mv memdio-issues.md docs/history/`
- **Refs to update:** 75 `memdio-issues` references across files (execution plan L72, L86; merge map L46)
- **Refs locations:**
  - `plans/phase-plan-r3.md`: L231/L339
  - `plans/phase-plan-r4.md`: L247
  - `plans/phase-plan-r5.md`: L254
  - `plans/review-phase-plan-r4-staleness-20261212.md`: L17, L75
  - `plans/review-r11-phase-plan-r3.md`: L25
  - `plans/review-r12-phase-plan-r4.md`: L65
  - All are historical records (no active use)
- **Move target:** `docs/history/` is **not frozen** (only `docs/releases/phase0/*` is frozen), so move-not-delete respects D-006 default
- **Consequences:**
  - 75 references need rewrite
  - Move-not-delete respects D-006 default (archive, not delete)
  - If file is actually live, moving it hides a live tracker inside archive directory → future issues may be filed at wrong place
  - Cleaner root directory (reduces root `.md` count)

**Exact doc lines involved:**
- `plans/phase6-execution-plan.md`: L25, L51, L72, L86, L157, L158, L198
- `plans/phase6-docs-consolidation-plan.md`: L36, L151, L250, L409, L444
- `plans/phase6-docs-merge-map.md`: L46, L199
- Live references today: 75 lines across 14 files (mostly historical records)

---

## Q5 — README perf-table sourcing

**Exact question (execution plan §5 item 5, L201; consolidation plan §7 Q2, L408; merge map L56):**
`README.md` perf-table source (L18-26): **verify each number against a ≥5-repeat median+IQR report** **or** **mark the table "UNVERIFIED — needs Phase 4 benchmark data."**?

**Current table text (README.md L18-26 + footnote L28):**

```
## Performance

| Operation | Time |
|-----------|------|
| Store memory | 67ms¹ |
| Retrieve memory | 15ms¹ |
| Word search (FTS5) | <1ms¹ |
| Semantic search | 150ms¹ |
| MCP server cold start | 127ms¹ |

¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. For verified timing results with median+n statistics, see Phase 4 results (`phase4-results/mac2/results/`). For the four-cell cross-host composition (Mac Mini short/long + Agent37 short/long, with Agent37 non-decision grade), see `phase4-results/composed2/`.
```

**Options as written:**

### Option A (Verify)
- **Action:** Trace each number to a ≥5-repeat median+IQR report and document sourcing (inline citation or footer)
- **Refs locations:**
  - `README.md`: L18-26 (table), L28 (footnote)
  - `plans/phase6-execution-plan.md`: L39, L87, L157, L158, L201
  - `plans/phase6-docs-consolidation-plan.md`: L29, L149, L245-247, L408
  - `plans/phase6-docs-merge-map.md`: L52-56
  - `plans/phase6-chunk-precheck.md`: C2 row, flag 1
  - `plans/readme-link-check-20261212.md`: no broken links (so only sourcing at stake)
  - `decisions.md` D-007 (L50-60): no 1.3x speedup claim may be re-introduced
- **Evidence dirs exist:** `phase4-results/mac2/results/`, `mac/results/`, `composed2/results`
- **Challenge:** mapping each of 5 table numbers to a ≥5-repeat median+IQR figure must be demonstrated, not assumed
- **D-007 constraint:** must not re-introduce the "1.3x semantic speedup" claim; replacement numbers must be plain latencies, not a speedup claim
- **Consequences:**
  - Highest confidence, most work
  - Any number that cannot be traced blocks the option
  - Requires per-number provenance (host, n, date)
  - May need new benchmark runs (outside C2, needs host and operator authorization)
  - Table unchanged, only footnote updated

### Option B (Banner)
- **Action:** Keep the table, wrap it in `> **UNVERIFIED** — needs Phase 4 benchmark data confirmed.`
  - Merge map L56: `> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**`
  - Consolidation plan L247: `UNVERIFIED — needs Phase 4 benchmark data`
  - Exact string needs fixing when ruling
- **Scope limitation:** C2 may edit **L18-26 only** (execution plan L157); a footer/inline-source edit or a banner touching L28 raises a scope question for the operator
- **Consequences:**
  - Fast, honest, low risk
  - Table stays for reference
  - README carries explicit unverified marker until later Phase 4 refresh
  - No number changes
  - No D-007 exposure

**Exact doc lines involved:**
- `README.md`: L18-26 (table), L28 (footnote)
- `plans/phase6-execution-plan.md`: L39, L87, L157, L158, L201
- `plans/phase6-docs-consolidation-plan.md`: L29, L149, L245-247, L408
- `plans/phase6-docs-merge-map.md`: L52-56
- `plans/phase6-chunk-precheck.md`: C2 row (README L18-26 sourcing), flag 1
- `plans/readme-link-check-20261212.md`: no broken relative links in README
- `decisions.md` D-007 (L50-60): no 1.3x speedup claim may be re-introduced

---

## Cross-Ruling Notes (no choice made)

- All three rulings gate only C2; C1 and C3 can run in parallel without waiting (chunk precheck flag 1)
- The plans' "8 root `.md`" snapshot no longer matches the tree: `GEMINI.md` and `AGENTS.md` are absent, `PARITY.md` and `phase5-report.md` are present
- No ruling below touches `docs/releases/phase0/*` (frozen) and none re-introduces the D-007 1.3x claim
- `python3 scripts/check_relative_links.py` currently exits 2 (FAIL=86, 85 of them `.cao-tasks` links) — cannot be used as C2's exit gate until scoped (README-only) or `.cao-tasks` links addressed elsewhere

---

## Summary of Changes by Option

| Ruling | Option A (Delete/Keep/Verify) | Option B (Banner/Move/Mark) |
|--------|-------------------------------|-----------------------------|
| **Q1 GEMINI** | Delete file, update 158 refs, remove from .gitignore | Re-create with banner, 0 ref updates, .gitignore stays |
| **Q2 memdio-issues** | Keep at root, 0 ref churn | Move to docs/history/, update 75 refs |
| **Q5 README** | Verify each number, update footnote, no table change | Add banner, no number changes, low risk |
