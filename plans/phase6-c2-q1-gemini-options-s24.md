# Phase 6 C2 Q1 — GEMINI References Retirement (No-Op) Implementation Checklist
**Session:** s24
**Date:** 2026-12-17
**Status:** Planning only (read-only)
**Output File:** `plans/phase6-c2-q1-gemini-options-s24.md`

## Overview

**Recommendation:** Option A — retire `GEMINI.md`; leave pointer creation/policy unresolved.

**Rationale:** `GEMINI.md` is absent from the repository (untracked, gitignored, no commits in checked refs). The consolidation plan requires exactly one pointer (`AGENTS.md`) or two (`AGENTS.md` + `GEMINI.md`), but `AGENTS.md` is also absent. Therefore, the current state is **zero pointers**, not a single-pointer or two-pointer state. Creating or tracking `AGENTS.md` is outside C2's file set and requires separate authorization.

## No-Op Retirement Scope

A **no-op** retirement means:
- No bytes are edited in the repository
- The retirement is recorded as a disposition in a planning document
- Stale active instructions must be superseded by an authorized owner outside C2
- Append-only historical records remain byte-exact

## Exact File List (Files to Record in Disposition)

### 1. Primary Disposition Record
| File | Purpose | Action Required |
|------|---------|-----------------|
| `plans/phase6-c2-q1-gemini-options-s24.md` (this file) | Record Q1 decision, rationale, and implementation checklist | Create new file (see below) |

### 2. Files with Active Q1 Instructions (Require Supersession by Authorized Owner)

These files contain **operative Q1 instructions** that reference `GEMINI.md` and must be superseded by an authorized owner:

| File | Line Range | Instruction Type | Supersession Owner Required |
|------|------------|------------------|-----------------------------|
| `.gitignore` | L199-200 | Config rule (not prose) | TBD (user decision) |
| `plans/phase-plan-r3.md` | (check for GEMINI refs) | Historical narrative | No action (append-only) |
| `plans/phase6-chunk-precheck.md` | (check for GEMINI refs) | Active instruction | TBD (user decision) |
| `plans/phase6-consolidation-dryrun.md` | (check for GEMINI refs) | Active instruction | TBD (user decision) |
| `plans/phase6-docs-consolidation-plan.md` | (check for GEMINI refs) | Active instruction | TBD (user decision) |
| `plans/phase6-docs-merge-map.md` | L47-48 (exact instruction) | Active instruction | TBD (user decision) |
| `plans/phase6-execution-plan.md` | §4 C2 (L155-158) | Active instruction | TBD (user decision) |
| `plans/phase6-ops-docs.md` | (check for GEMINI refs) | Active instruction | TBD (user decision) |
| `plans/phase6-stale-claims-20261212.md` | (check for GEMINI refs) | Historical narrative | No action (append-only) |
| `plans/review-phase-plan-r4-staleness-20261212.md` | (check for GEMINI refs) | Historical narrative | No action (append-only) |
| `plans/review-phase6-chunk-precheck-20261212.md` | (check for GEMINI refs) | Historical narrative | No action (append-only) |
| `plans/review-phase6-consolidation-20261212.md` | (check for GEMINI refs) | Historical narrative | No action (append-only) |
| `plans/review-r9-phase-plan-r2.md` | (check for GEMINI refs) | Historical narrative | No action (append-only) |
| `plans/untracked-inventory.md` | (check for GEMINI refs) | Historical narrative | No action (append-only) |
| `status.md` | (check for GEMINI refs) | Append-only record | No action (append-only) |

**Total files with tracked GEMINI references:** 15 files
**Total tracked lines:** 62 lines (61 in `*.md` files)

### 3. Files with Append-Only Historical Mentions (No Action Required)

These files contain historical mentions of `GEMINI.md` that should remain byte-exact:

| File | Line Range | Instruction Type | Action Required |
|------|------------|------------------|-----------------|
| `plans/phase-plan-r3.md` | (check for GEMINI refs) | Historical narrative | No action |
| `plans/review-r9-phase-plan-r2.md` | (check for GEMINI refs) | Historical narrative | No action |
| `plans/review-r12-phase-plan-r4.md` | (check for GEMINI refs) | Historical narrative | No action |
| `plans/untracked-inventory.md` | (check for GEMINI refs) | Historical narrative | No action |
| `status.md` | (check for GEMINI refs) | Append-only record | No action |

### 4. Cross-Reference Files (No GEMINI-Specific Action)

