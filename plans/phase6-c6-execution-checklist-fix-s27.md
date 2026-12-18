# Phase 6 C6 Execution Checklist Fix

This document provides a corrected execution checklist for Phase 6 C6 (Verification Engineer), resolving all required changes from `plans/review-phase6-c6-execution-checklist-s24.md`.

## 1. Governing Scope and Constraints

C6 is strictly **read-only**. According to `plans/phase6-execution-plan.md:160–185`, the Verification Engineer (Dev F) has **no edit authority**.

### 1.1 Sequence and Ownership
- **Pre-conditions:** C6 must be executed **after** the completion of C1, C2, C3, C4, and C5.
- **Ownership Boundary:** C6 cannot authorize patches for `scripts/check_relative_links.py`, typo fixes in `plans/`, or any other source/doc modifications. Those are the responsibility of the specific Chunk owners (e.g., C3 Plans Librarian for typo fixes and file moves).
- **Decision Gates:** Any change to the checker's logic (Patch A) or the resolution of the "segment-matching" logic must be explicitly authorized by the Supervisor. C6 only executes the *approved* tool set.

---

## 2. Baseline and Expected Measurements

The following pre-patch measurements are established using the current live tree at `HEAD`.

### 2.1 Current Baseline (Pre-Patch)
- **Scan Result:** `Scanned 7285 Markdown files`, `OK=531 WARN=0 FAIL=360`.
- **Total Targets:** The checker counts targets before classification.
- **Observed Failures:** 359 unique failures + 1 typo failure = 360.
- **Snapshot Presence:** These failures are duplicated in the source snapshot (`phase5-results/source-snapshot-final-s24/`), as the snapshot was taken before these issues were resolved.

### 2.2 Post-Patch Expectations
Expectations are based on the approved "Patch A" (Segment-based skipping).

- **Expected Behavior:** A target containing the segment `.cao-tasks` in its path is skipped.
- **Quantitative Effect:**
    - **Total Targets:** Decreases by the number of `.cao-tasks` targets.
    - **FAIL Count:** Decreases by exactly the number of targets that exhibit the `.cao-tasks` failure pattern.
- **Verification:** C6 verifies that the `FAIL` count drops and that `FAIL` does not include any targets containing `.cao-tasks`.

---

## 3. Regression Tests and Validation

The "matrix" approach is replaced by named, isolated regression tests using a temporary directory. These tests must be authorized before execution.

### 3.1 Isolated Test Set
Use `mktemp -d` to create a test environment.

| Test Case | Setup | Expected Exit | Expected Findings |
| :--- | :--- | :--- | :--- |
| **Clean Block** | File with valid relative links. | 0 | `FAIL=0`, `WARN=0` |
| **Broken Block** | File with a link to a missing file. | 2 | `FAIL=1`, `WARN=0` |
| **Warn Block** | File with link to `docs/history/legacy-plans/`. | 2 (strict) | `WARN=1`, `FAIL=0` |
| **Skipped Block** | File with link to `some_dir/.cao-tasks/file.md`. | 0 | `FAIL=0` (target skipped) |
| **Outside Root** | Link to `/etc/passwd`. | 2 | `FAIL=1` (invalid root) |
| **JSON Contract** | Run with `--json`. | 0 | Valid JSON with matching counts. |

### 3.2 Validation Commands
Commands must capture the process exit code immediately before any other shell output.

```bash
# Example validation pattern
TMP_DIR=$(mktemp -d)
# ... create files ...
python3 scripts/check_relative_links.py --root "$TMP_DIR" --strict
RC=$?
echo "Exit code: $RC"
# ... verify findings ...
rm -rf "$TMP_DIR"
```

---

## 4. Gate and Diagnostics Verification

### 4.1 JSON and Stdout Consistency
Verify the JSON output contract is unchanged:
1. Run `python3 scripts/check_relative_links.py --root . --strict --json out.json > out.txt 2>&1`.
2. Capture `RC=$?`.
3. Compare `out.txt` counts (`FAIL=n`) with `out.json`'s `fail` field.
4. Assert `RC` matches the expected failure mode (e.g., `RC=2` if any FAIL found).

### 4.2 Diagnostic Fail-Closed Behavior
Ensure the checker does not report success if it crashes.
- **Test:** Run with an invalid argument.
- **Expectation:** Exit code $\neq 0$.

---

## 5. Final Sign-Off Criteria

C6 is complete when:
1. The approved `scripts/check_relative_links.py` (Patch A applied) is run against the `HEAD` tree.
2. The `FAIL` count is verified to have dropped (excluding the `.cao-tasks` targets).
3. All isolated regression tests in $\S 3$ pass with the exact expected exit codes and counts.
4. A verification note is written recording the final `OK/WARN/FAIL` counts.

---

## 6. Grounding and Citations

- **S-Scope:** Based on `plans/phase6-execution-plan.md:160–185` (C6 is read-only).
- **Baseline:** Based on live `python3 scripts/check_relative_links.py --root . --strict` result (`FAIL=360`).
- **Patches:** Based on `phase6-c6-checker-fix-prep-s23.md`.
- **Review:** Resolves all items in `plans/review-phase6-c6-execution-checklist-s24.md`.
