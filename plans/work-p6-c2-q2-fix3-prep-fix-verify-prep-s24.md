# P6 C2 Q2 Fix3 Prep Fix — Verification Prep (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY preparation for reviewer.
**Purpose:** Provide exact, reproducible checks to verify the corrections for `plans/review-work-p6-c2-q2-fix3-prep-s24.md` (3 RCs).

---

## 1. RC1: Parser Coverage & Edge Cases
The review flagged that the a-priori parser returns "zero recognized hits" but does not prove absolute zero inbound targets due to specific syntax omissions.

### 1.1 Parser Limitations Audit
The reviewer must verify that the parser in `plans/work-p6-c2-q2-fix3-prep-s24.md` (and its la-plan) is qualified.
**Reviewer should check for the following omitted cases:**
- **Query Strings:** Targets like `memdio-issues.md?section=1`.
- **URL-encoded Names:** Space or special character encoding in paths.
- **Repository-Root-Relative:** Targets starting with `/` and resolving to the root.
- **Markdown Images:** `![]()` syntax targeting the file.
- **Wiki Links:** `[[memdio-issues]]` or `[[memdio-issues.md]]`.

### 1.2 Parser Control Verification
**Reviewer should run:**
- **Positive Control:** Verify that the parser correctly identifies a known link to `memdio-issues.md` in a control file (e.g., `decisions.md`).
- **Negative Controls:** Run the parser against files containing only "false positive" strings (e.g., quoted command text) to ensure no over-counting.
- **Verdict:** The result "zero" must be characterized as "zero recognized hits using the following resolution rules" rather than an absolute proof of zero links.

---

## 2. RC2: Provenance, Review Status & Count Scope
The review flagged a failure to distinguish between the la-plan's capture and a prior APPROVED review.

### 2.1 Review Provenance
**Reviewer should verify:**
- **Prior Approval:** Confirm that `plans/review-phase6-c2-q2-memdio-issues-options-fix3-s24.md` existed at 08:54Z and was marked **APPROVED**.
- **Current Assessment:** Confirm that the 09:54Z prep is a separate verification of that approved artifact, not a substitute for the prior review.

### 2.2 Census Labeling and Scope
The `git grep` census (1,002 lines / 233 files) must be accurately scoped.
**Reviewer should run:**
```bash
# Census of tracked paths in the working tree
git grep -c "memdio-issues" $(git ls-files) | wc -l
```
**Verification points:**
- **Labeling:** The count must be labeled as "tracked paths searched in the working tree", not "all working-tree files".
- **Snapshot Noise:** The reviewer should acknowledge that the 1,002 matches include triplet copies of the `plans/` tree inside `phase5-results/` snapshot directories.
- **Consistency:** The count must be time-bound and HEAD-bound to prevent "drift" from being perceived as a defect in theL-plan.

---

## 3. Summary of Verification Gates

| RC | Requirement | Verification Method |
|---|---|---|
| **RC1 (Parser)** | Qualified Zero Result | Audit of syntax omissions $\rightarrow$ Positive/Negative control runs |
| **RC2 (Provenance)** | Correct Review Timing | Timestamp check of `review-...-fix3-s24.md` vs prep capture |
| **RC2 (Census)** | Correct Scope Labeling | `git ls-files` grep $\rightarrow$ Snapshot-aware classification |
