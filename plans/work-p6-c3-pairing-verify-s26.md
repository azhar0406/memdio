# P6 C3 Pairing-Verify (s26)

**Task:** Verify `plans/work-p6-c3-archive-pairing-audit-fix-s24.md` (s24) and
`plans/work-p6-c3-move-checklist-s25.md` (s25) against live files. Write this report only.

**Mode:** Read-only verification. No source, plan, decision or evidence file was edited, moved,
renamed or deleted. No Git metadata was changed (no `git mv`, `git add`, `git commit`, `reset`
or reset of index/working tree). No benchmark was run. All live figures below are point-in-time
captures of the shared worktree as observed during this session; they authorize no move and are
not a baseline.

- **Live capture:** `2026-12-17T~12:00Z`, branch `phase5-parity`, full HEAD
  `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.
- **Tools:** `git rev-parse`, `git ls-files -z` (tracked / untracked / ignored), `plans/iterdir`
  for top-level regular `.md`, `find plans -maxdepth 1 -type f -name '*.md'`,
  `python3 scripts/check_relative_links.py --strict`, and direct import of that module to count
  inbound link targets (matching s24's `check_relative_links.check_root` method).

---

## 1. s24 — Pairing-audit fix — VERIFIED accurate for its stated capture

### 1.1 HEAD and LIVE_SET
- Claimed HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` — **reproduced exactly** (`git rev-parse HEAD`).
- LIVE_SET of 12 basenames (`phase-plan.md`, `phase-plan-r5.md`, `phase6-execution-plan.md`,
  `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`, `phase6-dryrun-path-audit.md`,
  `phase6-readiness-s23.md`, `phase6-c2-rulings-brief.md`, `phase6-c3-prep-s23.md`,
  `stale-claims-inventory.md`, `stale-claims-recheck.md`, `readme-link-check-20261212.md`) —
  **reproduced exactly** and all 12 still exist at their paths.

### 1.2 Census (exact-prefix pairing via `scope_stats` logic)
s24's figures (scope 941 / tracked 889 / untracked 52 / ignored 0; 366 reviews / 132 paired /
234 orphan; 432 works / 300 orphan; 0 collisions; SHA `22990f43…254a71`) describe its
`2026-12-17T11:45:57Z` capture. Reproducing the identical method on the **current** worktree:

| Measure | s24 (11:45:57Z) | Live now (this session) |
|---|---:|---:|
| Scope files | 941 | **971** |
| Tracked / untracked / ignored / unexplained | 889 / 52 / 0 / 0 | **889 / 82 / 0 / 0** |
| `review-*.md` | 366 | 372 |
| Exact paired reviews | 132 | **132** |
| Orphan reviews | 234 | 240 |
| `work-*.md` | 432 | 453 |
| Orphan works | 300 | 321 |
| Collisions vs `plans/archive/` | 0 | **0** |
| SHA-256 of sorted scope basenames | `22990f43…254a71` | `37d4d97f…a088c` |

Interpretation: **tracked count is unchanged (889) and the pairing structure is intact** (paired
stays 132; 132+240=372 reviews, 132+321=453 works — reconciliation holds; still 0 collisions). The
scope grew by +30 files (all untracked, matching `git status` showing many new untracked
`plans/*.md`) because the shared worktree drifted after s24's 11:45:57Z capture. s24 **explicitly
labels its figures time-bounded and warns the worktree may drift**, so this is consistent with its
own caveat rather than an error in s24. The exact SHA `22990f43…` cannot be re-derived here (the
set changed), but the method reproduces a valid SHA for the current set, so the method is sound.
s24's internal arithmetic (132+234=366; 132+300=432) is correct.

The review report's independent earlier run (11:34:36Z, 895 files, 132 pairs, 224/266 orphans)
is correctly attributed to that earlier capture; s24's "scope grew by 46" (895→941) is arithmetically
correct. It is a historical note, not a current claim.

