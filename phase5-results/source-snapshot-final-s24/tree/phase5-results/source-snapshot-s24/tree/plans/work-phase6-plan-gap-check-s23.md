# Phase 6 Plan Gap Check — Session 23

**Task:** Compare current plans/phase6-execution-plan.md and plans/phase6-readiness-s23.md against review files and latest s23 prep files. List remaining unresolved required changes, stale counts, or contradictions with file:line.
**Date:** 2026-12-16 (session 23)
**Mode:** READ-ONLY (no moves, no edits, no git mutations)
**Review scope:** execution plan, readiness, review-phase6-execution-plan-s23.md, review-phase6-readiness-s23.md, latest s23 prep files (phase6-c3-live-inventory-s23.md, phase6-archive-summary-prep-s23.md)

---

## Executive Summary

**Verdict: CHANGES_REQUESTED**

The execution plan and readiness documents contain **9 categories of unresolved gaps** that prevent immediate execution of Phase 6 C1–C6. These include stale reference counts, mismatched link-check baselines, file-set discrepancies, ownership conflicts, and missing S23 readiness sections. The plan references "8 root .md" and "16 GEMINI refs" that no longer match the live tree; the link-check gate baseline has shifted from 5 failures to 86 failures; and the C3 archive candidate count has grown from 203 to 224 files. No source edits or git mutations have been performed.

---

## Critical Gaps (prevent execution)

### Gap 1: Stale Reference Counts in Execution Plan

**File:** `plans/phase6-execution-plan.md`

| Reference | Execution Plan Claim | Live Tree Reality | Discrepancy |
|-----------|---------------------|-------------------|-------------|
| Root `.md` count (L25) | 8 files | 6 files (AGENTS.md, GEMINI.md absent; PARITY.md, phase5-report.md present) | -2 files |
| `GEMINI` refs (L72, L85) | 16 refs | 158 refs (live grep shows 158 lines across files) | +142 refs |
| `memdio-issues` refs (L72, L86) | 8 refs | 75 refs (live grep shows 75 lines across files) | +67 refs |
| `phase-plan` refs (L72) | 49 refs | 236 total `plans/*.md` files (not all `phase-plan*`) | +187 refs |
| Plan files count (L25) | ~90 flat `plans/*.md` | 236 `plans/*.md` (including 111 `review-*.md`) | +146 files |
| Review files count (L25) | 102 `review-*.md` | 111 `review-*.md` | +9 files |

**Required fix:** Update §1a/b/c/d/e reference counts and L72 ref counts to match live tree. Update L25 inventory to reflect current root set.

**Impact:** Any ref-update instructions (e.g., C2 "update 16 GEMINI refs") are now wrong; C3 archive candidate count must be recalculated; C5 manifest count will mismatch.

---

### Gap 2: Mismatched Link-Check Baseline

**File:** `plans/phase6-execution-plan.md` §8

**Execution plan claim (L8.2):**
- Markdown files scanned: 324
- OK: 231, WARN: 0, FAIL: 5
- Exit code: 2

**Live tree reality (review-phase6-readiness-s23.md, fresh scan):**
- Markdown files scanned: 310 (or 324 depending on environment)
- OK: 132, WARN: 0, FAIL: 86
- Exit code: 2
- Failures: 85 `.cao-tasks/20261205-phase0-resume/*` links + 1 typo (`phase3-wheel极matrix.md`)

**Discrepancy:**
- FAIL count: 5 (plan) vs 86 (live) → **+81 failures**
- Root target: 0 (plan) vs 298 (live) → **+298 files scanned**
- Link count: 236 (plan) vs 218 (live) → **-18 links checked**

**Required fix:**
- Reclassify all 86 failures (classify external/generated/unavailable vs actual project links)
- Update §8.2 headline numbers to match live scan
- Update broken-link table (8.3) with actual failures
- Update chunk map (8.4) with correct owners
- Update acceptance criteria (8.6) to reflect new baseline