These files contain general mentions but no specific Q1 instructions requiring supersession:

| File | Line Range | Instruction Type | Action Required |
|------|------------|------------------|-----------------|
| `plans/phase-plan-r4.md` | (check for GEMINI refs) | Historical narrative | No action |
| `plans/phase-plan-r5.md` | (check for GEMINI refs) | Historical narrative | No action |
| `plans/phase6-ops-docs.md` | (check for GEMINI refs) | Active instruction (general) | TBD (user decision) |

## Live Working-Tree References (For Context)

**Measured 2026-12-17T04:33:57Z:**
- **GEMINI occurrences:** 275
- **GEMINI lines:** 243
- **GEMINI files:** 42 files

**Note:** These counts include all files in the working tree, not just the tracked references. The 42 files include:
- 15 tracked files (with `git grep -n GEMINI`)
- 27 untracked files (including the `phase5-results/source-snapshot-s24/tree/` copy)

## Implementation Steps (For Future Chunk)

### Step 1: Create Disposition Record
**File:** `plans/phase6-c2-q1-gemini-options-s24.md` (this file)
**Action:** Create the file with the following structure:
1. **Header:** Phase 6 C2 Q1 — GEMINI References Retirement (No-Op) Implementation Checklist
2. **Overview section:** Summarize recommendation, rationale, and no-op scope
3. **Exact file list section:** Document all files requiring disposition recording
4. **Implementation steps section:** Provide clear instructions for the future chunk

### Step 2: Record Q1 Decision
**File:** `plans/phase6-c2-q1-gemini-options-s24.md`
**Action:** Document:
- **Recommendation:** Option A — retire `GEMINI.md`; leave pointer creation/policy unresolved
- **Rationale:** GEMINI.md is absent, untracked, gitignored, no commits in checked refs
- **Pointer state:** Current state is **zero pointers** (not one or two)
- **Scope:** No bytes edited in repository; only disposition record and supersession of active instructions

### Step 3: Identify Supersession Requirements
**Action:** For each file in the "Active Q1 Instructions" list:
1. **Verify current content:** Use `git grep -n GEMINI <file>` to confirm line numbers
2. **Document exact instruction:** Capture the exact text that needs supersession
3. **Assign owner:** Note which authorized owner is responsible for supersession (user decision)

### Step 4: Document Append-Only Files
**Action:** For each file in the "Append-Only Historical Mentions" list:
1. **Verify content:** Use `git grep -n GEMINI <file>`
2. **Document:** Confirm these are historical narratives that should remain byte-exact
3. **No action required:** No supersession needed

### Step 5: Update References (Optional)
**File:** `phase6-docs-merge-map.md` (L47-48)
**Action:** If the authorized owner decides to update references:
- Change "update 8 refs" to "update 0 refs" (since GEMINI.md is retired)
- Document the supersession in the merge map

### Step 6: Update Status.md (Optional)
**File:** `status.md`
**Action:** If the authorized owner decides to update status:
- Add a note about Q1 retirement: "Q1 — GEMINI.md retired (no pointer created)"
- Keep historical context about the absence

## What a Later Implementation Chunk Must Edit

### Required Edits (Inside C2's File Set)

**None.** A no-op retirement means **no bytes are edited in the repository**.

### Required Edits (Outside C2's File Set)

The following edits must be performed by an **authorized owner outside C2**:

| File | Edit Type | Description |
|------|-----------|-------------|
| `plans/phase6-c2-q1-gemini-options-s24.md` | Create new file | Record Q1 disposition and implementation checklist |
| `.gitignore` L199-200 | Update config | Document the ignore policy (if not already correct) |
| `phase6-docs-merge-map.md` L47-48 | Update instruction | Change "update 8 refs" to "update 0 refs" |
| `phase6-execution-plan.md` §4 C2 | Update instruction | Update Q1/Q2 instructions to reflect retirement |
| `phase6-ops-docs.md` | Update instruction | Update any general GEMINI references |
| `status.md` | Add status note | Add Q1 retirement note (optional) |
| **Any other active instruction files** | Supersede instructions | Update any other files with operative Q1 instructions |

**Note:** All edits outside C2's file set are **user decisions** and require separate authorization.

## Risks and Mitigations

### Risk 1: Zero Pointer State Violates Consolidation Plan
**Severity:** HIGH
**Description:** The consolidation plan requires exactly one pointer (`AGENTS.md`) or two (`AGENTS.md` + `GEMINI.md`). Currently, there are zero pointers.

