# Phase 6.C1 Execution Checklist (s24)

**Task:** Execute Phase 6 C1 preparation (docs archivist, exact steps) — read-only prep; becomes an execution checklist once C1 prep is fixed/approved by the supervisor.

**Source:** `plans/phase6-c1-prep-s23.md` (steps 1–6), `plans/review-phase6-c1-prep-s23.md` (required changes, verified scope, gate, link audit, fail-closed rules).

> **Status:** Review verdict = CHANGES_REQUESTED. Do NOT execute until blockers below are resolved. This document lists ordered steps, files to edit, verification commands, and gate checks once C1 prep is approved/fixed.

---

## A. Prerequisite: Live-tree facts verified before writing this plan (§0 in review)

Confirm the current state of the working tree *before* running any step:
- `docs/history/` contains the four correctly named source files (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`).
- `docs/README.md` exists? If yes → review, do not overwrite.
- `docs/releases/phase0/` must be protected byte-for-byte.
- No prior commits that should be preserved outside the planned commit.

---

## B. Exact, idempotent C1 steps (from `phase6-c1-prep-s23.md` §1)

Run from the repo root every time. Each step is safe to re-run (§2).

### Step 1 — Preflight (read-only)

```bash
cd /home/node/work/memdio
git rev-parse --abbrev-ref HEAD
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  test -f "docs/history/$f" && echo "SRC ok: $f" || echo "SRC already moved: $f"
done
```

**Expected first run:** 4 × `SRC ok`.  
**After the move:** 4 × `SRC already moved`.

### Step 2 — Create the directory

```bash
mkdir -p docs/history/legacy-plans
```

### Step 3 — Move, one `git mv` per file, guarded (no-op on re-run)

```bash
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  if [ -f "docs/history/$f" ]; then
    git mv "docs/history/$f" docs/history/legacy-plans/
  else
    echo "skip (already moved): $f"
  fi
done
```

Use `git mv` (not `mv`) so history follows (D-006 move-not-delete).

### Step 4 — Create `docs/README.md` only if absent

```bash
[ -f docs/README.md ] && echo "EXISTS - review, do not overwrite" || echo "CREATE from §4 draft"
```

### Step 5 — Post-checks

```bash
ls docs/history/legacy-plans/                 # exactly 4 files
ls docs/history/*.md 2>/dev/null              # empty: no loose legacy plans left
git status --short docs/                     # 4 renames (R) + ?? docs/README.md
python3 scripts/check_relative_links.py | head -1   # same totals as §0 baseline
python3 scripts/check_relative_links.py | grep -c docs/history   # must print 0
```

### Step 6 — Commit (only when the supervisor authorises it)

```bash
git add docs/ && git status --short
git commit -m "docs(history): group legacy plans under legacy-plans/ and add docs/README.md"
```

---

## C. Idempotency behaviour (Step table)

| Step | Re-run behaviour |
|---|---|
| 2 | `mkdir -p` is a no-op when the directory exists. |
| 3 | Guarded by `[ -f ... ]`: a moved file prints `skip` and nothing else happens. `git mv` into `legacy-plans/` of an already-moved file would otherwise fail. |
| 4 | Creates only when absent; never overwrites a reviewed README. |
| 5 | Read-only. |
| 6 | Run once; if already committed, `git status` shows nothing to add. |

---

## D. Review findings & required changes (from `review-phase6-c1-prep-s23.md`)

### 1. Missing deliverables (lines 27, 73)
- `phase6-c1-prep-s23.md:27,73` refers to a per-file reference inventory in §3 and a `docs/README.md` draft in §4, but the document ends at §2.
- **Action:** Include the actual index draft with links to each of the four targets and the distinction between `history/`, `legacy-plans/` and frozen `releases/phase0/`. List each source/target and tracked status explicitly. Record four actual moves for the C5 manifest.
- **Resolve typo:** §1c/§2 mentions `mepio-complete-plan.md`; correct to **`memdio-complete-plan.md`**.

### 2. Link/reference audit (line 17 `grep -E`)
- The `grep -E` escapes its alternation (`\|`), searching for literal pipes and missing normal `[p](docs/history/MVP_PLAN.md)` links.
- **Action:** Scan links, images and reference definitions with the real checker. Current independent scan found **zero** direct inbound/outbound Markdown link targets for the four files (`IMPLLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`).
- Live references in `plans/phase-plan.md:27,32` and `status.md:137` cite the **old paths**. Classify current vs historical references and agree owners/ordering; preserve `status.md` append-only.

### 3. Keep the actual gate correctly (lines 28–29)
- The replacement “C1's real gate” of no new failures (`:28–29`) is **not** the governing C1/Phase 6 clean-check requirement. It is diagnostic only, not sign-off without an authorized plan change.
- On review, `python3 scripts/check_relative_links.py --root . --strict` gave `OK=132 WARN=0 FAIL=86`, exit 2 (337 files scanned). **Keep the absolute gate blocked until resolved.** `| head -1` discards the result line and masks the Python exit status; `grep -c docs/history` only counts printed text, not all targets or new failures.
- **Action:** Capture full output and exit status, compare before/after finding identities (including warnings and paths), verify all four destination files and the new README links independently. Report alongside outstanding global failures.

### 4. Make move preflight and reruns fail closed (Section 4 of review)
- The guarded loop labels any absent source "already moved" without checking the destination; it can silently accept a lost file.
- **Requirements:**
  - Before first execution: each source file must be **present, tracked, and unchanged**.
  - Verify each destination is **absent** and no other agent owns the path.
  - Record source hashes.
  - On rerun: accept only an existing destination with verified content and provenance; otherwise stop.
  - Detect collisions, missing/both-present states and failed moves; after execution compare each target to its source snapshot and capture staged/unstaged status without touching unrelated files.

### 5. Remove unsafe broad staging/commit instructions (Section 5 of review)
- `git add docs/ && git commit ...` can stage unrelated shared-worktree changes and commit pre-existing staged work; it exceeds the requested read-only preparation.
- **Action:** Keep publication/commit as a separately authorized step with exact path isolation and review of the complete staged index, rather than presenting the blanket `git add docs/ && git commit` as safe or idempotent.
- Protect `docs/releases/phase0/` byte-for-byte and **do not overwrite existing `docs/README.md`** without review.

---

## E. Verified scope (from review §Verified scope)

- All four correctly named source files are present and tracked under `docs/history/`.
- `docs/history/legacy-plans/` and `docs/README.md` are **absent** (to be created).
- The destination list matches C1 (`phase6-execution-plan.md:149–153`).
- Review used **no** Git mutating commands and did not edit source or move files.

---

## F. Gate status — currently BLOCKED

Absolute gate (must be captured fully):
```bash
python3 scripts/check_relative_links.py --root . --strict
```
Result reported: `OK=132 WARN=0 FAIL=86`, exit 2 (337 files scanned). **Do not treat as pass.** Compare before/after full output including warnings and paths; report outstanding global failures.

---

## G. Actions to take once C1 prep is fixed/approved

1. **Supply the missing deliverables** (per §1.1):
   - Write the actual index draft with links to the four targets (`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`).
   - For each, record source/target and tracked status explicitly.
   - Document the four actual moves for the C5 manifest.
   - Resolve the typo `mepio-complete-plan.md` → `memdio-complete-plan.md`.

2. **Fix the link/reference audit** (per §2):
   - Correct the `grep -E` pipe-escaping issue.
   - Run the real link checker on all links/images/definitions.
   - Reconcile stale references in `plans/phase-plan.md:27,32` and `status.md:137`; preserve `status.md` append-only.

3. **Verify the gate fully**:
   ```bash
   python3 scripts/check_relative_links.py --root . --strict
   ```
   Capture full stdout, exit code (expected ≥2 because of known global failures), and compare before/after. Confirm all four destination files exist and new README links are valid.

4. **Enforce fail-closed behavior** (per §4):
   - Rewrite the guarded loop so it verifies destination presence/ownership before accepting.
   - Add source-hash recording and collision detection.
   - Separate the `git add docs/ && git commit` into an authorized publication step.

5. **Protect `docs/releases/phase0/` byte-for-byte** and **never overwrite `docs/README.md`** without explicit review.

---

## H. Summary of what is still open (until approval)

- [ ] Per-file reference inventory (§3) with links and tracked-status table.
- [ ] Four actual source→target moves recorded for C5 manifest.
- [ ] Typo fix (`mepio-complete-plan.md` → `memdio-complete-plan.md`).
- [ ] Link audit fixes and reconciliation of stale references.
- [ ] Full gate run (`--strict`) results captured and compared.
- [ ] Fail-closed preflight/rerun logic implemented.
- [ ] Publication/commit separated and authorized.
- [ ] `docs/releases/phase0/` untouched byte-for-byte.

Once all bullets above are checked off, mark C1 prep as **APPROVED/FIXED** and proceed to execution.
