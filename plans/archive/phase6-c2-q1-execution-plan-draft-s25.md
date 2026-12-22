# P6-C2-Q1 Execution Plan Refresh (s25)

**Objective:** Refresh the Q1 (GEMINI retire) execution plan draft against live files and latest rulings.
**Status:** `BLOCKED` (Pending explicit user ruling)

## 1. Current State Audit (HEAD)
- **`GEMINI.md`:** Absent (No-op for removal).
- **Prose References:** The project contains 16 planned references to GEMINI-related work (as tracked in the Q1 options plan); these are prose mentions and not Markdown links.
- **Link Checker:** Current strict-link check shows `FAIL=344` overall. Q1 itself has zero target links, meaning it does not contribute to the failure, but the repository-wide gate remains blocked.
- **Inventory:** The tracked inventory consists of 64 lines / 15 paths (1 config, 27 active/current-planning, 36 dated/history).

## 2. Evaluation of Options (Based on Approved Final Note)
Based on the approved final note (`plans/review-p6-c2-q1-final-note-s24.md`):

- **Option A (Recommendation):** Retire GEMINI as a "soft" retirement (no-op on `GEMINI.md`, acknowledge in logs). This is the current baseline and is not a ruling.
- **Option B (Rulings Required):** "Hard" retirement including explicit pointer creation/tracking and potential `.gitignore` policy changes.
- **Current Ruling:** **NO EXPLICIT USER RULING** has been made. The status remains "Recommendation" (Option A) until a formal decision is recorded.

## 3. Proposed Execution Sequence (Conditional)
*Once a ruling is provided, the following steps apply:*

### Phase 1: Pre-execution Capture
1. **State Dump:** Capture absolute SHA-256 and byte-counts for the 15 tracked paths.
2. **Link Baseline:** Run strict-link checker and capture JSON for current state.
3. **Inventory Sync:** Verify current working tree matches the 64-line inventory.

### Phase 2: Execution (Conditional on Ruling)
- **If Option A (Soft):** No-op on `GEMINI.md`. Add a "Decision Record" entry to `status.md` (if approved) citing the user ruling.
- **If Option B (Hard):** 
    - Create a pointer/tombstone file if approved.
    - Update `.gitignore` if authorized.
    - Track the new pointer in the project inventory.

### Phase 3: Post-Execution Verification
1. **Integrity Check:** Verify no unintended byte changes in snapshot/history files.
2. **Link Delta:** Re-run strict-link checker; verify zero new findings under `docs/` or `plans/`.
3. **Final State Capture:** Capture final SHA-256 and byte-counts.

## 4. Stop Conditions & Fail-Closed Guards
- **Unresolved Ownership:** Any path with unknown ownership encountered during execution stops the process.
- **Symmetry Failure:** If pre-action and post-action inventories mismatch in any way not explicitly authorized by the ruling, the process stops.
- **Link Regression:** Any new `FAIL` or `WARN` in the link checker's `docs/` or `plans/` scope blocks final approval.

## 5. Conclusion
The execution plan is ready for deployment once a formal user ruling (Soft vs Hard retirement) is obtained. Currently, no execution is authorized.
