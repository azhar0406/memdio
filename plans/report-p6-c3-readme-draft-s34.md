# Report — Phase 6 C3 draft `plans/README.md` CHANGES_REQUESTED fix (s34, developer C)

**Task file (unchanged):** `plans/work-p6-c3-readme-draft-s34.md` (kept intact, not edited).
**This report (new path):** `plans/report-p6-c3-readme-draft-s34.md`.
**Deliverable edited:** `plans/README.md` only. Did **not** edit the manifest, script, source, or other
plans; did **not** move/rename/delete/stage/commit/push anything.

## Fixes (all review items)

### 1. DEFER semantics + signature/execution order
- `plans/README.md` legend now states DEFER/USER-GATED rows (active-phase tracking/verification, C7 release
  gating, other user gate, prep §5) stay **held for that separate resolution; signing this manifest alone
  never authorizes their move** (was "no move until the user signs"). This matches that only non-deferred
  files move and that `release-cut-workflow.md` does not move even after signature.
- Rewrote the signature workflow to the exact-artifact-safe order:
  **(1) refresh full census/reference data → (2) run gates + independent review → (3) user signs the exact
  final detached hash/revision → (4) execute only if the artifact and tree still match; any later change
  requires a refresh + renewed approval.** (Previously the order was sign → re-run census → execute, which
  invalidated exact-artifact approval.) README keeps its local no-move draft status.

### 2. Link-gate claim/baseline corrected
- Stopped claiming the overall live-doc gate passes. Distinguished **(a) README-local 0-FAIL check —
  PASSES** from **(b) overall live/archive `FAIL=0` gate — NOT established** under the draft (KEEP LIVE
  records carry unresolved FAILs, plus uncensused `.pytest-tmp`/`phase5-results` source failures).
- Corrected the future gate commands (were abbreviated) to full forms:
  `python3 scripts/c3_link_gate.py --mode strict` and
  `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json`
  (script pending; parallel dev B).

### 3. Stale metadata/report
- Removed hard-coded "revision 1", "6003 / 2765/3229/9" rows, and the "7595-file" baseline; the manifest
  is now described as a draft whose counts are a refreshable snapshot (manifest is actually 6,009 rows,
  `signature.revision=2` — deliberately not hard-coded).
- (Report below enumerates the nine DEFER rows correctly: 3 e6/release + 5 `phase6-c7-deferred-plan-fix*`
  + base `phase6-c7-deferred-plan-s24.md`.)

## Commands + results

```
$ python3 scripts/check_relative_links.py --root .
Scanned 7607 Markdown files, 986 relative link(s).
OK=594  WARN=0  FAIL=392   (exit=2)
$ grep 'plans/README.md' <checker-out> | grep -iE 'FAIL|WARN|->' | wc -l
0                       # README-local check: 0 FAIL/WARN → passes
```
Link-resolution (Python check of every `plans/README.md` link): all resolve; the only non-file targets are
the `plans/archive/` directory (expected). No-move check: `git status --porcelain -- plans` has no
tracked (`??`-excluding) entries; `plans/archive/` still holds only `CONSOLIDATION-SUMMARY.md`.

## DEFER rows (9 total) — three e6/release + five fix* + base
- e6/release: `plans/e6-acceptance-checklist.md`, `plans/e6-verify-completion.md`, `plans/release-cut-workflow.md`
- `phase6-c7-deferred-plan-fix*`: `-fix-s24`, `-fix-s27`, `-fix2-s24`, `-fix3-s24`, `-fix4-s24`
- base: `plans/phase6-c7-deferred-plan-s24.md`

## Acceptance (all pass)
- README-local link parser check: **0 FAIL** from `plans/README.md`.
- All links resolve.
- No-move: no tracked edit/move/delete under `plans/`; `plans/archive/` unchanged.
- No move authorized; approval of this draft does not approve the classifier/manifest, the overall link
  gate, user signature, or any move.
