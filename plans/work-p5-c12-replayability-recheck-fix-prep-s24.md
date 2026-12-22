# P5 C12 Replayability Recheck Fix — Verification Prep (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY preparation for reviewer.
**Purpose:** Provide the exact, reproducible checks needed to verify the corrections for `plans/review-work-p5-c12-replayability-recheck-s24.md` (3 RCs).

---

## 1. RC1 Verification: Recount and Mapping
The review flagged fabricated counts and headcount mismatches in the a-priori la-plan.

### 1.1 Source File Audit
The target of the re-verification is `plans/work-p5-c12-replayability-check-fix-s24.md`.
**Reviewer should run:**
```bash
# Total lines
wc -l plans/work-p5-c12-replayability-check-fix-s24.md

# Total ## headings
grep -c '^## ' plans/work-p5-c12-replayability-check-fix-s24.md

# Verdict counts specifically within THIS file
grep -c 'APPROVED' plans/work-p5-c12-replayability-check-fix-s24.md
grep -c 'CHANGES_REQUESTED' plans/work-p5-c12-replayability-check-fix-s24.md
grep -c 'BLOCKED' plans/work-p5-c12-replayability-check-fix-s24.md
```
**Expected Result:** The fix must show the actual line count (e.g., 56), correct heading count (e.g., 6), and the true verdict counts for that specific file, not the repository-wide `grep` totals.

### 1.2 Review Mapping
The fix must identify the correct approved review for the target file.
**Reviewer search:**
- Search for `review-work-p5-c12-replayability-check-fix-s24.md` and confirm its verdict is **APPROVED**.

---

## 2. RC2 Verification: Execution & Provenance
The review flagged a contradiction between "no cargo ran" and "commands ran via shims".

### 2.1 Command Execution Audit
The fix must explicitly state which commands were executed and which were not.
**Reviewer should verify:**
- Is there a clear statement that **no new** `cargo` or `pytest` runs were performed?
- Are the recorded results clearly attributed to historical evidence (e.g., `phase5-results/c12-rust-verification-loop.txt`) rather than new live executions?

### 2.2 Provenance & HEAD Audit
The fix must provide an accurate capture time and HEAD.
**Reviewer should verify:**
- Capture time is present and consistent with the session.
- The HEAD cited matches the current tree state or is clearly distinguished as a historical reference.

---

## 3. RC3 Verification: Replayability & Outcomes
The review flagged insufficient identity proof (hashes subset) and lineage errors.

### 3.1 Hash Subset Disclosure
The 12 recorded hashes in `input-hashes.txt` are a subset of the dirty tree.
**Reviewer check:**
- Does the fix explicitly state that the 12 hashes are a **subset**?
- Does it avoid claiming that matching these 12 hashes constitutes a complete identity proof of the full dirty tree?

### 3.2 Path/Citation Audit
Verify the claim regarding "no stale citations/paths".
**Reviewer check:**
- Verify that the `pytest` path mentioned in the report actually exists and does not have the known working-directory mismatch.

### 3.3 HEAD Lineage Verification
The review flagged incorrect parent/child relationships between commits.
**Reviewer should run:**
```bash
# Verify parents of 0aee456
git log -1 --format=%P 0aee456

# Verify ancestry of 4563094 and 6a8e587
git merge-base --is-ancestor 6a8e587 4563094 && echo "6a8e587 is ancestor"
```
**Expected Result:** The fix must correctly describe the relationship between the fix's HEAD, the current HEAD (`0aee456`), and historical snapshots.

---

## 4. Summary of Required Corrections

| RC | Core Requirement | Verification Method |
|---|---|---|
| **RC1** | Honest counts / Correct Mapping | `wc` / `grep -c` / Review search |
| **RC2** | Non-contradictory Execution Claim | Textual audit of "run" vs "no-run" claims |
| **RC3** | Qualified Hash/Path/Lineage Claims | Subset disclosure / Path check / `git log` |