### 1.3 Nine historical leads — VERIFIED exact
All nine leads exist at `plans/`. Replicating s24's inbound-reference method
(`check_root` findings whose parsed `target` contains the lead's exact basename, all statuses):

| Historical lead | s24 claim | Reproduced live |
|---|---:|---:|
| `e6-acceptance-checklist.md` | 4 | **4** |
| `e6-verify-completion.md` | 0 | **0** |
| `phase3-abi3-decision.md` | 0 | **0** |
| `phase3-linux-targets.md` | 4 | **4** |
| `phase3-wheel-matrix.md` | 36 | **36** |
| `phase4-orchestration-spec.md` | 0 | **0** |
| `phase4-runbook-mac.md` | 24 | **24** |
| `release-cut-workflow.md` | 4 | **4** |
| `review-phase3-ci-matrix-analysis-20261212.md` | 0 | **0** |

**All 9 counts match exactly.** All s24 Section 3 protected-control files
(`phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`, `phase6-user-gated-items.md`,
`phase6-c2-rulings-brief.md`, `phase6-c3-execution-plan-draft-s24.md`) exist. s24's BLOCKED
disposition and C7 hold on `release-cut-workflow.md` are stated conclusions, not live-file claims.

**s24 verdict: ACCURATE** for its captured state. The only live delta is untracked-scope drift
(+30 files, tracked/pairing/collisions unchanged), which s24 pre-discloses.

---

## 2. s25 — Condensed move checklist — MULTIPLE DEFECTS vs live

### 2.1 Step 1 move-list count — NOT reproducible (stale)
Claim: `find … | wc -l` = **375** entries.
Live: the identical `find plans -maxdepth 1 -type f -name '*.md' …` (with s25's own 12-name
exclusions) yields **971** entries. The 375 was the count when s25 was drafted (`Source: …-s23.md
2026-12-16`); the tree has since grown to 971 non-live top-level `.md` files. 375 is **not
reproducible** now. (Neither 372 review- nor 453 work- counts equal 375 either, so 375 is not a
review/work subset — it is a stale total.)

### 2.2 Step 4 legacy-archive verification — factually wrong
Claim: `ls docs/history/legacy-plans/` "expect exactly 4 files", and
`git status --short docs/` "expect 4 renames (R) + ?? docs/README.md".
Live: **`docs/history/legacy-plans/` does not exist** (`ls` errors). The four legacy plans live
directly in `docs/history/`: `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`,
`progress-checklist.md`. The "4 renames" also belongs to a different (legacy-plans) context, not
the C3 `plans/` leaf-move. **Factual error / copied from the wrong archive task.**

### 2.3 Step 5 / §C link-checker baseline — grossly stale
Claim: `OK=132 WARN=0 FAIL=86, exit 2 (337 files scanned)`.
Live: `Scanned 2470 … files. OK=531 WARN=0 FAIL=359`, exit 2. The repo is ~30× larger than the
baseline s25 recorded. **Not reproducible.**

### 2.4 Internal contradiction — `phase6-user-gated-items.md`
s25's Step 1 `find` **does not exclude** `phase6-user-gated-items.md`, so its generated move-list
**includes it** (verified present in the list). But Section D states it "stays at root (user-facing
gating)", and s24 Section 3 lists it as a protected control. So s25's own move-list generator would
move a file that s25 says must stay. **Contradiction.** (s25's Step 2 LIVE-table also omits it while
excluding only 12 names — same 12 as s24.)

### 2.5 Step 3 "4 renames after moves" — inconsistent
Claim: post-move `git status --short plans/` shows "only 4 renames (R)". Moving ~971 (or its 375)
files would produce ~971 renames, not 4. This appears copied from the 4-file legacy-plans move
(see 2.2). **Inconsistent with the move-list size.**

### 2.6 Open Item — already resolved
Open item: typo `mepio-complete-plan.md` → `memdio-complete-plan.md`. Live: a `find -iname '*mepio*'`
returns **no** file, and the legacy plan is already stored under `docs/history/` as the correctly
spelled `memdio-complete-plan.md`. The item is **stale / already resolved**.

### 2.7 Consistency that holds
s25's 12-name LIVE_SET (Step 2 table) matches s24's LIVE_SET exactly. Its Step 6 commit is
"authorised only" (a gate, not a claim). Neither plan executed any move.

**s25 verdict: DEFECTIVE** — Step 1 count (375 vs 971), Step 4 legacy-archive path (`legacy-plans/`
absent), Step 5/§C link baseline (337 files/132 ok vs 2470/531), and the
`phase6-user-gated-items.md` move-vs-stay contradiction are all wrong or stale vs live.

---

## 3. Bottom line
- **s24** pairing audit: **verified** — HEAD, LIVE_SET, census method, pair reconciliation,
  0 collisions, and all 9 historical-lead reference counts reproduce correctly; only untracked-scope
  drift (pre-disclosed) differs.
- **s25** move checklist: **fails verification** — move-list count, legacy-archive path, link
  baseline, and a `phase6-user-gated-items.md` contradiction do not match live files.
- Both plans agree on the 12-name LIVE_SET; neither executed any move.
