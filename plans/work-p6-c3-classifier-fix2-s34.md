# Fix 2 — Phase 6 C3 classifier/manifest: independent review CHANGES_REQUESTED (s34, developer A)

Reviewer `bc2c64bc` returned **CHANGES_REQUESTED** in `plans/review-p6-c3-classifier-manifest-s34-independent.md`
(also see earlier `plans/review-p6-c3-classifier-manifest-s34.md`). The 50/50 sample matched, but the independent
review found real classification errors and missing required governance fields.

**User ruling still absolute:** back up `plans/` first incl. untracked; keep cited evidence live; archive the rest
with `git mv`; `FAIL=0` on live docs; `WARN` allowed into archive; C3 creates `plans/README.md`; **NO moves or
renames/deletes/stage/commit/push until the user signs the manifest.** `plans/README.md` draft was created by dev C
under the user's parallel instruction; do not touch it here.

**Files you own/change:** `scripts/c3_classify_plans.py`, `plans/c3-archive-manifest.json`,
`plans/work-p6-c3-classifier-manifest-s34.md`, and a fresh backup outside repo. Do not edit any other plan/source.

## Required fixes (address ALL of items 1–6 of the independent review)

1. **Citation matching (item 1).** Replace substring basename matching with boundary-aware matching: exact
   relative-path forms and standalone basename/token matching (using the sanctioned parser for link evidence).
   Prevent a review filename from marking a differently named underlying work/phase file LIVE (e.g.
   `review-work-p5-api-tests-g-s26.md` must NOT mark `work-p5-api-tests-g-s26.md` live; likewise
   `review-phase5-c16-truncation-companion-draft-s24.md` vs base phase file). Add paired `review-...`/`work-...`
   regression checks. The independent reviewer found 92 KEEP rows supported only by substring hits — fix the
   predicate and regenerate, then report the new counts and verify those false positives are gone.

2. **Protected controls + live corpus loader (item 2).** Implement the complete protected-control set required by
   prep §2.2/§5 (`plans/phase6-c3-prep-fix-s24.md:36-41`, `plans/review-p6-c3-rules-audit-s34.md:19-23`):
   current Phase 6 execution/ops/dry-run/readiness and C3/C4/C5/C6 preparation records must be KEEP LIVE /
   DEFER/USER-GATED per the prep, not ARCHIVE CANDIDATE. At minimum reclassify `plans/phase6-c5-prep-s23.md`
   (and its paired review appropriately), then audit the whole protected set so no control is archived.
   Fix `APPROVED_LIVE_CONTROLS` loading: the bare basenames are opened at repo root instead of under `plans/`
   (`scripts/c3_classify_plans.py:44-51,185-194`), so none of the six controls is actually searched. Load them
   from `plans/<name>`, emit the correct `live_docs` count (7 root docs + controls actually loaded; state the
   exact list), and distinguish live evidence citations from historical inventory mentions before regenerating.
   A diagnostic application of the declared predicate found 203 ARCHIVE rows mentioned by those controls; handle
   this with reviewed rule semantics, not a blind bulk flip.

3. **Per-row governance/reference fields and scope/owner (item 3).** Add required per-row fields from s31 prep:33-34
   / execution plan:108-126: paired artifact, outbound references, holds (C7/other), plus inbound reference sources
   (with paths/lines), content hash, owner, rationale. `inbound_reference_sources` must not present corpus-only
   zeroes as complete reference impact: document the corpus-only limit and, if feasible, compute repo-wide
   inbound/outbound audit truthfully (e.g. exact path matching against root `verdict-tally-s26.txt` finds ~232
   ARCHIVE rows) or explicitly gate the audit pending; record `repo_wide_audit_pending` and exact commands/limits.
   Replace filename-derived pseudo-owners/unique scope tags (5,999 unique scopes for 6,003 rows; pseudo-owners
   like `phase3-abi3-decision-owner`) with the governing scope vocabulary and real actionable phase/control owners.
   Add `plans/README.md` row/planned action correctly (it now exists as a draft created per user parallel ruling;
   classify appropriately KEEP LIVE planned control and note it).

4. **Exact-artifact identity/report hashes (item 4).** The 12:50 fix moved to detached binding and updated script
   hash; ensure no self-referential whole-file hash remains and all report/embedded hashes match the actual
   on-disk script/manifest (`sha256sum script c3-archive-manifest.json`). Update `plans/work-p6-c3-classifier-manifest-s34.md`
   §2/§3 with the current script SHA and the detached exact-artifact binding procedure; bind final checked-in
   commit at approval per governing plan.

5. **Census provenance/drift detection (item 5).** Record the real census capture time (currently
   `head_commit_ts_utc` uses HEAD committer date `2026-12-19T09:40:32Z`, not capture time); support explicit
   reproducible override if needed. Drift detection must hash row content/disposition and relevant live-rule
   inputs, not only path names, so content/classification changes invalidate approval. Refresh the complete census
   immediately before signature and re-run checks; note provisional refresh.

6. **Backup-first/rollback evidence (item 6).** Preserve a fresh immutable pre-signature/pre-move backup outside
   repo including all untracked files (e.g. `/home/node/tmp/opencode/plans-backup-c3-s34-presign/`), verify every
   file hash-identical (write `BACKUP-VERIFY.txt` with counts/mismatches=0), and accurately document the timeline
   limitation (the earlier backup was refreshed after manifest/report output). Replace the manifest rollback recipe
   `cp -a backup/. plans/` exact-rollback claim: state exact rollback requires removing post-backup additions
   too; no restoration/deletion is authorized now.

**Acceptance (all must pass):**
- All items 1–6 addressed with explicit evidence in report (counts before/after, commands, results).
- `python3 -m py_compile scripts/c3_classify_plans.py` passes; `python3 scripts/c3_classify_plans.py --out plans/c3-archive-manifest.json` runs cleanly and JSON parses; determinism (byte-identical on temp re-run, or document only timestamp/override fields) verified; script/manifest hashes in report match disk.
- Row count = current `plans/` recursive file count; every row has required fields; no dispositions from substring false positives remain; protected controls are KEEP LIVE/DEFER; no collision; signature pending.
- Fresh backup outside repo verified 0 mismatches; includes all untracked files.
- **No moves/renames/deletes/`git mv`/stage/commit/push occurred.** `git status --porcelain -- plans` shows no `R`/`D`/`M` of existing tracked plans (only your untracked additions if any); `git diff --stat` unchanged for existing files; `plans/archive/` unchanged (only `CONSOLIDATION-SUMMARY.md`).
- Report `plans/work-p6-c3-classifier-manifest-s34.md` updated with all counts/hashes/commands/limitations.

Reply **done** with summary + report path, or **blocked** with failing predicate. No secrets.
