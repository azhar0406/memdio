# P6 C4 Approved Checklist Diff — fix (s24)

**Task:** repair the three status corrections required by
`plans/review-work-p6-c4-approved-checklist-diff-s24.md` (CHANGES_REQUESTED) against
`plans/work-p6-c4-approved-checklist-diff-s24.md`, preserving the verified main conclusion and the
six gate items.

**Mode:** READ-ONLY. Only this fix file was written; no source, checklist, evidence, decision or
plan edit; no Git mutation; no benchmark; no network or credential action.

**Capture:** 2026-12-17T10:00:11Z · **Branch:** `phase5-parity` · **HEAD:**
`868db9a350eadbe6fe4273daa852280d3b9c4669`.

---

## 0. Review closure map

| Required change in `review-work-p6-c4-approved-checklist-diff-s24.md` | Closed in |
|---|---|
| 1. `rewrite-fix3` is unreviewed, not CHANGES_REQUESTED; cite an actual review or state unreviewed | §1 (lineage table), §2.1, §4 |
| 2. D5 line recheck is APPROVED (`review-p6-c4-d5-line-recheck-fix2-s24.md`), not pending; report approved or drop from open-RC list | §2.2, §4 |
| 3. "5 pre-simulation results" is a mislabel; it is Step 0's five pre-execution re-grep results (checklist-fix:286, prep §8) | §2.1, §3 item 2 |
| Non-blocking note: consolidated-fix review is indirect evidence for rewrite conflicts; direct rewrite-fix reviews are primary | §2.1 |

**Main conclusion retained:** `plans/phase6-c4-execution-checklist-fix-s24.md` is the only
authoritative C4 execution source (its review `plans/review-phase6-c4-execution-checklist-fix-s24.md`
is **APPROVED**); the rewrite chain is blocked; C4 remains **BLOCKED** pending those reviews and
formal D5 supersession authorization by a non-circular (non-C5) owner.

---

## 1. Document lineage and status (corrected)

| File | Role | Status (live review evidence) |
|---|---|---|
| `plans/phase6-c4-execution-checklist-fix-s24.md` | **Approved baseline** | **APPROVED** — `plans/review-phase6-c4-execution-checklist-fix-s24.md`. Authoritative for the C4 execution gate and a-priori requirements. |
| `plans/phase6-c4-execution-checklist-rewrite-s24.md` | Rewrite draft | **CHANGES_REQUESTED** — `plans/review-phase6-c4-execution-checklist-rewrite-s24.md`. |
| `plans/phase6-c4-execution-checklist-rewrite-fix-s24.md` | Rewrite fix 1 | **CHANGES_REQUESTED** — `plans/review-phase6-c4-execution-checklist-rewrite-fix-s24.md`. |
| `plans/phase6-c4-execution-checklist-rewrite-fix2-s24.md` | Rewrite fix 2 | **CHANGES_REQUESTED** — `plans/review-phase6-c4-execution-checklist-rewrite-fix2-s24.md`. |
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | Rewrite fix 3 | **UNREVIEWED** — no `review-*rewrite-fix3*` file exists in `plans/`; no review verdict has been issued. Its own header says it was written to resolve the fix2 review, not that it was reviewed. |
| `plans/work-p6-c4-consolidated-fix-s24.md` | Consolidated fix note (fold-in, not a checklist variant) | **CHANGES_REQUESTED** — `plans/review-p6-c4-consolidated-fix-s24.md`. |

No review file for `rewrite-fix3` exists (checked with
`ls plans/review-*rewrite-fix3*` → exit 2, "No such file or directory"). The earlier statement
"CHANGES_REQUESTED (following the rewrite-fix chain)" inferred a verdict that was never issued and
is removed.

---

## 2. Key differences (corrected)

### 2.1 Execution gate (the "C4-Gate")

- **Approved baseline (`...-fix-s24.md`):** defines the strict a-priori gate: validator exit 0
  (all predicates PASS); **Step 0's five pre-execution re-grep results recorded**; row-10 no-op
  logged; edits localised to the approved boundary (one 14-line block after L57); execution-plan
  row 9 marked resolved by addendum; link checker run at report time with output, exit code and
  timestamp recorded and **not** claimed green. The "Step 0" result is the five prep §8 commands
  (`phase6-c4-prep-s23.md:381-392`; checklist `phase6-c4-execution-checklist-fix-s24.md:56-68`),
  not a simulation result. The simulation is a separate item: the prep §3.1 validator self-test
  (`phase6-c4-prep-s23.md:249-271`), which exercises four scenarios (live tree FAIL, approved
  resolution PASS, two drift injections FAIL) under `/tmp/opencode/c4sim`. The baseline also
  explicitly blocks final sign-off on red strict links and notes that the absolute gate is owned
  by C6.
- **Rewrite variants (`...-rewrite-fix*.md`):** attempt to refine the checklist and delivery gates.
  However, the direct reviews of the rewrite fixes (`review-phase6-c4-execution-checklist-rewrite-fix-s24.md`
  and `review-phase6-c4-execution-checklist-rewrite-fix2-s24.md`) are **CHANGES_REQUESTED**: the
  fixes retain conflicting review-history and validator-path instructions and other unresolved
  defects (sequencing/dependency cycle, validator ownership, strict link-gate handling). The
  consolidated-fix review (`plans/review-p6-c4-consolidated-fix-s24.md`) makes the same point for
  `plans/work-p6-c4-consolidated-fix-s24.md`, which folds in the rewrite material — it is indirect
  evidence for the variants; the direct rewrite-fix reviews are primary. Fix3 has no review yet,
  so it cannot be treated as approved or as rejected; the rewrite chain is blocked regardless.

