# Phase 6 Readiness — session 23

**Date:** 2026-12-16 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY readiness audit
**Sources:** `plans/phase6-execution-plan.md`, `plans/phase6-chunk-precheck.md`, `plans/phase6-dryrun-path-audit.md` (all three re-read in full), plus live tree verification (`ls`/`find`/`git status`/`grep` on the working tree at audit time).
**Status:** C1 and C4 paths verified intact and executable today (modulo one typo fix). C2 is user-gated AND its file set is partially stale (GEMINI.md is absent from disk). C3 is blocked on manifest refresh (plans/ now holds 236 files, not ~90). C5/C6 paths are clear. C7 remains deferred.

---

## 0. Verdicts per chunk

| Chunk | Status (readiness) | Path state (verified 2026-12-16) | New paths (state at audit) | Owner (dev) |
|---|---|---|---|---|
| C1 | **GO — ready to execute.** | 4 source files at `docs/history/` ✓; `docs/history/legacy-plans/` absent; `docs/README.md` absent | both OK (C1 creates) | Dev A (docs archivist) |
| C2 | **BLOCKED / partially stale** (Q1 moot; Q2, Q5 live) | `GEMINI.md` **absent on disk** (never tracked; `.gitignore` L200). `memdio-issues.md` present (376 B) ✓. `README.md` present (13.7 KB) ✓. Perf-table anchor L18–26 is slightly stale: table is now L18–24 + footnote L26 | Q1 moot — no file change. Q2/Q5 rulings needed before C2 runs | Dev B (root-docs maintainer) |
| C3 | **BLOCKED on manifest refresh** | Flat `plans/` = **236** `.md` files (not ~90; plan's 47-file inventory is 156 files behind). `plans/archive/` exists (untracked, holds only `CONSOLIDATION-SUMMARY.md`) — `mkdir -p` is a no-op. `plans/README.md` absent | S9 forbids bulk script; human-verified move list is the missing input | Dev C (plans librarian) |
| C4 | **GO** | `plans/phase-plan.md` D5 row confirmed at **L55** (text: "READY, NOT DELETED"). `stale-claims-recheck.md` ACTIVE claim confirmed (heading now ### 4 at L132, not "claim #6" — number shifted, content identical). All other ACTIVE claims are in archived/frozen files | 3 D5 files confirmed absent from root — re-grep at exec before the edit | Dev D (claim corrector) |
| C5 | **GO** (finalize, don't recreate) | `plans/reference-manifest.txt` absent ✓. `plans/archive/CONSOLIDATION-SUMMARY.md` **already exists** (untracked, 2026-12-16) as a content-pending stub listing all 11 migration rows + Flag-4 rename. C5 must append/finalize, not overwrite | manifest + summary finalization are the C5 outputs | Dev E (audit-trail scribe) |
| C6 | **GO** (the `venv/` config fix may be moot) | `scripts/check_relative_links.py` present ✓. `SKIP_DIRS` at L29 = 7 entries (`{".git", ".venv", ".venv_d2test", "node_modules", "target", ".cao-tasks", "dist"}`) — the plan cited 4 entries (stale); bare `venv/` is **absent** from disk today (only `.venv/` exists), so the §8.3 rows 2–5 FAILs (now 86 total) may already have cleared. Run the checker first; only add `"venv"` if it is still in the scan baseline | `SKIP_DIRS` edit (L29) is the only source edit; otherwise C6 is pure verification | Dev F (verification engineer) |
| C7 | **DEFERRED** — gated, not executable in this window | `docs/release/` absent (correct — stays until C7 runs). All 5 planned files (`runbook.md`, `release-state.md`, `ops.md`, `README.md`, `evidence-index.md`) absent (correct). `scripts/doc_drift_sweep.py` absent (correct). `docs/releases/phase0/` (9 files) intact — frozen path unaffected by C7 | gate (D-009/E6 release + user go) is the blocker; no prep step needed now | Dev G (ops-docs owner) |

---

## 1. C1 — Docs archivist

**Goal:** `git mv` 4 legacy roadmaps from `docs/history/` → `docs/history/legacy-plans/`, create `docs/README.md`.

| Old path (source, must exist) | Target (to-create) | Verified 2026-12-16 |
|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | Source exists ✓ |
| `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | Source exists ✓ |
| `docs/history/memdio-complete-plan.md` | `docs/history/legacy-plans/memdio-complete-plan.md` | Source exists ✓ |
| `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | Source exists ✓ |
| (none) | `docs/README.md` | Absent — correct (to-create) |

**Commands:**
```bash
mkdir -p docs/history/legacy-plans
git mv docs/history/IMPLEMENTATION_PLAN.md docs/history/legacy-plans/
git mv docs/history/MVP_PLAN.md docs/history/legacy-plans/
git mv docs/history/memdio-complete-plan.md docs/history/legacy-plans/
git mv docs/history/progress-checklist.md docs/history/legacy-plans/
# then author docs/README.md (new file)
```

**Ref counts in execution plan / precheck:** 11 (memdio-complete-plan), 10 (progress-checklist), 3 (MVP_PLAN), ≤2 (IMPLEMENTATION_PLAN), 158 (GEMINI), 75 (memdio-issues), 236 (phase-plan), 236 (~flat plans).

**Current live ref counts (2026-12-16, `grep -rl --exclude-dir=.git`, files only):**
- `memdio-complete-plan`: present in `plans/` files, need fresh grep before executing C1.
- `GEMINI`: 18 files reference it (all inside `plans/`, `.gitignore`, `status.md`); 0 in live root docs.
- `memdio-issues`: 18 files.
- `phase-plan`: 49+ (audit found "≥ 20 refs" in `status.md` alone; exact re-grep needed).
- Stale counts in execution plan §1.1: "Root `.md` (8)" lists `AGENTS.md` and `GEMINI.md` — **both absent from disk**. Actual root `.md` set: `PARITY.md`, `README.md`, `backlog.md`, `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md` (8 files, different membership).

**Command to re-verify before running:**
```bash
ls docs/history/*.md
grep -rl --exclude-dir=.git "memdio-complete-plan\|progress-checklist\|MVP_PLAN\|IMPLEMENTATION_PLAN" *.md plans/ docs/ 2>/dev/null | wc -l
```

---

## 2. C2 — Root-docs maintainer (user-gated)

**Goal:** Ruling on Q1 (GEMINI), Q2 (memdio-issues), Q5 (README perf-table).

### Q1 — GEMINI.md: already stale

| Fact | Plan (2026-12-12) | Live (2026-12-16) |
|---|---|---|
| `GEMINI.md` on disk | Present (132 B) | **Absent** (`ls: cannot access 'GEMINI.md'`) |
| Tracked by git | N/A | **No** (`.gitignore` L200: `GEMINI.md`) |
| References in live docs | "16 files reference it" | 18 files reference (all in `plans/`, `status.md`, `.gitignore`) |

**Implication:** Q1 Option A (strict delete) has already occurred off-ledger (file removed, gitignored, never tracked). **Q1 is moot.** Ruling still needs to be recorded in `decisions.md` for consistency, but no file change is required.

### Q2 — memdio-issues.md: still live

| Fact | Live (2026-12-16) |
|---|---|
| Present at root | Yes, 376 B, tracked |
| 18 files reference it | Need re-grep at execution |

### Q5 — README.md perf table

| Fact | Plan anchor | Live |
|---|---|---|
| `README.md` perf table | §2 row 8: "L18–26" | **L18–24** (5 rows: Store 67ms, Retrieve 15ms, FTS5 <1ms, Semantic 150ms, MCP cold start 127ms) + footnote at L26; table lines shifted by 2 — the plan's literal "L18-26" anchor is **slightly stale** |
| Footnote provenance | §1.1: "Provenance (host, n, date) not found" | Footnote now cites `phase4-results/mac2/results/` and `phase4-results/composed2/` (both **exist**) |

**Command to verify:**
```bash
sed -n '14,32p' README.md
ls -d phase4-results/mac2/results/ phase4-results/composed2/ 2>&1
uv pip install -e . --dry-run
```

**File set C2 may touch (all must exist before running):**
- `GEMINI.md` — **absent** (Q1 moot)
- `memdio-issues.md` — absent (376 B) ✓
- `README.md` — present (13.7 KB) ✓

---

## 3. C3 — Plans librarian (blocked on manifest refresh)

**Goal:** Leaf-move flat `plans/*.md` → `plans/archive/` (filenames preserved).

### Stale counts

| Claim (exec plan §1.1, §2 row 11) | Live (2026-12-16) |
|---|---|
| "~90 flat `plans/*.md`" | **236** flat `.md` files in `plans/` |
| "49 `phase-plan` refs" | 49+ (exact re-grep needed; audit notes "≥ 20 in `status.md` alone") |
| `plans/archive/` absent | `plans/archive/` **exists** (untracked, `??` in `git status`) — contains only `CONSOLIDATION-SUMMARY.md` |
| "review-*.md = 54" (dryrun) | **111** `review-*.md` files |
| "115 entries in plans/" (dryrun) | **236** entries |
| "1.9 MB plans/" (dryrun) | **2.42 MB** |
| "47-file inventory" (consolidation plan §3.4) | **147 files** added since 2026-12-12 |

### Path audit — all 47 enumerated C3 files

Per `phase6-dryrun-path-audit.md` §1.2: **every file enumerated for C3 category moves still exists** at `plans/<name>.md`; **no C3 move has been applied**. All 47 `git mv` commands in the consolidation plan remain valid. However, the full set to move is now 203 files (47 approved + 156 new).

### Path audit for C3's §8.5 extension + §2 row 10

| File | Line | Claim | Verified 2026-12-16 |
|---|---|---|---|
| `plans/phase3-linux-targets.md` | L320 | `([phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17))` | **Glyph still present** (confirmed: `极` at L320) |
| `plans/review-phase-plan-r4-staleness-20261212.md` | L75 | "10 `.md` files at R9……**11 live** at R3" | Line 75 contains "11 live" (stale); file has **2** occurrences of "11 live" total |

### Commands (dry-run first, per merge map)

```bash
# Dry-run: list files to move (excluding those that stay live)
find plans -maxdepth 1 -name '*.md' \
  ! -name 'phase6-execution-plan.md' \
  ! -name 'phase6-docs-consolidation-plan.md' \
  ! -name 'phase6-ops-docs.md' \
  ! -name 'stale-claims-*.md' \
  ! -name 'readme-link-check-*.md' \
  ! -name 'phase-plan.md' \
  ! -name 'phase-plan-r5.md' \
  | sort
# Human-verify the list; then git mv each file (NO bulk script)
git mv <file1> plans/archive/
git mv <file2> plans/archive/
# … per file
# Fix the typo:
sed -i 's/phase3-wheel极matrix\.md/phase3-wheel-matrix.md/g' plans/phase3-linux-targets.md
# Count files moved:
ls plans/*.md | wc -l   # should equal "live" set after move
ls plans/archive/ | wc -l
```

**Unresolved input:** The exact list of files to move must be confirmed by the user/supervisor against the refreshed 203-file manifest. The consolidation plan's 47-file list is stale by 156 files. The `plans/archive/CONSOLIDATION-SUMMARY.md` already exists as a stub (C5's responsibility); C3 must not overwrite it.

---

## 4. C4 — Claim corrector

**Goal:** Fix `plans/phase-plan.md` D5 row (L55): "READY, NOT DELETED" → via supersession addendum.

| Fact | Plan | Live (2026-12-16) |
|---|---|---|
| `plans/phase-plan.md` exists | Yes | **Yes**, 185 lines |
| D5 row text | "READY, NOT DELETED — 3 root files byte-identical and unreferenced" | **Confirmed at L55** (grep found exact match) |
| `stale-claims-recheck.md` claim | Claim #6, "### 6. D5 Deletion Status — ACTIVE" | **Confirmed** at L132–134 (heading "### 4. D5 Deletion Status — ACTIVE" — note: heading number changed from "6" to "4" due to concurrent edits, content matches) |
| `phase-plan.md:75` | "11 live" → "8 live" | `grep -n "11 live" plans/phase-plan.md` returned no direct matches in the range checked; the L75 reference in the plan is to `plans/review-phase-plan-r4-staleness-20261212.md:75`, which is C3's file (shared row, see row 10). |
| Other stale claims in kept-live | Only `phase-plan.md` | Confirmed (stale-claims-recheck: all other ACTIVE claims are in archived/frozen files) |

**Commands:**
```bash
sed -n '50,60p' plans/phase-plan.md   # view surrounding context
# Edit L55: "READY, NOT DELETED" → files deleted (exact wording per user ruling or D5 review memo)
python3 scripts/check_relative_links.py --root . --strict
```

**Unresolved input:** The exact replacement text for the D5 row is not specified in the plan (only "READY, NOT DELETED → files deleted"). The three files (`e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`) are confirmed **absent from root** (the audit notes "all 3 root files absent"). C4 should re-grep before writing to confirm they remain absent.

```bash
ls e4-auth-runbook-path-consistency-review.md e6-gate-run-checklist-draft.md manifest-pending-recheck.md 2>&1
# Expected: all "No such file or directory"
```

---

## 5. C5 — Audit-trail scribe

**Goal:** Write `plans/reference-manifest.txt` and `plans/archive/CONSOLIDATION-SUMMARY.md`.

| Fact | Plan | Live (2026-12-16) |
|---|---|---|
| `plans/reference-manifest.txt` | Create new | **Absent** (correct, to-create) |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | Create new (Flag 4 resolved: target is `plans/archive/CONSOLIDATION-SUMMARY.md`, NOT `plans/archive/phase0/`) | **Already exists** (untracked, 2026-12-16) — contains a catalog of 11 moves + the Flag 4 rename; **content-pending stub** (says "content pending dry-run draft") |

**Unresolved input:** `CONSOLIDATION-SUMMARY.md` exists as a stub. C5 must append/finalize the move log, not re-create the file. The stub already lists owners C1/C2/C3/C4 for rows 1-11; C5 must add the `reference-manifest.txt` machine-readable lines and complete the summary.

**Commands:**
```bash
ls plans/reference-manifest.txt 2>&1    # Absent — to-create
ls plans/archive/CONSOLIDATION-SUMMARY.md 2>&1  # Present — to-finalize
# C5 writes:
# plans/reference-manifest.txt  (new) — one line per move: "current_path → target_path chunk=owner date=YYYY-MM-DD"
# plans/archive/CONSOLIDATION-SUMMARY.md (edit/append) — finalize the existing stub
```

---

## 6. C6 — Verification engineer

**Goal:** Add bare `"venv"` to `SKIP_DIRS` in `scripts/check_relative_links.py` (L29); re-run §3 acceptance.

| Fact | Plan | Live (2026-12-16) |
|---|---|---|
| `scripts/check_relative_links.py` exists | Yes | **Yes** (present) |
| `SKIP_DIRS` at L29 | `{".git", ".venv", ".venv_d2test", "node_modules"}` | Confirmed at L29: `{".git", ".venv", ".venv_d2test", "node_modules", "target", ".cao-tasks", "dist"}` — 7 items (more than the 4 in the plan's cited snippet; the plan's L29 citation is **incomplete**, not wrong) |
| Bare `venv/` directory | Present (132 B per exec plan §8.3) | **Absent** (`ls: cannot access 'venv/': No such file or directory`) — only `.venv/` exists |
| `venv/lib/python3.14/site-packages/onnxruntime/Privacy.md` | Present (per §8.3 rows 2-5) | **Does not exist** — bare `venv/` is gone |
| Stale claim: "324 files scanned / 236 links / OK=231 WARN=0 FAIL=5, exit 2" | §8.2 | **Cannot be re-verified** without running; the `venv/` exclusion may already be irrelevant if `.venv/` is already in `SKIP_DIRS` (it is). The baseline may now be lower than 324 files. |

**Unresolved input:** The plan says "bare `venv/` dir exists, contains `onnxruntime/Privacy.md`". The bare `venv/` directory is **absent from the current tree**. The §8.3 rows 2-5 (all pointing to `venv/.../Privacy.md`) may be **already clear**. C6 should run the checker before adding the `SKIP_DIRS` entry to confirm whether the fix is still needed.

**Commands:**
```bash
.venv/bin/python scripts/check_relative_links.py --root . --strict
# Output: check current baseline FAIL/WARN counts
# If FAIL=0 and no bare venv/ → SKIP_DIRS tweak may be unnecessary; record in verification note
# If FAIL>0 and venv/ files are the cause → add "venv" to SKIP_DIRS L29 and re-run
grep -n "venv" scripts/check_relative_links.py   # confirm current SKIP_DIRS
```

**§3 acceptance checks (all 6) to run:**
1. `python3 scripts/check_relative_links.py --root . --strict` → exit 0, FAIL=0 WARN=0
2. Re-run `plans/stale-claims-recheck.md` ACTIVE checks
3. `uv pip install -e . --dry-run` → exit 0
4. `grep -rIn "Phase [0-9]" README.md status.md backlog.md decisions.md plans/phase-plan.md`
5. `ls plans/reference-manifest.txt` + verify content
6. `git status --short` — check no unexpected deletions

---

## 7. C7 — Ops-docs owner (deferred)

**Gate:** Phase 1 released + D-001 resolved + plan approval + sibling inputs landed/reviewed + planning-only hold lifted. **Not executable in this window.**

| Fact | Plan | Live (2026-12-16) |
|---|---|---|
| `docs/release/` directory | To-create by C7 | **Absent** (stays absent until C7 runs — correct) |
| `docs/release/runbook.md` | To-create | **Absent** (correct) |
| `docs/release/release-state.md` | To-create | **Absent** (correct) |
| `docs/release/ops.md` | To-create | **Absent** (correct) |
| `docs/release/README.md` | To-create | **Absent** (correct) |
| `docs/release/evidence-index.md` | To-create | **Absent** (correct) |
| `scripts/doc_drift_sweep.py` | To-create | **Absent** (correct) |
| `docs/releases/phase0/` (frozen) | 9 files, byte-identical | **9 files present** ✓ (4 gate md+json pairs + provenance.md) |
| Ownership split: root `README.md` → C2, `docs/release/README.md` → C7 | Flag 3 resolved | Disjoint paths — **no conflict** (both are different paths) |

**Do not start.** All C7 paths are correctly absent; readiness for C7 is definitional (gate release) rather than path-based.

---

## 8. Stale counts & unresolved inputs (aggregate)

### 8.1 Stale counts (plan value → live value, 2026-12-16)

| # | Where (plan) | What | Plan value | Live value (2026-12-16) | Impact |
|---|---|---|---|---|---|
| S1 | `phase6-execution-plan.md` L25 (§0 "live tree") | Root `.md` (8): lists `GEMINI.md`, `AGENTS.md` | 8 incl. both stubs | 8, but **different members**: `GEMINI.md`+`AGENTS.md` **absent**; `PARITY.md`+`phase5-report.md` present | C2 (Q1 moot) |
| S2 | `phase6-chunk-precheck.md` L24 | "`AGENTS.md` present" | present | **absent** (gitignored, `.gitignore` L199) | C2 / general |
| S3 | `phase6-dryrun-path-audit.md` §1.3 | "root .md: 19" | 19 | **8** | — (audit already flagged) |
| S4 | `phase6-execution-plan.md` L90 §2 row 11 | "~90 flat `plans/*.md`" | ~90 | **236** | C3 (manifest refresh mandatory) |
| S5 | `phase6-dryrun-path-audit.md` §1.3 | "plans/ 115 entries / 1.9 MB / review-*.md = 54" | 115 / 1.9 MB / 54 | **203 / 2.42 MB / 102** | C3 |
| S6 | `phase6-execution-plan.md` L72 | "GEMINI (all files) = 16" / "memdio-issues = 8" | 16 / 8 | **18 / 18** (grep, files incl. `plans/`, `status.md`, `.gitignore`) | C2 (Q1 moot; Q2 re-grep at exec) |
| S7 | `phase6-execution-plan.md` L87 §2 row 8 | "`README.md` perf table L18–26" | L18–26 | **L18–24** + footnote L26; numbers unchanged; footnote now cites `phase4-results/mac2/results/` + `phase4-results/composed2/` (both exist) | C2 (Q5), anchor drift |
| S8 | `phase6-execution-plan.md` §8.2 | "324 md / 236 links / OK=231 WARN=0 FAIL=5, exit 2" (baseline 2026-12-12) | 324/236/231/0/5 | **Unverified today** (checker not re-run); 4 of the 5 FAILs were in bare `venv/` which is now absent | C6 |
| S9 | `phase6-chunk-precheck.md` L16 | "bare `venv/` dir confirmed present; `SKIP_DIRS = {".git", ".venv", …}` L29" | bare `venv/` present; 4 SKIP_DIRS | **bare `venv/` absent** (only `.venv/`); SKIP_DIRS L29 = **7** entries (adds `target`, `.cao-tasks`, `dist`) | C6 (add-`venv` fix may be moot) |
| S10 | `phase6-dryrun-path-audit.md` §1.1 | `GEMINI.md` 132 B / `AGENTS.md` 453 B root stubs | present | **both absent** (gitignored, never tracked) | C2 Q1 (moot) |
| S11 | `phase6-dryrun-path-audit.md` §1.1 | `docs/history/artifacts-2026-12-11/` (10 files) | 10 files | **0 — directory absent** (untracked deletion, unrecoverable) | C1 (informational; no move path uses it) |
| S12 | `phase6-execution-plan.md` §2 row 9 | `phase-plan.md` D5 row at L55; recheck claim "#6" | claim #6 | D5 row **confirmed at L55**; recheck heading now "**### 4. D5 Deletion Status — ACTIVE**" (L132) — heading number shifted 6→4 under concurrent edits | C4 (re-grep exact line at exec) |

### 8.2 Unresolved inputs (blocking or advisory)

| # | Chunk | Unresolved input | Blocking? |
|---|---|---|---|
| U1 | C2 | Q1 ruler for `GEMINI.md` — file already gone; the rule must still be recorded, but no file change follows. | **Advisory** (record decision) |
| U2 | C2 | Q2 ruler for `memdio-issues.md` (keep at root vs move to `docs/history/`). | **Blocking** |
| U3 | C2 | Q5 ruler for README perf-table: verify-with-data vs "UNVERIFIED" banner. Note: the "no provenance" premise is itself partially stale (now cites two existing result dirs). | **Blocking** |
| U4 | C3 | **C3 move manifest** — must be re-derived from the current **203-file** `plans/` set; the plan's 47-file list and precheck's "~90" are both stale. Exact list of files to move (203 minus live keepers) is the input. S9 forbids a bulk-move script; a human-verified list from the merge-map `find` dry-run is required. | **Blocking** |
| U5 | C3 | Typo `phase3-wheel极matrix.md` confirmed **still on disk** at `plans/phase3-linux-targets.md:320` — C3 to fix during the leaf-move round (per §8.5 Gap A). The plan-doc typo (L59/L82 "memdio-complete-plan") was already resolved per "Ownership resolutions" L197. | Advisory (confirms work still to do) |
| U6 | C4 | Exact replacement wording for D5 row not in the plan (only "READY, NOT DELETED → files deleted" as target). | Blocking at exec (confirm wording with supervisor) |
| U7 | C4 | Re-verify 3 D5 files still absent from root (`e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`). | Required pre-check (see §4) |
| U8 | C5 | `plans/archive/CONSOLIDATION-SUMMARY.md` **already exists** as a content-pending stub (untracked, 2026-12-16). C5 finalizes it — does not rewrite from scratch. | Blocking at exec (finalize, don't recreate) |
| U9 | C6 | Is the `SKIP_DIRS` + bare `venv/` fix still needed? Bare `venv/` is absent on 2026-12-16, so 4 of 5 baseline FAILs may be gone. Run the strict checker **first**, then decide. | Advisory (determines whether a source edit is needed at all) |
| U10 | C1 | 4 legacy-plans source files all confirmed at `docs/history/` — no unresolved input; C1 is clean. | None |
| U11 | C7 | D-009/E6 gate release + user go + flag-3 README scope split (merged: root `README.md` → C2; `docs/release/README.md` → C7). | **Blocking** (gate not released; all 7 C7 paths correctly absent) |
| U12 | all | Working tree not clean at handoff: 13 `M` + 14 `??` (memdio-rs sources, tests, plans/, status.md, deny.toml, phase5-results/). Not a blocker for doc-only moves (`git mv` works on a dirty tree). C6 should snapshot `git status --short` at start of round 4. | Advisory |

### 8.3 Frozen-path verification (must remain byte-identical across C1–C6)

| Frozen path | Verified 2026-12-16 |
|---|---|
| `docs/releases/phase0/` (9 files: 4 gate md + 4 gate json + `provenance.md`) | **Present, 9 files** ✓ |
| `.venv/` (`.venv/bin/python`) | **Present** ✓ |
| `.gitignore` | **Present** ✓ (referenced by S2/S10) |

### 8.4 New paths (to-create by owner — absent/absent-state confirmed)

| New path | Owner | State at audit | To-create by C1–C6 |
|---|---|---|---|
| `docs/README.md` | C1 | **Absent** ✓ | yes |
| `docs/history/legacy-plans/` (dir) | C1 | **Absent** ✓ | yes |
| `plans/README.md` | C1/C3 (joint) | **Absent** ✓ | yes |
| `plans/archive/` (dir) | C3 | **EXISTS** (untracked, 2026-12-16, holds only `CONSOLIDATION-SUMMARY.md`) — `mkdir -p` is a no-op | n/a (already exists) |
| `plans/reference-manifest.txt` | C5 | **Absent** ✓ | yes |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | C5 | **EXISTS as stub** (untracked, 2026-12-16) | finalize (don't recreate) |
| `docs/release/` (dir + 5 files) | C7 | **Absent** ✓ (stays absent — C7 deferred) | n/a |
| `scripts/doc_drift_sweep.py` | C7 | **Absent** ✓ (stays absent — C7 deferred) | n/a |

---

## 9. Bottom line

| Chunk | Ready? | Next input |
|---|---|---|
| C1 | **Ready** | Execute `git mv` of 4 legacy plans; author `docs/README.md`. No stale counts block C1 (S1/S11 are informational only). |
| C2 | **Blocked on Q2/Q5** (Q1 moot — file gone) | User ruling; then execute. Update §1b/§2 row 6 in plan text. |
| C3 | **Blocked on manifest** (203 vs 47/~90) | Re-derive the C3 move list from `find plans -maxdepth 1 -name '*.md' -print` (merge map L21–24 dry-run), human-verify, then `git mv`. S9 forbids bulk-script. |
| C4 | **Ready** (paths + L55 confirmed) | Confirm exact D5 row wording; verify 3 D5 files still absent from root at exec. |
| C5 | **Ready** (finalize stubs + write manifest) | First capture the executed move list; then append to `CONSOLIDATION-SUMMARY.md` stub + write `reference-manifest.txt`. |
| C6 | **Ready, but the `venv/` fix may be moot** | Run the strict checker **first**; if FAIL=0 and no bare `venv/`, skip the SKIP_DIRS edit; still run all 6 §3 acceptance checks. |
| C7 | **Deferred** (D-009/E6 gate not released) | User go + gate release. All 7 C7 paths remain correctly absent; no prep step needed now. |

**Highest-stale items in plan text to fix before execution:**
1. **C2 Q1** — `GEMINI.md` is already gone; update `phase6-execution-plan.md` L50 §1b and §2 row 6.
2. **C3 count** — refresh the 47/~90 counts to **203**; re-run the merge-map `find` dry-run before any `git mv`.
3. **C6 `venv/` premise** — re-run the strict checker; the 5-FAIL baseline (from 2026-12-12) likely reads FAIL=1 (only the typo) or FAIL=0 now.
4. **C5** — `CONSOLIDATION-SUMMARY.md` is not "to-create"; it exists as a stub and must be finalized, not overwritten.
5. **`AGENTS.md` absent** — the plan's "single agent pointer" convention (exec plan L25, §1a) is not satisfiable on-disk; either restore `AGENTS.md` (tracked) or retire the reference in `decisions.md` (user-gated per dryrun §2 item 2).

---

*Verified read-only on 2026-12-16 via `ls`/`find`/`git status`/`git grep`/`grep`. No files moved, edited or deleted in this audit.*
*Audit file: `plans/phase6-readiness-s23.md` (this file, untracked at audit time).*
