# Review task (stage 1) — Phase 6 C3 classifier rules audit + 50-file sample specification (s34)

**User ruling (2026-12-19, final):**
- Back up `plans/` first (including untracked files).
- Write a classifier script and manifest as described.
- Keep cited evidence in place; archive the rest with `git mv`; `FAIL=0` on live docs, `WARN` allowed into the archive; C3 creates `plans/README.md`.
- One developer builds the script/manifest; you review the rules plus a 50-file sample.
- **Nothing may be moved/renamed/deleted until the user signs the manifest.**

**Mode:** read-only independent review. Do not edit source, existing plans, or the developer's script/manifest. Write only `plans/review-p6-c3-rules-audit-s34.md`.

**Inputs you must read (governing):** `plans/phase6-c3-prep-fix-s24.md` (§2.1 format, §2.2 controls, §3 gates, §5 gates), `plans/work-p6-c3-lean-archive-prep-s31.md` (§3 artifact format), `plans/phase6-c3-execution-plan-draft-fix-s27.md`, `plans/phase6-c3-latest-status-s27.md`, `decisions.md` Phase 6 rulings (Q1/Q2/Q5/Q6/Q7), and the user ruling above. The developer's task is `plans/work-p6-c3-classifier-manifest-s34.md`; their deliverables are `scripts/c3_classify_plans.py`, `plans/c3-archive-manifest.json`, and `plans/work-p6-c3-classifier-manifest-s34.md` (not yet present / may appear while you work — do not edit them).

## Stage 1 deliverable (do now, independent of the developer's output)

Write `plans/review-p6-c3-rules-audit-s34.md` (<=60 lines) containing:
1. **Acceptance checklist** derived from the ruling + prep for the classifier/manifest: required census fields (root/branch/HEAD/status count/scope hash/timestamp/scope predicate), per-file row fields (path, tracked/untracked, one of KEEP LIVE / ARCHIVE CANDIDATE / DEFER-USER-GATED, flat destination with filename preserved + collision check, scope tag, rationale, owner, reference impact, approval status HOLD-PENDING-USER-SIGN-OFF), rule-prompts:
   - cited-evidence predicate must be deterministic and defined over an explicit live-doc set (list which docs qualify as live for citation extraction; unresolved live controls/user-gate evidence kept in place; cited evidence kept in place).
   - rest archived via `git mv` to flat `plans/archive/<name>` (filename preserved), with untracked rows flagged for pre-move handling and included in census.
   - acceptance: FAIL=0 on live docs, WARN allowed into archive; baseline capture + post-move reconciliation; planned `plans/README.md` creation (lean index README, Q6=A) included as planned action, absent now.
   - signature pending; no moves before user signs; backup of `plans/` including untracked verified first; script deterministic, read-only, root-parameterized; manifest self-consistency/census drift rule.
2. **Independent 50-file stratified sample plan** from the current live census of `plans/` (before the developer's manifest): state the exact deterministic selection method and strata counts summing to 50, covering at minimum: (a) cited evidence kept live (files referenced by live docs), (b) archive candidates including historical phase docs, (c) untracked files under plans/, (d) user-gated/DEFER controls (e.g., C7/release and active phase-6 tracking), (e) nested/non-md files if present. Record the 50 selected paths + stratum labels in the review file (or an accompanying `plans/review-p6-c3-sample-50-s34.txt` list is allowed; mark it clearly). Do not read or copy the developer's manifest while selecting the sample; selection must be independent from census/rules you derive.
3. **Current no-move check:** record `git status --porcelain -- plans` count/no renames/deletions, `plans/README.md` absence, and current HEAD/branch, so later stage can confirm no moves happened.
4. **Open questions/risks** requiring supervisor/user attention (e.g., ambiguous cited-evidence predicate, untracked git mv handling, drift after review files are added).

Reply **done** with review-file path and the 50-file sample list path (or blocked with predicate). Stage 2 (verified against the developer's manifest/script: sample classifications + rules compliance + no-move check) will be assigned to you after the developer finishes.
