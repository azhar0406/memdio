# P6 C6 checklist / test-matrix status refresh (session 25)

**Task:** refresh C6 checklist/test-matrix approval status and open review items.
**Mode:** READ-ONLY. This file is the only write. No checker/test/source/plan edit, no Git mutation, no
benchmark. Read-only commands only (grep, ls, git log/status, `pytest` on the existing test file,
`python3 scripts/check_relative_links.py`).
**Capture:** 2026-12-17 (session 25), worktree `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066`. HEAD drifts under concurrent sessions.
**Chunk contract:** `plans/phase6-execution-plan.md:180–183` (C6 verification engineer, read-only, file
set “none”, runs §3 checks 1–6, depends on C1–C5).

---

## 0. One-line status

**C6 is BLOCKED, not approved.** The execution checklist FIX2 is the latest revision and still says
`Status: BLOCKED` (D1–D7 unrecorded), and it has **no review yet**. The test matrix FIX2 is
**APPROVED as a specification** only; it explicitly keeps C6 BLOCKED pending implementation and
verification. The full-root link checker is **red (exit 2)**.

---

## 1. Document-of-record inventory

### 1.1 Execution checklist

| # | Artifact | Path | Verdict / state |
|---|---|---|---|
| 1 | Checklist (s24) | `plans/phase6-c6-execution-checklist-s24.md` | superseded |
| 2 | Review of #1 | `plans/review-phase6-c6-execution-checklist-s24.md` | **CHANGES_REQUESTED** |
| 3 | Checklist FIX (s24) | `plans/phase6-c6-execution-checklist-fix-s24.md` | superseded |
| 4 | Review of #3 | `plans/review-phase6-c6-execution-checklist-fix-s24.md` | **CHANGES_REQUESTED** (3 required changes) |
| 5 | Checklist FIX2 (s24) — **latest** | `plans/phase6-c6-execution-checklist-fix2-s24.md` | **BLOCKED** (D1–D7 unrecorded); **no review exists** (`review-…-fix2…` absent) |

FIX2 maps its three required changes to §1 (freeze the complete checker-visible input set), §2
(executable skipped-identity set-equality assertion and negative control) and §3 (all seven D1–D7
decisions at every stop/scope gate).

### 1.2 Test matrix

| # | Artifact | Path | Verdict / state |
|---|---|---|---|
| 6 | Matrix prep (s23) | `plans/work-phase6-c6-test-matrix-s23.md` | input |
| 7 | Matrix (s24) | `plans/review-phase6-c6-test-matrix-s24.md` (review) | **CHANGES_REQUESTED** |
| 8 | Matrix FIX | `plans/work-phase6-c6-test-matrix-fix-s24.md` | reviewed by #9 |
| 9 | Review of FIX | `plans/review-phase6-c6-test-matrix-fix-s24.md` | **APPROVED** |
| 10 | Matrix FIX2 | `plans/work-phase6-c6-test-matrix-fix2-s24.md` | reviewed by #11 |
| 11 | Review of FIX2 — **latest** | `plans/review-phase6-c6-test-matrix-fix2-s24.md` | **APPROVED** (specification only; C6 remains BLOCKED) |

### 1.3 Checker prep

| # | Artifact | Path | Verdict |
|---|---|---|---|
| 12 | Checker fix prep (s23) | `plans/phase6-c6-checker-fix-prep-s23.md` | input |
| 13 | Review of #12 | `plans/review-phase6-c6-checker-fix-prep-s23.md` | **APPROVED** |

---

## 2. Open review items

1. **Checklist FIX2 has no review.** Items 4’s three required changes are addressed in FIX2 by its own
   mapping, but only an independent review can close them.
2. **Test matrix is approved only as a specification.** Review #11 states the matrix is correctly
   marked as a specification and C6 BLOCKED pending implementation and verification.
3. **Checker prep approved**, but the proposed checker patch is unowned and unapplied.

---

## 3. Blockers

### 3.1 Current checker state (read-only run at `e1b9066`)

| Check | Result |
|---|---|
| `python3 scripts/check_relative_links.py` (full root) | **exit 2** — broken links reported (most in the immutable snapshot `phase5-results/source-snapshot-s24/tree/…`, e.g. `plans/release-cut-workflow.md` → `.cao-tasks/…`) |
| `.venv/bin/python -m pytest -q tests/test_check_relative_links.py` | **25 passed** |
| Checker source | `scripts/check_relative_links.py`, 280 lines, last commit `ad91c42`; unpatched |

### 3.2 D1–D7 decisions

`plans/phase6-c6-execution-checklist-fix2-s24.md:8` and `:188`: “D1–D7 are still unrecorded (no owner,
no policy, no identity approval, no baseline/output owner).”

| ID | Concern (as recorded) | State |
|---|---|---|
| D1 | Checker-patch owner/scope + exception policy (segment vs anchored exact-identity) | Unrecorded |
| D2 | Carried in baseline/prep documents | Unrecorded |
| D3 | Carried in baseline/prep documents | Unrecorded |
| D4 | Carried in baseline/prep documents | Unrecorded |
| D5 | Immutable Phase 5 snapshot treatment (typo, `.cao-tasks` links) | Unrecorded |
| D6 | Baseline-document update / evidence-output location | Unrecorded |
| D7 | Exact skipped-identity list (Appendix A) + pre/post-move map | Unrecorded |

No D has a recorded owner, policy or date.

### 3.3 Implementation gaps

- Patch A and Patch B are unowned and unapplied; the T1–T9 target-side regression tests do not exist.
- The full-root gate stays red while the immutable snapshot typo remains (D5).
- Expected counts in FIX2 §4 must be asserted from the actual frozen run, never carried from this
  document (the live tree has extra files compared with the snapshot).

---

## 4. Consistency check against the prior s25 status note

`plans/work-p6-c6-status-s25.md` (untracked, no review) already records the same state: FIX2 BLOCKED,
matrix approved as specification, checker prep approved, D1–D7 unrecorded, full-root gate red. This
refresh reproduces that at `e1b9066` and adds the live exits above (checker exit 2; 25 tests pass).

## 5. What would move C6 forward (not done here)

1. Review of `plans/phase6-c6-execution-checklist-fix2-s24.md`.
2. Authorized recording of D1–D7 by their owners.
3. Then an authorized checker patch and the T1–T9 tests, with the frozen-run counters asserted.

## 6. Read-only statement

No C6 edit, patch, test authoring, snapshot change or Git mutation was made. Nothing above authorizes
a checker edit; D1–D7 remain for their owners.