### 2.2 D5 handling

- **Approved baseline:** focuses on the a-priori coordinates (L55/L63/L75/L86) and the validator's
  ability to detect drift.
- **Rewrite fixes:** attempt to add D5-specific authorization gaps and failure-mode simulations,
  but the reviewed iterations are CHANGES_REQUESTED and fix3 is unreviewed; none is approved.
- **D5 line recheck (resolved, not open):** `plans/review-p6-c4-d5-line-recheck-fix2-s24.md` is
  **APPROVED**. The earlier "pending final confirmation of the a-priori map versus the actual file
  tail" described the earlier state; the fix2 review re-executed the simulation and verified the
  shift arithmetic, block size and filtering rule. The prior recheck iterations
  (`review-p6-c4-d5-line-recheck-s24.md`, `review-p6-c4-d5-line-recheck-fix-s24.md`) were
  CHANGES_REQUESTED, but the current fix2 review is APPROVED.

---

## 3. Authoritative source for execution

The **only authoritative source for C4 execution is
`plans/phase6-c4-execution-checklist-fix-s24.md`** (review
`plans/review-phase6-c4-execution-checklist-fix-s24.md` **APPROVED**).

Any moves toward "rewrite" variants are currently blocked: the reviewed rewrite fixes are
CHANGES_REQUESTED and rewrite-fix3 is unreviewed. Execution of the C4 addendum must follow the
gates defined in the `...-fix-s24.md` baseline, verbatim in substance
(`plans/phase6-c4-execution-checklist-fix-s24.md:285-290`):

1. Validator returns **exit 0** (all predicates PASS); failing list empty.
2. **Step 0's five pre-execution re-grep results** (prep §8; checklist Step 0, L56-68) were run
   immediately before the edit and recorded.
3. Row-10 no-op is logged.
4. All edits are localised to the approved boundary: one 14-line block after L57.
5. Execution-plan row 9 is marked resolved by addendum.
6. Link checker run at report time; output, exit code and timestamp recorded, **not** claimed
   green.

---

## 4. Current open RCs and resolved items (corrected)

Open / blocking:

- **Rewrite chain:** `...-rewrite-s24.md`, `...-rewrite-fix-s24.md` and `...-rewrite-fix2-s24.md`
  are **CHANGES_REQUESTED** (direct reviews named in §1); `...-rewrite-fix3-s24.md` is
  **UNREVIEWED** (no review file exists). None of the rewrite variants may be used as an
  execution source.
- **C4 consolidated fix:** `plans/work-p6-c4-consolidated-fix-s24.md` is **CHANGES_REQUESTED**
  (`plans/review-p6-c4-consolidated-fix-s24.md`) due to conflicting review-history and
  validator-path instructions.
- **C4 addendum verification:** the chain has **CHANGES_REQUESTED** on its reviewed iterations
  (`plans/review-p6-c4-addendum-verify-s24.md` — malformed `prep §1.3` hash cell;
  `plans/review-work-p6-c4-addendum-verify-s24.md` — hash/coordinates/line attribution;
  `plans/review-work-p6-c4-addendum-verify-fix-s24.md` — missing newer gate and circular owner).
  Later `work-p6-c4-addendum-verify-fix2-s24.md` and `...-fix3-s24.md` exist on disk but have no
  review file, so they are unreviewed, not approved.

Resolved (not open):

- **C4 D5 line recheck:** **APPROVED** —
  `plans/review-p6-c4-d5-line-recheck-fix2-s24.md` approves
  `plans/work-p6-c4-d5-line-recheck-fix2-s24.md`; removed from the open-RC list and from the
  blocking conclusion.

**Conclusion retained:** C4 remains **BLOCKED** pending resolution of the open items above and
formal authorization of the D5 supersession via a non-circular (non-C5) owner. The approved
baseline requires a real D5 authorization record and a non-C5 amendment owner, neither of which
exists. This fix authorizes no edit, move, deletion or execution.

---

## 5. Files and read-only statement

| Path | Use |
|---|---|
| `plans/work-p6-c4-approved-checklist-diff-fix-s24.md` | This fix (only file written) |
| `plans/review-work-p6-c4-approved-checklist-diff-s24.md` | Governing CHANGES_REQUESTED review, read only |
| `plans/work-p6-c4-approved-checklist-diff-s24.md` | Original diff note being corrected, read only |
| `plans/phase6-c4-execution-checklist-fix-s24.md` | Approved baseline (L56-68, L285-290), read only |
| `plans/review-phase6-c4-execution-checklist-fix-s24.md` | APPROVED baseline review, read only |
| `plans/review-phase6-c4-execution-checklist-rewrite-s24.md`, `...-rewrite-fix-s24.md`, `...-rewrite-fix2-s24.md` | Direct rewrite verdicts, read only |
| `plans/review-p6-c4-consolidated-fix-s24.md` | Consolidated-fix review, read only |
| `plans/review-p6-c4-d5-line-recheck-fix2-s24.md` | APPROVED D5 recheck verdict, read only |
| `plans/review-p6-c4-addendum-verify-s24.md`, `plans/review-work-p6-c4-addendum-verify-s24.md`, `plans/review-work-p6-c4-addendum-verify-fix-s24.md` | Addendum-verification chain verdicts, read only |
| `plans/phase6-c4-prep-s23.md` | Prep §3.1 simulation and §8 pre-execution re-grep, read only |

Read-only: no source/test/evidence/decision/checklist/plan/config edit, no Git mutation, no file
move, no benchmark, no network or credential action. Only this fix file was written.
