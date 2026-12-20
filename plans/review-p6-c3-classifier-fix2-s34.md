# Re-review — Phase 6 C3 classifier/manifest fix2 (s34)

**Verdict: CHANGES_REQUESTED.** Items 1, 4 and 6 pass; items 2, 3 and 5 remain incomplete. This exact
manifest must not go to user signature. Only this review was written; no deliverable was edited or moved.

## 1. Boundary-aware citations — PASS
Independent matching over the seven root documents found zero citation-supported KEEP rows without a
boundary-aware hit. The paired regressions are correct: `review-work-p5-api-tests-g-s26.md` is KEEP LIVE
while `work-p5-api-tests-g-s26.md` is ARCHIVE; the phase5 truncation companion review/base pair is likewise
KEEP/ARCHIVE. KEEP is 2661 versus the 2765 baseline (-104, including census/protection changes). Of 118
current substring-only matches, 117 are ARCHIVE and one is independently protected; none is citation-only KEEP.

## 2. Protected controls/live corpus — FAIL
`scripts/c3_classify_plans.py:322,382` builds/checks `protected_set` from only APPROVED_LIVE_CONTROLS and
PROTECTED_BAN. `is_protected()`/`PROTECTED_GLOBS` (`:69-114,140-141`) are never used for classification.
Consequently **44 rows matching the script's own protected patterns remain ARCHIVE CANDIDATE**, including
`phase6-c1-execution-plan-draft-fix2-s27.md`, `review-phase6-c3-prep-fix-s24.md`,
`work-p6-c3-prep-final-recheck-s24.md`, and `review-phase6-c5-prep-s23.md`. This violates the complete
protected-set requirement; the report's claim that the C5 paired review is “correctly ARCHIVE” is also wrong.
Apply the reviewed protected predicate in classification/rationale, regenerate, and re-review every protected row.
The controls now load from `plans/`, and the membership-only versus seven-root citation-corpus distinction is
clear. However `acceptance.live_docs_gate` and `link_check.interpretation` still say **8 root live docs** although
the emitted/searched list contains **7**; correct that remaining count misstatement.

## 3. Governance/reference fields — FAIL
Field presence, README KEEP LIVE handling, 19-scope/9-role owner vocabulary, and corpus-only inbound limits pass.
But all **6021 rows have outbound_reference_count=0**. This is false: for example,
`phase6-docs-consolidation-plan.md:300` links `./phase-plan-r4.md`; five rows with ordinary same-directory
Markdown links were independently found with zero emitted outbound references. `outbound_targets` (`:346-367`)
strips `./` and then requires a `plans/` prefix instead of resolving relative to the source. Use the sanctioned
scanner/resolution semantics (including definitions), add regression coverage, and regenerate reference data.
The repo-wide evidence is also inaccurate: exact `verdict-tally-s26.txt` matching gives 302 census paths,
**251 ARCHIVE + 51 KEEP**, not the manifest/report's 232 ARCHIVE. Correct/rebind that evidence; the full audit
may remain explicitly PENDING, but its disclosed partial evidence must be truthful.

## 4. Artifact identity/hashes — PASS
`py_compile` and JSON parsing pass. Script `4c09bd04…842f` and manifest `a3d09257…8e67` match disk/report;
the embedded script hash matches. No self-referential whole-file hash remains, detached `sha256sum` binding
matches exactly, and signature status is PENDING USER SIGN-OFF.

## 5. Provenance/drift — PARTIAL
Real capture `2026-12-19T13:15:25Z`, timestamp override, 6021=5984 tracked+37 untracked, and recomputed
path/disposition/content hashes pass. However `drift_rows` (`:473-477`) excludes the root citation corpus,
classifier/rule input, and emitted inbound/outbound reference data required by original item 5. Citation-line or
reference changes can therefore leave `drift_sha256` unchanged. Include relevant rule/reference inputs in approval
invalidation and fix the stale `--timestamp` help claiming a HEAD-date default. Current parallel additions already
make the capture provisional; deterministic sorted construction/override was inspected and the full double run skipped as permitted.

## 6. Backup/rollback and no moves — PASS WITH REQUIRED FINAL REFRESH
Independent scan found 6025 backup files/44,158,953 bytes and none missing from live. The 13:35 verifier's zero
mismatch claim is consistent with disk chronology: the sole current mismatch is the work report edited at 13:40;
the re-review task is a later addition. The rollback recipe now discloses post-backup additions. Refresh the backup
with the final census. Non-`??` plan status, tracked plan diff and staged diff are empty; HEAD is `ef144c1a…e45e9`;
`plans/archive/` contains only `CONSOLIDATION-SUMMARY.md`.

**Release gate:** fix items 2, 3 and 5 and repeat independent review. Final census refresh, fresh backup, and
re-approval of the exact refreshed artifact remain mandatory immediately before user signature; no moves authorized.