**Mitigation:**
- The Q1 retirement does **not** satisfy the single-pointer exit criterion
- Creating/tracking `AGENTS.md` is outside C2 and requires separate authorization
- The consolidation plan's success criterion is met only when the authorized owner creates `AGENTS.md`

### Risk 2: Stale Active Instructions Remain Byte-Exact
**Severity:** MEDIUM
**Description:** Active instruction files (e.g., `phase6-execution-plan.md`, `phase6-docs-merge-map.md`) still contain operative Q1 instructions that reference `GEMINI.md` as if it exists.

**Mitigation:**
- The authorized owner outside C2 must supersede these instructions
- This is documented in the implementation checklist
- The Q1 disposition record serves as the authoritative source for the retirement decision

### Risk 3: Confusion About "No-Op" Meaning
**Severity:** MEDIUM
**Description:** Stakeholders might think "no-op" means "no action required" when it actually means "no repository edits, only disposition recording and supersession of active instructions."

**Mitigation:**
- The checklist clearly distinguishes between:
  - **No-op retirement:** No repository edits
  - **Disposition record:** Create planning file with decision
  - **Supersession:** Update active instructions (outside C2)
- The checklist includes a "What a Later Implementation Chunk Must Edit" section to clarify

### Risk 4: Link Checker Still Reports FAIL (86)
**Severity:** LOW
**Description:** The repository-wide `check_relative_links.py` still reports FAIL=86, which is unrelated to Q1 retirement. The Q1 retirement has zero link impact.

**Mitigation:**
- Document that link checker results are unaffected by Q1 retirement
- The red state remains open for C3/C6 work
- No action required for Q1

### Risk 5: Future Checkout Sees Conflicting Instructions
**Severity:** LOW
**Description:** Future checkouts might see both "GEMINI.md is retired" (in planning documents) and "update 8 refs" (in merge map) as conflicting instructions.

**Mitigation:**
- The authorized owner outside C2 must resolve this conflict by superseding the stale instruction
- The Q1 disposition record provides the authoritative source of truth
- The supersession is documented in the implementation checklist

## Verification Commands

### Verify Current State
```bash
# Check if GEMINI.md exists
ls GEMINI.md

# Check if GEMINI.md is tracked
git ls-files --error-unmatch GEMINI.md

# Check if GEMINI.md is gitignored
git check-ignore GEMINI.md

# Check commits in checked refs
git log --all --oneline -- GEMINI.md AGENTS.md

# Count tracked references
git grep -n GEMINI | wc -l
git grep -n GEMINI -- '*.md' | wc -l
git grep -l GEMINI | wc -l

# Count working-tree references
python3 - <<'PY'
import pathlib
skip = {'.git', 'node_modules', 'target', 'dist', '.cao-tasks', 'phase5-results'}
occ = lines = files = 0
for p in pathlib.Path('.').rglob('*'):
    if not p.is_file() or any(part in skip or part.startswith('.venv') for part in p.parts):
        continue
    txt = p.read_text(encoding='utf-8', errors='ignore')
    c = txt.count('GEMINI')
    if c:
        occ += c; files += 1
        lines += sum(1 for ln in txt.splitlines() if 'GEMINI' in ln)
print(f'GEMINI: {occ} occurrences / {lines} lines / {files} files')
PY
```

### Verify No-Op Implementation
```bash
# Verify no bytes were edited in the repository
git status

# Verify disposition file exists
ls plans/phase6-c2-q1-gemini-options-s24.md

# Verify Q1 decision is documented
grep -n "Option A" plans/phase6-c2-q1-gemini-options-s24.md

# Verify no GEMINI.md file was created
ls GEMINI.md || echo "GEMINI.md does not exist (expected)"

# Verify no git add/commit was made for GEMINI.md
git log --oneline --all -- GEMINI.md || echo "No commits for GEMINI.md (expected)"
```

## Success Criteria

The no-op retirement is considered successful when:

1. ✅ **Disposition record created:** `plans/phase6-c2-q1-gemini-options-s24.md` exists and documents the Q1 decision
2. ✅ **No repository edits:** No files were modified, added, or committed for GEMINI.md
3. ✅ **Q1 decision documented:** Option A (retire GEMINI; pointer policy unresolved) is clearly stated
4. ✅ **Active instructions identified:** All files with operative Q1 instructions are documented
5. ✅ **Supersession requirements documented:** Clear instructions for authorized owner outside C2
6. ✅ **Append-only files preserved:** Historical mentions remain byte-exact
7. ✅ **Zero pointer state acknowledged:** The current state is explicitly identified as zero pointers

