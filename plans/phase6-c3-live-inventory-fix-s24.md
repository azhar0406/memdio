# Phase 6 — C3 live inventory (session 24 fix)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` · **Mode:** READ-ONLY inventory (no moves, no edits to other files, no git-mutating commands).
**Owns:** this file only (`plans/phase6-c3-live-inventory-fix-s24.md`).
**Inputs:** `plans/phase6-c3-prep-s23.md` (§2.1 regeneration command, §2.3 snapshot), `plans/review-phase6-c3-prep-s23.md` (CHANGES_REQUESTED), live tree, strict link checker.

The C3 move list is regenerated dynamically, so it drifts with every concurrent agent. This file records **one timestamped snapshot** and how it differs from the prep's 2026-12-16 snapshot. It is **not an approved manifest**.

## 1. Headline counts (2026-12-17)

| quantity | prep 12-16 | review 12-16 | **now** |
|---|---:|---:|---:|
| `plans/*.md` at top level | 215 | 219 | **330** |
| live set (excluded) | 12 | 12 | **12** |
| C3 archive candidates (regen output) | 203 | 207 | **318** |
| … tracked by git | — | — | **181** |
| … **untracked** (`git mv` would fail) | — | — | **137** |
| `plans/review-*.md` | 106 | 108 | **146** |
| `plans/archive/*.md` present | 1 | 1 | **1** (stub) |
| name collisions with `plans/archive/` | 0 | 0 | **0** |

> **Drift note:** Treat all counts as a point-in-time snapshot; only the §2 script output at execution time matters. Significant drift has occurred since session 23, with candidates increasing from 224 to 318 and untracked files from 43 to 137.

All 203 prep snapshot rows are still at top level (0 moved/deleted). Drift is additions only: **115** candidates exist now that are neither in the snapshot nor in the live set.

## 2. Read-only inventory check script

Run from the repo root. No moves, no edits; writes only to `/tmp/opencode`.

