# WORK (fix) — Phase 6 C3 recount (session 24)

**Task:** address every required change in `plans/review-p6-c3-recount-s24.md` (CHANGES_REQUESTED) against `plans/work-p6-c3-recount-s24.md`.
**Scope:** read-only census and classification. No moves, no source edits, no Git-mutating commands, no benchmarks.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.

## 0. What was wrong with the prior report

`plans/work-p6-c3-recount-s24.md` claimed 303 leaf files / 291 candidates / 12 live / 110 untracked / 0 collisions as "fresh", but stated they came from an earlier drift-note snapshot (2026-12-17T04:3xZ). They are **historical figures**, not a live census, and the candidate classification was never defined or substantiated. They are superseded by §1 below.

---

## 1. Live census (actually run, read-only)

**Exact commands (run from `/home/node/work/memdio`):**

```bash
find plans -maxdepth 1 -type f -name '*.md' -print | LC_ALL=C sort     # leaves
git ls-files --others --exclude-standard -- plans/*.md                  # untracked among leaves
git ls-files -- plans/*.md                                              # tracked among leaves
ls plans/archive                                                       # destination entries
```

**Counts at 2026-12-17T07:45–07:46Z** (two consecutive runs drifted from 427 to 429 as other agents wrote files; each figure below is one timestamped run, and the drift itself is the point):

| Measure | Value | Note |
|---|---:|---|
| Top-level `plans/*.md` (all leaves) | **427** (07:45Z) / **429** (07:46Z) | census only at that instant |
| Tracked among all leaves | 189 | |
| **Untracked among all leaves** | **238** (07:45Z) / **240** (07:46Z) | this is the "untracked" figure that matters |
| Untracked among the old-filter candidate subset | 240 (07:46Z) | **same set** as all-leaves untracked, because every old-filter exclusion is tracked |
| Flat `plans/archive/` entries | 1 (`CONSOLIDATION-SUMMARY.md`) | |
| Destination name collisions among all leaves | **0** | no leaf basename equals an archive entry |
| Collisions among the old-filter candidate subset | 0 | |
| Modified today (mtime ≥ 2026-12-17) | 213 | churn source |

**Historical figures, now marked:** 303 leaves / 291 candidates / 12 live / 110 untracked / 0 collisions (prior report) are **HISTORICAL, not fresh**. The review's own census (416 / 227 / 0 collisions, 404 candidates) is likewise historical at review time. Counts drift continuously; re-run before any decision.

**Path lists:** not pasted here (they change by the minute). Regenerate with the command above. For content, `phase5-results/source-snapshot-s24/` (identity digest `07a76158…15a55`, captured 2026-12-17T04:34Z) preserves the `plans/**` contents of that instant; the snapshot's `tree/plans/` holds 329 top-level Markdown files, i.e. the census has grown by ~100 files since 04:34Z.

**Composition at 07:45Z** (prefix groups; untracked count per group):

| Group | Total | Untracked |
|---|---:|---:|
| `review-*` | 189 | 90 |
| `work-*` | 110 | 110 |
| `phase6-*` | 46 | 36 |
| `phase5-*` | 28 | 4 |
| other (`e6-*`, `phase-plan*`, `stale-claims*`, misc.) | 56 | ~0 |

---

## 2. Classification definition (not the old filename filter)

`plans/phase6-c3-prep-fix-s24.md:8–30,53–62` requires per-file disposition with an owner and rationale, and explicitly preserves the active control chain. The old `find … ! -name` filter is **not** move authorization. Applied to the live tree it yields **419–421 candidates** (421 at 07:46Z) and excludes only 7 patterns:

| Old-filter exclusion | Present | Tracked |
|---|---:|---|
| `phase6-execution-plan.md` | 1 | yes |
| `phase6-docs-consolidation-plan.md` | 1 | yes |
| `phase6-ops-docs.md` | 1 | yes |
| `stale-claims-*.md` | 2 | yes |
| `readme-link-check-*.md` | 1 | yes |
| `phase-plan.md` | 1 | yes |
| `phase-plan-r5.md` | 1 | yes |

That filter **incorrectly makes `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md` and `phase6-user-gated-items.md` candidates** (all three are tracked control documents that the C3 prep says to keep live). It also makes every tracked `review-*`/`work-*`/`phase5-*` file a candidate, which the prep does not authorize.

**Disposition vocabulary** (per prep §2.1): `KEEP LIVE`, `ARCHIVE CANDIDATE`, `DEFER/USER-GATED` (held).

| Disposition | Basis | State |
|---|---|---|
| `KEEP LIVE` | active control chain and live inputs: `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md` (all tracked), `phase6-c2-rulings-brief.md` (untracked), current Phase 6 execution/ops/dry-run/readiness/C3–C6 prep records, `phase-plan*.md`, `plans/README.md` (absent; to create) | verified present (except `plans/README.md`) |
| `DEFER/USER-GATED` | Q2/Q5 evidence and rulings (`memdio-issues.md` at root exists; `plans/memdio-issues.md` does not), open Phase 5 exit-gate evidence (`phase5-*`), any file whose disposition is not yet reviewed | held |
| `ARCHIVE CANDIDATE` | a file individually reviewed and approved for a leaf move — **none is approved today**; the old-filter set is not approval | 0 approved |

Every unresolved file is **held** (`DEFER/USER-GATED`), not a candidate. No execution list is approved.

## 3. Collision check tied to the specific proposed set

Because the approved proposed set is **empty** (0 approved candidates), the collision check is trivially 0 for it. For the old-filter subset it is also 0 at 07:46Z (421 basenames vs 1 archive entry). Rule stays: a collision at execution time means **stop**; filenames may not be changed to resolve it.

## 4. Readiness

C3 is **NOT READY**. It needs a reviewed, per-file dispositioned list with an owner, then a collision recheck against exactly that list. This document provides only the live census and the classification rules; it authorizes no move.
