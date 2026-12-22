# Re-review fix3 — Phase 6 C3 classifier/manifest (s34)

**Verdict: APPROVED (with one minor note).** Mode: read-only. Only write: this file. Root
`/home/node/work/memdio`, branch `phase5-parity`, HEAD `ef144c1a`. All verification from disk/commands.

## Item 2 (protected predicate) — PASS
- `PROTECTED_BAN` (8 exact) + `PROTECTED_GLOBS` (glob) applied via `is_protected()` (script:141-142),
  called in `is_keep_live` (script:149). Spot-checks all KEEP LIVE: `phase6-c1-execution-plan-draft-fix2-s27.md`,
  `review-phase6-c3-prep-fix-s24.md`, `work-p6-c3-prep-final-recheck-s24.md`, `review-phase6-c5-prep-s23.md`,
  `phase6-c5-prep-s23.md`. Imported the script's `is_protected` and ran it over every ARCHIVE row: **0
  protected-pattern leaks**. All 83 protected-pattern files in census are KEEP LIVE. "7 root" consistent
  everywhere (ROOT_LIVE_DOCS=7, live_docs=7, no "8-root" text remains).

## Item 3 (outbound refs + tally evidence) — PASS
- Outbound references use sanctioned `check_relative_links.scan_file/resolve` (script:335-386), including
  definitions; 13 rows have `outbound_reference_count>0`. Spot-check: `phase6-docs-consolidation-plan.md`
  → `plans/phase-plan-r4.md` at line 300 — verified exact match (`[./phase-plan-r4.md](./phase-plan-r4.md)` at line 300).
- Verdict-tally evidence: independently recomputed `verdict-tally-s26.txt` → **302 distinct plans/*.md refs,
  302 in census, current 239 ARCHIVE + 63 KEEP LIVE** — matches `reference_impact_scope.repo_wide_evidence`
  exactly. Repo-wide audit explicitly PENDING (manifest: `reference_impact_scope.repo_wide_audit` = "PENDING
  before user signature.").

## Item 5 (drift_sha256 + timestamp + determinism) — PASS
- `drift_sha256` (script:521-542) hashes: every row's path+disposition+content_sha256+inbound+outbound ref
  data, `__CORPUS__` (root citation corpus contents), `__RULES__` (all classifier rule inputs: ROOT_LIVE_DOCS
  + APPROVED_LIVE_CONTROLS + PROTECTED_BAN + PROTECTED_GLOBS + DEFER_GLOBS + PLANNED_LIVE). Comprehensive.
- `--timestamp` help: "UTC capture timestamp (default: real capture time now_utc())" (script:276). Capture
  timestamp uses `now_utc()` (script:285) — real. Determinism: pure function of inputs; drift detector
  compares both `sorted_path_set_sha256` and `drift_sha256` against prior values (script:544-556).

## Item 4 (re-confirm items 1, 4, 6) — PASS
- **Boundary citations (item 1):** 2624 rows with "boundary-aware" rationale; substring-name pairs (1135
  found) do not produce false citations. PASS.
- **Detached exact-artifact binding (item 4):** no self-referential hash in manifest; `signature.binding=
  "detached"` with `sha256sum` command. Actual on-disk SHA-256 `fa41c4ce…` matches task-declared value.
  `signature.status=PENDING USER SIGN-OFF`. PASS.
- **Presign2 backup (item 6):** `/home/node/tmp/opencode/plans-backup-c3-s34-presign2/` — independent
  hash-compare: **6029/6029 0 mismatches, 0 missing**, 45 untracked all present and hash-identical.
  `git status --porcelain -- plans`: 46 lines all `??`; 0 non-untracked. `plans/archive/` unchanged
  (only CONSOLIDATION-SUMMARY.md). No moves.

## Minor note (non-blocking)
- Top-level `revision: 1` vs `signature.revision: 2` — cosmetic metadata inconsistency. The
  `signature.revision_note` explains the detached-binding change. Does not affect classification,
  binding, or move safety; refresh before signature will reconcile.

## Final census refresh
Final census refresh + re-approval of the exact refreshed artifact (detached `sha256sum` + `drift_sha256`)
remains required before user signature, per `census_refresh` block and `signature.revision_note`.

All fix2 items 2, 3, 5 resolved; items 1, 4, 6 re-confirmed pass. No moves authorized in this review.