## Exit Criteria

The Q1 retirement disposition is complete when:

1. **Authorization received:** User authorizes the no-op retirement approach
2. **Disposition record created:** Planning file is created with full documentation
3. **Active instructions superseded:** Authorized owner updates files with operative Q1 instructions (outside C2)
4. **Append-only files preserved:** Historical mentions remain unchanged
5. **Consolidation plan updated:** The zero-pointer state is acknowledged (future step when `AGENTS.md` is created)

## Notes

### Why Option A (Retire GEMINI) is Correct

1. **Absence:** `GEMINI.md` is absent, untracked, gitignored, and has no commits in checked refs
2. **Pointer state:** Current state is **zero pointers**, not one or two
3. **Consolidation plan:** Requires exactly one pointer (`AGENTS.md`) or two (`AGENTS.md` + `GEMINI.md`)
4. **C2 scope:** Creating/tracking `AGENTS.md` is outside C2's file set
5. **D-010:** Does not prohibit restoring pointer files from history (that question is left open)

### Why Option B (Re-create GEMINI.md) is Incorrect

1. **Reopens pointer-policy question:** D-010 did not decide this question
2. **Adds tracked file:** Future checkouts must keep a tracked file in sync
3. **Requires policy change:** Needs `.gitignore` edit (config change, not prose)
4. **Not a C2 edit:** Requires user ruling on pointer policy
5. **Misrepresents state:** Claims "two stubs simply return" when only one can be in C2's set

### Why Option A Does Not Satisfy Consolidation Plan

The consolidation plan (L420) requires **one** pointer (`AGENTS.md`) **or two** (`AGENTS.md` + `GEMINI.md`). Both alternatives assume `AGENTS.md` exists. Since `AGENTS.md` is absent, the current state is **zero pointers**, not the required one. Therefore, Option A does **not** satisfy the success criterion — it only retires one of the two old stubs. Creating/tracking `AGENTS.md` is outside C2 and requires separate authorization.

### Active Instructions vs Historical Mentions

The tracked mentions split into three classes:

| Class | Documents | Consequence / Owner |
|-------|-----------|---------------------|
| Live config (not prose) | `.gitignore` L199-200 | Records ignore policy; changing it is outside C2, owner TBD |
| Active instruction documents | `phase6-execution-plan.md` §4/§5, `phase6-docs-consolidation-plan.md`, `phase6-docs-merge-map.md` L47-48, `phase6-chunk-precheck.md`, `phase6-ops-docs.md` | Contain operative Q1/Q2 instructions; must be superseded by authorized owner outside C2 |
| Append-only historical records | Review records, `phase-plan-r3.md`, `untracked-inventory.md`, `status.md` | Frozen narrative; left byte-exact, no edit implied |

Thus, "all prose stays unchanged" is **not** asserted: only the append-only class is frozen; the active class is an authorized-supersession edit set outside C2.

### Link Checker Impact

The repository-wide `check_relative_links.py` reports FAIL=86, which is **unrelated** to Q1 retirement. The Q1 retirement has **zero link impact** because:
- 62 GEMINI and 36 memdio-issues tracked lines are mentions
- The target-aware scan finds 0 + 0 + 0 link targets to GEMINI/AGENTS/memdio-issues
- No Markdown links reference GEMINI.md as a target

The link checker red state remains open for C3/C6 work.

### Future Steps

After Q1 retirement is authorized:

1. **Authorized owner outside C2** creates `AGENTS.md` (if desired)
2. **Authorized owner** supersedes active instructions in files like `phase6-docs-merge-map.md`, `phase6-execution-plan.md`, etc.
3. **Consolidation plan** is updated to reflect zero-pointer state until `AGENTS.md` is created
4. **User** decides on pointer policy and authorizes any repository edits

## References

- **Primary analysis:** `plans/phase6-c2-disposition-analysis-fix-s24.md` §1 (Q1 — `GEMINI.md`)
- **Audit:** `plans/phase6-c2-gemini-ref-audit-s23.md`
- **Consolidation plan:** `plans/phase6-docs-consolidation-plan.md` L420
- **Execution plan:** `plans/phase6-execution-plan.md` §4 C2 (L155-158)
- **Decision D-010:** `decisions.md` L64-71 (does not mention GEMINI.md or AGENTS.md)
- **Decision D-006:** `decisions.md` L44-47 (superseded artifacts are moved/archived, not deleted)
