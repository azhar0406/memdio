# Fix 3 — Phase 6 C3 classifier/manifest: remaining CHANGES_REQUESTED items 2, 3, 5 (s34, developer A)

Reviewer `bc2c64bc` re-reviewed fix2 in `plans/review-p6-c3-classifier-fix2-s34.md` (verdict CHANGES_REQUESTED;
items 1, 4, 6 pass). Fix the remaining items 2, 3, 5 in `scripts/c3_classify_plans.py`,
`plans/c3-archive-manifest.json`, and report `plans/work-p6-c3-classifier-manifest-s34.md`.

**Still absolute:** NO moves/renames/deletes, no stage/commit/push; manifest remains draft pending user signature;
no edits to other plans/source. `plans/README.md` stays as approved draft.

**Required changes:**
1. **Item 2 protected controls/live corpus — complete protected set.** `protected_set` currently uses only
   `APPROVED_LIVE_CONTROLS + PROTECTED_BAN`; `is_protected()`/`PROTECTED_GLOBS` (`scripts/c3_classify_plans.py:69-114,140-141`)
   are never used for classification, leaving 44 protected-pattern rows ARCHIVE CANDIDATE (e.g.
   `plans/phase6-c1-execution-plan-draft-fix2-s27.md`, `plans/review-phase6-c3-prep-fix-s24.md`,
   `plans/work-p6-c3-prep-final-recheck-s24.md`, `plans/review-phase6-c5-prep-s23.md`). Apply the reviewed protected
   predicate in classification and rationale so every protected-pattern row is KEEP LIVE/DEFER per prep §2.2/§5
   (including paired reviews); fix the report's incorrect claim that review-phase6-c5-prep-s23 is correctly ARCHIVE;
   re-check all protected rows after regeneration. Also fix count misstatements: `acceptance.live_docs_gate` and
   `link_check.interpretation` say "8 root live docs" but the emitted/searched list has **7** root docs (plus controls
   loaded from plans/ membership-only); correct everywhere.
2. **Item 3 governance/reference fields — fix outbound references.** All 6021 rows report
   `outbound_reference_count=0`, which is false (e.g. `plans/phase6-docs-consolidation-plan.md:300` links
   `./phase-plan-r4.md`; five rows with ordinary same-directory Markdown links found zero). Bug:
   `outbound_targets` (`:346-367`) strips `./` then requires a `plans/` prefix instead of resolving relative to the
   source file. Use the sanctioned scanner/resolution semantics (from `scripts/check_relative_links.py`, including
   Markdown definitions), emit accurate outbound reference paths/counts, add regression coverage, regenerate.
   Also correct repo-wide partial evidence truthfully: exact `verdict-tally-s26.txt` matching gives **302 census
   paths = 251 ARCHIVE + 51 KEEP**, not "232 ARCHIVE"; rebind evidence (audit may remain explicitly PENDING) and
   update report.
3. **Item 5 provenance/drift — include rule/reference inputs.** `drift_rows` (`:473-477`) excludes the root citation
   corpus, classifier/rule input, and emitted inbound/outbound reference data; citation-line/reference changes could
   leave `drift_sha256` unchanged. Include relevant root-corpus/classifier-rule/reference inputs in drift/approval
   invalidation (drift_sha256 must cover them), and fix stale `--timestamp` help claiming a HEAD-date default.
4. **Final refresh + backup:** after fixes, regenerate manifest; refresh immutable presign backup outside repo
   (`/home/node/tmp/opencode/plans-backup-c3-s34-presign/` or a fresh presign dir) including all untracked files and
   `BACKUP-VERIFY` 0 mismatches; update report with new script/manifest hashes, counts, protected/outbound examples,
   drift fields, exact refresh command, and truthful capture/provisional note. Note final census refresh + review
   re-approval are required immediately before user signature; no moves.

**Acceptance:** `python3 -m py_compile scripts/c3_classify_plans.py`; script runs cleanly and JSON parses; verify:
0 protected-pattern rows remaining ARCHIVE (or explicitly justified), >0 outbound references where links exist (with
examples matching parser), live_docs count consistent (7 root + controls), drift_sha256 inputs include corpus/rules/
references, hashes match disk/report, backup verified 0 mismatches; deterministic construction/override preserved;
no moves (`git status --porcelain -- plans` excluding `??` empty; `plans/archive/` unchanged). Reply done with
exact results or blocked with predicate. No secrets.