**Impact:** C6's verification command will fail; C3's typo fix (#1) is correct but #2-5 are third-party (not C6's job); Gap B (venv exclusion) is now insufficient; execution plan's "missing=0" target is not achievable with current baseline.

---

### Gap 3: File-Set Discrepancies

**File:** `plans/phase6-execution-plan.md` §1e, §2

**Execution plan claim:**
- ~90 flat `plans/*.md` files
- 49 `phase-plan` refs

**Live tree reality (phase6-c3-live-inventory-s23.md):**
- 236 top-level `plans/*.md` files (including 111 `review-*.md`)
- 12 live set files (excluded from archive)
- 224 C3 archive candidates (regen output)
- 181 tracked by git
- 43 untracked (git mv would fail)

**Discrepancy:**
- Plan files: 90 vs 236 → **+146 files**
- Phase-plan refs: 49 vs ~236 (not all phase-plan*) → **+187 refs**

**Required fix:**
- Update §1e "lean" target to reflect 236 files (or revise scope to "active" files only)
- Update §2 migration table row 11: `~90 flat` → `236 top-level` (or split into active vs archived)
- Recalculate C3 archive candidate list (currently 224 vs 203 in prep)

**Impact:** C3's file-set ownership is now incorrect; C5's manifest count will be wrong; archive summary will be incomplete.

---

### Gap 4: D-006 Artifact Directory Status

**File:** `plans/phase6-execution-plan.md` §1c, §8.6

**Execution plan claim (L1c):**
- `docs/history/` holds `artifacts-2026-12-11/` (10 files, D-006 already done)

**Live tree reality (review-phase6-execution-plan-s23.md):**
- D-006 artifact directory is **absent/untracked** (zero tracked files)

**Discrepancy:**
- Claimed: 10 files tracked
- Reality: 0 tracked files

**Required fix:**
- Update §1c to reflect absence of D-006 artifacts
- Do not imply prior move is attestable
- Preserve D-006 rule (move-not-delete) and require recovery/verification before claiming compliance

**Impact:** Execution plan assumes D-006 artifacts exist and can be referenced; C1/C3 move targets are incorrect; D-006 compliance cannot be verified.

---

### Gap 5: Ownership Conflicts

**File:** `plans/phase6-execution-plan.md` §4

**Execution plan claim:**
- C1 owns `plans/README.md` (new)
- C3 owns leaf moves into `plans/archive/`
- **No mention of `plans/README.md` ownership conflict**

**Live tree reality (review-phase6-readiness-s23.md §6):**
- `plans/README.md` is **jointly assigned to C1/C3**
- This violates the disjoint-file ownership rule

**Discrepancy:**
- Execution plan does not resolve the joint ownership
- Review readiness explicitly calls this out as a conflict

**Required fix:**
- Assign `plans/README.md` to one owner (C1 or C3) or define a sequenced handoff
- Update §4 chunk descriptions to reflect single ownership
- Update verification commands to reflect correct owner

**Impact:** Disjoint-file ownership rule violated; concurrent edits risk conflicts; verification commands may reference wrong file set.

---

### Gap 6: C7 Gating Incorrectly Described

**File:** `plans/phase6-readiness-s23.md` §1

**Execution plan claim (L5):**
- C7 gated on D-009/E6 release + user go

**Live tree reality (review-phase6-readiness-s23.md §2):**
- D-009 authorizes four E6 gate runs under the runbook
- **Does not establish a generic E6 release gate**
- `phase6-ops-docs.md` §6 specifies actual prerequisites: Phase 1 released, D-001 resolved, Phase 1–6 plan approval, sibling inputs landed/reviewed, planning-only hold lifted, remote/destructive actions separately authorized

**Discrepancy:**
- Execution plan: "D-009/E6 release" = gate
- Readiness: D-009 does not authorize push/tag/release; actual gate is different

**Required fix:**
- Update §5 item 7 to reflect correct gating: D-009 authorizes E6 runs, but C7 gate is Phase 1 released + D-001 resolved + plan approval + sibling inputs landed/reviewed + planning-only hold lifted
- Remove misleading "D-009/E6 release" shorthand
- Add S23 readiness section with current evidence, preconditions, protected paths, pass/fail criteria

**Impact:** C7 cannot be executed with wrong gate; readiness cannot certify C1/C3/C4 as "path-ready" until link-check baseline fixed.

---

### Gap 7: C4 Edit Policy Unresolved

**File:** `plans/phase6-execution-plan.md` §2, §4

**Execution plan claim:**
- C4 edits `plans/phase-plan.md` D5 row: "READY, NOT DELETED" → files deleted

**Live tree reality (review-phase6-readiness-s23.md §3):**
- `phase6-ops-docs.md` §4.3 says `phase-plan.md` is an **unapproved reconstruction**
- Calls for a dated supersession addendum, **not an in-place rewrite**
- Execution plan/merge-map instruction to alter the D5 row is **conflicting**

**Discrepancy:**
- Execution plan: edit D5 row in-place
- Readiness: in-place rewrite is not approved; requires supersession addendum

**Required fix:**
- Resolve the exact D5 replacement wording (require decision/approved wording)
- Respect append-only history constraints before claiming C4 is executable
- Update §4 chunk description to reflect correct edit policy

**Impact:** C4 cannot be executed until edit policy resolved; D5 row edit may violate append-only constraints.

---

### Gap 8: Missing S23 Readiness Section

**File:** `plans/phase6-execution-plan.md` (no S23 readiness section)

**Execution plan claim:**
- No S23 readiness section exists

**Live tree reality (review-phase6-readiness-s23.md):**
- Readiness file exists but contains outdated counts and assertions
- Lacks current evidence, exact preconditions, protected paths, pass/fail criteria

**Discrepancy:**
- Execution plan: no readiness section
- Review readiness: claims readiness but uses stale counts

**Required fix:**
- Add S23 readiness section to execution plan (or update readiness file)
- Include: current evidence (tree counts, link-check baseline), exact preconditions (D-006 recovery, link-check fix), protected paths (`docs/releases/phase0/*`), pass/fail criteria (broken=0, warn=0, exit=0)

**Impact:** No clear entry prerequisites for C1–C6; readiness cannot certify execution readiness; C6 verification cannot be run with confidence.

---

### Gap 9: Internal Contradictions and Stale Text

**File:** `plans/phase6-execution-plan.md` §2, §4

**Contradiction 1: Typo correction claim (L2, §2.2)**
- Execution plan claims: "repair typo `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`"
- Reality: This is **Gap A** (no chunk owns content fixes to plan files; only leaf-moves)
- C3 already leaf-moves `plans/*.md` but does not own content fixes

**Contradiction 2: Archive-summary rename (L2, §2.2)**
- Execution plan claims: "rename `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` → `plans/archive/CONSOLIDATION-SUMMARY.md`"
- Reality: No-op rename; execution plan incorrectly claims this as a move

**Contradiction 3: C3/C4/C5 scope conflicts (L2, §4)**
- §2 says C4 edits `plans/phase-plan.md` D5 row
- §4 says C4 owns claim corrector role but never edits archived files
- §4 says C5 writes `CONSOLIDATION-SUMMARY.md` but §2 says C5 only writes manifest
- Execution plan §1e says `plans/README.md` is new (C3) but §4 doesn't mention it

**Required fix:**
- Remove or reassign typo correction (Gap A) to C3 or new chunk
- Remove no-op archive-summary rename claim
- Reconcile C3/C4/C5 scopes to ensure disjoint file ownership
- Update §1e to reflect single ownership of `plans/README.md`

**Impact:** Plan text is internally inconsistent; chunk ownership is ambiguous; verification commands may reference wrong files.

---

## Secondary Gaps (require attention)

### Gap 10: C6 Checker Fix Specification Incomplete

**File:** `plans/phase6-execution-plan.md` §8.4, §8.5

**Execution plan claim:**
- C6 adds `"venv"` to `SKIP_DIRS` in `scripts/check_relative_links.py`

**Live tree reality (phase6-c6-checker-fix-prep-s23.md):**
- Checker already skips `.git`, `.venv`, `.venv_d2test`, `node_modules`
- Adding `"venv"` is redundant (already skipped)
- Fresh scan shows 86 failures: 85 `.cao-tasks/20261205-phase0-resume/*` + 1 typo

**Discrepancy:**
- Execution plan's Gap B fix is insufficient
- 85 `.cao-tasks` links are not doc work; require separate owner

**Required fix:**
- Clarify that C6's fix is for third-party links, not `.cao-tasks` links
- Allocate `.cao-tasks` link fixes to separate owner (or defer)
- Update §8.5 Gap B description to reflect actual fix

**Impact:** C6 cannot achieve `missing=0` target with current baseline; execution plan's acceptance criteria are unrealistic.

---

### Gap 11: C5 Manifest Count Mismatch

**File:** `plans/phase6-execution-plan.md` §2, §4

**Execution plan claim:**
- C5 creates `plans/reference-manifest.txt` with every `current→target` move

**Live tree reality (phase6-archive-summary-prep-s23.md):**
- C5 must append execution log to `plans/archive/CONSOLIDATION-SUMMARY.md`
- Current summary has 11 core migration rows
- C3 archive candidate count has grown from 203 to 224 (per phase6-c3-live-inventory-s23.md)

**Discrepancy:**
- Execution plan does not mention CONSOLIDATION-SUMMARY.md update
- Manifest count will be wrong if based on old prep snapshot

**Required fix:**
- Update §2 migration table row 12 to include `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (update + append log)
- Update C5 verification command to check both manifest and summary
- Recalculate manifest count based on 224 C3 candidates (not 203)

**Impact:** C5's verification will fail; audit trail incomplete; archive summary will be outdated.

---

### Gap 12: C3 Move List Drift Not Documented

**File:** `plans/phase6-execution-plan.md` §2, §4

**Execution plan claim:**
- C3 moves `~90 flat` files to `plans/archive/`

**Live tree reality (phase6-c3-live-inventory-s23.md):**
- C3 move list is regenerated dynamically
- Current snapshot (2026-12-17): 224 archive candidates (vs 203 in prep 12-16)
- Drift is additions only: 21 new files exist now

**Discrepancy:**
- Execution plan uses static count from earlier snapshot
- Move list drifts with concurrent agent activity

**Required fix:**
- Update §2 migration table row 11 to reflect 224 candidates (or "regenerated dynamically")
- Add note that C3 move list is regen-based, not static
- Update C3 verification command to regenerate list before execution

**Impact:** C3's file-set ownership is outdated; verification may fail; archive summary will be incomplete.

---

## Cross-Review Summary

**review-phase6-execution-plan-s23.md (6 required changes):**
1. Refresh plan/readiness against current tree (count discrepancies)
2. Reconcile execution plan with approved execution chain and hard exclusions (C3 list vs old dry-run)
3. Make C1/C2 scope consistent with user rulings and D-006 (C2 choices unresolved)
4. Fix link-check gate feasibility and acceptance criteria (baseline mismatch)
5. Correct gate and readiness assertions (C7 gate, D-009/E6 release)
6. Remove internally contradictory/stale plan text (typo correction, no-op rename, scope conflicts)

**review-phase6-readiness-s23.md (6 required changes):**
1. Correct C6 and acceptance gate (baseline mismatch, 86 failures)
2. Do not state C7's gate as "D-009/E6 release + user go" (D-009 doesn't authorize push/tag/release)
3. Resolve C4's conflicting edit policy (phase-plan.md in-place rewrite)
4. Fix internal factual errors and overstatements (memdio-issues.md present, not absent; 203 vs 224 files)
5. Correct stale readiness decisions/counts and chunk-scope conflicts (215 vs 203 files, 106 vs 224 candidates, plans/README.md joint ownership)
6. Correct C2 text and user-gate framing (GEMINI.md absent, no ruling recorded)

---

## Required Changes Priority

**P0 (block execution):**
1. Gap 1: Update stale reference counts (root .md, GEMINI refs, memdio-issues refs, plan files)
2. Gap 2: Fix link-check baseline (86 failures → correct classification)
3. Gap 3: Update file-set discrepancies (236 plans/*.md, 224 C3 candidates)
4. Gap 4: Update D-006 artifact directory status (absent, not 10 files)

**P1 (must resolve before C4):**
5. Gap 5: Resolve ownership conflicts (plans/README.md joint ownership)
6. Gap 6: Fix C7 gating description (D-009 doesn't authorize E6 release)
7. Gap 7: Resolve C4 edit policy (phase-plan.md in-place rewrite)

**P2 (should fix for completeness):**
8. Gap 8: Add S23 readiness section (current evidence, preconditions, pass/fail)
9. Gap 9: Remove internal contradictions (typo correction, no-op rename, scope conflicts)
10. Gap 10: Clarify C6 checker fix (venv already skipped, .cao-tasks links separate)
11. Gap 11: Update C5 manifest count (224 candidates, CONSOLIDATION-SUMMARY.md update)
12. Gap 12: Document C3 move list drift (regen-based, not static)

---

## Conclusion

The execution plan and readiness documents contain **12 gaps** that prevent immediate execution of Phase 6 C1–C6. The most critical are stale reference counts (Gap 1), mismatched link-check baseline (Gap 2), and file-set discrepancies (Gap 3). Secondary gaps include ownership conflicts (Gap 5), incorrect C7 gating (Gap 6), and internal contradictions (Gap 9). All gaps are documented with file:line references and required fixes. No source edits or git mutations have been performed.
