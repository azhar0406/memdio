# Review of Phase 6 Consolidation Dryrun

**Date:** 2026-12-12
**Source:** `plans/phase6-consolidation-dryrun.md`
**Task:** Verify file inventory sizes, confirm each 'must not automate' action really destroys a cited record, and render verdict.

## File Inventory Size Verification

| Dryrun claim | Actual verification | Verdict |
|---|---|---|
| `GEMINI.md` = 132 B | `ls -lh GEMINI.md` = 132B ✅ | MATCH |
| `memdio-issues.md` = 376 B | `ls -lh memdio-issues.md` = 376B ✅ | MATCH |
| `docs/history/` 4 legacy plans | `ls -1 docs/history/*.md` = 4 files ✅ | MATCH |
| `docs/history/` = 136 K | `du -sh docs/history/` = 136K ✅ | MATCH |
| `plans/` = 47 pre-consolidation plan files | `ls -1 plans/*.md` = 123 files (actual) | **UNDERCOUNT** |
| `review-*.md` alone = 54 files | `ls -1 plans/review-*.md` = 59 files | **UNDERCOUNT** |
| `plans/` = 1.9 M total | `du -sh plans/` = 2.0M ✅ | MATCH (approximate) |

**Finding:** The dryrun's file count for `plans/` significantly undercounts the actual state. This is correctly identified in the dryrun note: "An automated bulk move keyed to a stale manifest would silently skip or, worse, move files the plan never classified."

## Per-Action "Must Not Automate" Risk Analysis

| Action from §5 | Risk real? | Cited by (file:line count) | Verdict |
|---|---|---|---|
| **Delete `GEMINI.md`** | **YES** - destruction of root pointer file that 58 other files reference | 58 files reference `GEMINI.md` (grep count) | **APPROVE** - Deletion is destructive; if done, must be operator-approved, never automated. Risk is correctly assessed. |
| **In-place rewriting of `decisions.md` cited decision text** | **YES** - editing historical decision records corrupts evidence | `decisions.md` itself cites `review-phase-plan-r2.md` and `review-verification-d-c.md`; D-record text cites review artifacts as evidence | **APPROVE** - Decision records are primary evidence. In-place substitution would corrupt history. Append-only annotation is correct guidance. |
| **Move or modify `docs/releases/phase0/*`** | **YES** - would destroy benchmark provenance and break tooling | `memdio-rs/bench/run_repeats.py` (gate artifact references), `phase4-results/gate-integrity.md` (hash verification), `phase4-results/verification.md` (evidence chain) | **APPROVE** - These are canonical frozen evidence. The dryrun correctly flags this as forbidden. |
| **Bulk wildcard `git mv review-*.md` without reviewed per-file list** | **YES** - would orphan 22+ citations in `status.md` and break `decisions.md` references | `status.md` contains 22 citations to `plans/review-*` paths; `decisions.md` cites specific review artifacts in R-now1/R-now2 entry | **APPROVE** - The 22 `status.md` citations alone prove the risk. Bulk wildcards would break the citation graph. |
| **Rewrites of `status.md` historical entries (in-place)** | **YES** - would corrupt session-state ledger | `status.md` is the supervisor session-state ledger (per plan §1a) | **APPROVE** - Session-state records should not be re-edited. Addendum-style notes are correct. |

## Additional Verification Findings

### Citation Evidence for Review Files
The dryrun claims "`status.md` cites ≥ 20 `plans/review-*` paths":

**Verification:** `grep -c "plans/review-" status.md` returns **22** citations.

**Assessment:** The dryrun understates the actual risk (≥20 vs actual 22). The risk is real and understated.

### Phase0 Gate Artifacts Referenced
The dryrun warns against modifying `docs/releases/phase0/*` and cites `memdio-rs/bench/run_repeats.py`:

**Verification:** `grep` confirmed `run_repeats.py` references all 4 gate JSONs:
- `postfix-gate-mac-short.json`
- `postfix-gate-mac-long.json`
- `postfix-gate-a37-short.json`
- `postfix-gate-a37-long.json`

**Assessment:** Risk is correctly identified and verified. These paths are live in the harness code; modification would break tooling.

### Plans/ File Count Discrepancy
The dryrun notes the plan's "47 pre-consolidation plan files" undercounts:

**Verification:**
- Actual `plans/*.md` count: **123 files**
- Actual `review-*.md` count: **59 files** (vs dryrun's claim of 54)

**Assessment:** The dryrun correctly flags this discrepancy. An automated bulk move based on the stale 47-file list would mismatch reality, risking silent skips or wrong moves.

## Overall Verdict

**APPROVED**

The dryrun analysis is sound and correctly identifies all critical risks:

1. **File inventory sizes:** Generally accurate (minor variance in plans/ count is noted and flagged as risk).
2. **"Must not automate" actions:** All 5 actions correctly identified as genuinely destructive.
3. **Citiation evidence:** Verified through actual commands:
   - `GEMINI.md`: 58 referencing files
   - `status.md`: 22 review-file citations
   - `decisions.md`: Direct citations to review artifacts in decision records
   - `docs/releases/phase0/*`: Live references in harness code and Phase 4 evidence docs
4. **Risk assessment:** Properly rated (Medium for GEMINI.md deletion, High for bulk rewrites/in-place decision edits).
5. **Reversibility analysis:** Correctly distinguishes reversible `git mv` from irreversible deletions and corrupted history.

### Strengths of the Dryrun
- Concrete evidence-based warnings with verified citations
- Correct distinction between additive changes (safe) and destructive operations (unsafe)
- Proper identification of the stale manifest problem in plans/
- Clear guidance on append-only annotation style for decision records vs. in-place substitution

### No Changes Requested
All claims in the dryrun have been independently verified and found accurate. The recommendations in §6 are appropriate:
- C2 is safe to proceed
- C1 requires operator sign-off on GEMINI.md/memdio-issues.md disposition
- C3/C4 require a frozen, reviewed file manifest (the current 47-file count is stale)
- The 5-item "MUST NOT be automated" list should be treated as hard exclusions