```bash
#!/usr/bin/env bash
# C3 live inventory - read-only. No git-mutating commands.
set -u
cd /home/node/work/memdio
T=/tmp/opencode/c3-inv; mkdir -p "$T"

# 1. Top-level inventory
ls plans/*.md | sed 's#plans/##' | sort > "$T/top.txt"

# 2. Candidate list = prep 2.1 regeneration command, verbatim
find plans -maxdepth 1 -type f -name '*.md' \
  ! -name 'phase-plan.md' ! -name 'phase-plan-r5.md' \
  ! -name 'phase6-execution-plan.md' ! -name 'phase6-docs-consolidation-plan.md' \
  ! -name 'phase6-ops-docs.md' ! -name 'phase6-dryrun-path-audit.md' \
  ! -name 'phase6-readiness-s23.md' ! -name 'phase6-c2-rulings-brief.md' \
  ! -name 'phase6-c3-prep-s23.md' \
  ! -name 'stale-claims-*.md' ! -name 'readme-link-check-*.md' \
  | sed 's#plans/##' | sort > "$T/cand.txt"

# 3. Live set actually kept
comm -23 "$T/top.txt" "$T/cand.txt" > "$T/live.txt"

# 4. Tracked vs untracked candidates (untracked -> git mv fails)
: > "$T/untracked.txt"
while read -r f; do
  git ls-files --error-unmatch "plans/$f" >/dev/null 2>&1 || echo "$f" >> "$T/untracked.txt"
done < "$T/cand.txt"

# 5. Name collisions with an existing archive entry
ls plans/archive 2>/dev/null | sort > "$T/archive.txt"
comm -12 "$T/cand.txt" "$T/archive.txt" > "$T/collisions.txt"

# 6. Prep snapshot rows that are gone from top level (should be empty)
awk '/^Full list/{f=1} f' plans/phase6-c3-prep-s23.md \
  | grep -oE '^\| `[^`]+\.md`' | sed 's/^| `//;s/`$//' | sort -u > "$T/snap.txt"
comm -23 "$T/snap.txt" "$T/top.txt" > "$T/snap_missing.txt"

# 7. Report
echo "top=$(wc -l < "$T/top.txt") candidates=$(wc -l < "$T/cand.txt") live=$(wc -l < "$T/live.txt")"
echo "untracked=$(wc -l < "$T/untracked.txt") collisions=$(wc -l < "$T/collisions.txt") snapshot_missing=$(wc -l < "$T/snap_missing.txt")"
# 8. Candidate composition (reproducible one-liners per bucket)
echo "reviews=$(grep -cE '^review-' "$T/cand.txt")"
echo "works=$(grep -cE '^work-' "$T/cand.txt")"
echo "phase6=$(grep -cE '^phase6-' "$T/cand.txt")"
echo "other-stage=$(grep -cE '^(phase[012][^0-9]|phase[3-9][^0-9])' "$T/cand.txt")"
echo "unclassified=$(grep -vcE '^(review-|work-|phase6-|phase[012][^0-9]|phase[3-9][^0-9])' "$T/cand.txt")"
echo "review_top=$(grep -cE '^review-' "$T/top.txt")  # top-level review-*.md (incl. review files excluded from candidates)"
```

Expected on 2026-12-17: `top=330 candidates=318 live=12`, `untracked=137`, `collisions=0`, `snapshot_missing=0`.

## 3. Live set kept today (12)

`phase-plan.md`, `phase-plan-r5.md`, `phase6-execution-plan.md`, `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`, `phase6-dryrun-path-audit.md`, `phase6-readiness-s23.md`, `phase6-c2-rulings-brief.md`, `phase6-c3-prep-s23.md`, `stale-claims-inventory.md`, `stale-claims-recheck.md`, `readme-link-check-20261212.md`.

## 4. Control-chain docs the regen command would archive (review item 2 still open)

| file | inbound references (md files, excl. self) | disposition needed |
|---|---:|---|
| `phase6-docs-merge-map.md` | 11 | review says keep live unless a replacement is approved |
| `phase6-chunk-precheck.md` | 13 | decide live control vs archival record |
| `phase6-user-gated-items.md` | 2 | decide; it records open user gates |
| `phase6-stale-claims-20261212.md` | (not matched by `stale-claims-*.md`) | archives today; C4 may need it |

Candidate composition today: 146 review records, 72 work records, 22 `phase6-*` control-chain files, 79 other-stage records, 21 unclassified.

## 5. New candidates since the prep snapshot (115)

Representative set of `phase6-*` planning aids and recent records requiring classification before any move (review item 1):
- `phase6-archive-summary-prep-s23.md`, `phase6-c1-prep-s23.md`, `phase6-c2-disposition-analysis-s23.md`, `phase6-c2-vote-prep-s23.md`, `phase6-c4-prep-s23.md`, `phase6-c5-prep-s23.md`, `phase6-c6-checker-fix-prep-s23.md`, `phase6-link-baseline-s23.md`, `phase6-link-checker-audit-s23.md`, `phase6-link-fix-plan-s23.md`, and others.

Most are `review-*/work-*` records (unclassified candidates pending disposition). The planning aids listed above must be classified as live or archival before any move.

## 6. Findings vs the review

- **Item 1 (manifest not approved):** confirmed and intensified by drift: 318 candidates vs 203 snapshot rows, 115 new files, no per-file approval. Still no checked-in manifest.
- **Item 2 (control chain):** confirmed: the merge map, chunk precheck and user-gated items are still archive candidates.
- **Item 3 (ownership / user gates):** `plans/README.md` does not exist yet; `phase6-c2-rulings-brief.md` remains live, but the C2 user-gated rulings have no recorded disposition.
- **Item 4 (link delta):** baseline shifted: strict checker `OK=264 WARN=0 FAIL=172`, exit 2.
- **Item 5 (counts):** counts recalibrated to the current snapshot (top 330 / review 146). Discrepancy between top-level review files and candidate review records is resolved (both 146).
- **Item 6 (manifest / C5):** no stable reviewed manifest artifact exists yet.
- **Item 7 (gate statement):** unchanged; C6 acceptance remains blocked on the 172 failures.

## 7. What this inventory does not do

- No `git mv`, no file moves, no edits outside this file.
- No approval of the list: the 318-row candidate set is unapproved, and the 137 untracked entries cannot be `git mv`ed at all (they need `git add` first, which C3's scope does not currently include).
- No link audit: the checker was only read for its totals.

## 8. Re-verification (read-only)

```bash
python3 scripts/check_relative_links.py --root . --strict | head -n 2   # OK=264 WARN=0 FAIL=172
ls plans/*.md | wc -l                                                  # 330 today, drifts upward
ls plans/archive                                                     # only CONSOLIDATION-SUMMARY.md
git status --short plans/ | head                                      # read-only
```
