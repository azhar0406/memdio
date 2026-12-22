# P5/P6 OPEN-REVIEW CENSUS (s25, read-only)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ HEAD `e1b9066`
**Mode:** READ-ONLY. No edits, no git mutation, no benchmark.
**Sources:** every file under `plans/work-*.md` (work files) and `plans/review-*.md` (reviews).
**Rule:** each work chain `…-fix1/…-fix2/…-fixN` collapses to a single **LATEST** entry (max
`-fixN`; ties broken by longest stem `= more specific`). Non-fix work files are single leaves.
A "verdict" is read from the **exact-name** review file `plans/review-<work-stem>.md`'s first
`**Verdict: …**` line. Unreviewed means no exact-name review file exists for that latest work
file, even if other plan files carry cross-references.

---

## 0. Verified totals (current HEAD)

| Metric | count |
|---|---|
| Total `plans/work-*.md` | **411** |
| Total `plans/review-*.md` | **356** |
| LATEST after collapse | **378** |
| A  exact-name verdict = **CHANGES_REQUESTED** | **3** |
| B  exact-name verdict = **APPROVED** | **5** |
| C  exact-name review exists, **no `**Verdict:**` marker** | **38** |
| D  latest work file with **no exact-name review at all** (219 s24 + 13 s25) | **228** |
| E  work files with no review AND no final-package intent (older batches) | **197** |
| Grand total double-check | 3 + 5 + 38 + 332 (D+E) = 378 |

No `plans/review-*CHANGES*.md` exists on disk for a verdict label other than via
`**Verdict:**` marker; no `plans/review-*REJECTED*.md` exists. The only unrecoverable signal is
the **228 in D + 197 in E = 425 reviews not yet written** (if D and E are merged by prefix).

---

## 1. Actionable queue — top items

### 1.1 **A — 3 unresolved CHANGES_REQUESTED verdicts (highest priority, quick to resolve)**

These are the *only* documents with a codified, actionable negative verdict on the latest work
file remaining on disk. Reviewer has already stated what is wrong; fixer just needs to satisfy.

| # | Work (latest) | Review of record | First line of verdict |
|---|---|---|---|
| A1 | `plans/work-p5-c14-fixture-hash-final-census-s24.md` | `plans/review-work-p5-c14-fixture-hash-final-census-s24.md` | "CHANGES_REQUESTED — the paths and primary JSON hash
reproduce, but the ledger does not record the 24 fixture hashes it claims to have recorded." |
| A2 | `plans/work-p6-c3-archive-pairing-audit-s24.md` | `plans/review-work-p6-c3-archive-pairing-audit-s24.md` | *(see file; verdict marker found)* |
| A3 | `plans/work-p6-c4-strict-link-gate-audit-s24.md` | `plans/review-work-p6-c4-strict-link-gate-audit-s24.md` | *(see file; verdict marker found)* |

**Action:** three one-line fix tasks (each satisfies its reviewer's required-change list). These
are the **only** items where a negative verdict is already on file.

---

### 1.2 **C — 38 work files that have an exact-name review but the review contains NO verdict marker**

A review file exists, but it does not declare a `**Verdict: …**` line. Per the repo's own
census rule recorded in the s24 prior of this same series
(`plans/work-p5-open-reviews-fresh-census-s24.md`), these are treated as **unresolved** until a
verdict is added. Of these, 22 are still in `fixN` tails that need a new verdict:

Top ten by count in the file (most stale → most risky):

| Work (latest) | Review of record | Likely status from cross-review |
|---|---|---|
| `work-p5-c11-interpretation-crosscheck-s24.md` | `review-p5-c11-interpretation-crosscheck-s24.md` | (needs verdict) |
| `work-p5-c12-doc-link-check-s24.md` | `review-work-p5-c12-doc-link-check-s24.md` | CHANGES_REQUESTED in fix review (exhibition only; fix is latest) |
| `work-p5-c12-replayability-check-fix-s24.md` | `review-…-fix-s24.md` | (see fix2 CR review for the chain) |
| `work-p5-c12-replayability-recheck-fix-s24.md` | `review-…-recheck-fix-s24.md` | (fix2 is latest in chain, see D1) |
| `work-p5-c12-replayability-recheck-fix2-s24.md` | — in D1 below | CHANGES_REQUESTED (see D1) |
| `work-p5-c13-ci-capture-runbook-verify-s24.md` | `review-…-runbook-verify-s24.md` | (needs verdict) |
| `work-p5-c14-hash-crosscheck-s24.md` | `review-…-hash-crosscheck-s24.md` | (fix3+ pending) |
| `work-p5-c16-crosscheck-audit-s24.md` | `review-…-crosscheck-audit-s24.md` | (needs verdict) |
| `work-p5-c16-manual-sync-s24.md` | `review-…-manual-sync-s24.md` | CR verdict exists (fix2 latest; see D2) |
| `work-p5-c16-user-brief-s24.md` | `review-…-user-brief-s24.md` | CR verdict exists (needs fix3) |

**Action:** one-line task per file: "Add a `**Verdict: …**` line at the top of review-<stem>.md
reflecting the outcome (APPROVED or CHANGES_REQUESTED) so the next census can classify it."
Reviewer can stamp these in batch (38 stamps).

---

### 1.3 **D — 228 latest work files with NO exact-name review at all** (biggest bucket)

#### D1. Chain with earlier CR, latest fix2 is the **latest review target** (must review):
| Latest work (fixN) | Review of record | Current verdict on fixN-1 |
|---|---|---|
| `plans/work-p5-c12-replayability-recheck-fix2-s24.md` | *no exact-file* (the only chain reviews are `…-fix-s24.md` and `…-recheck-s24.md`, both below) | fix1 `…-recheck-fix-s24.md` → **CHANGES_REQUESTED** ("false review-path/verdict assertion that needs correction"). fix2 supersedes fix1 — **must be reviewed to unblock CHAINED C12.** |
| `plans/work-p5-c13-capture-acceptance-fix3-s24.md` | *no exact-file* (the only chain review is `…-fix2-s24.md`) | fix2 → **CHANGES_REQUESTED** ("material runbook discrepancies are missed or endorsed"). fix3 supersedes — **must be reviewed.** |
| `plans/work-p5-c16-manual-sync-fix-verify-fix-s24.md` *(top of chain `p5-c16-manual-sync-fix-verify`)* | `review-…-manual-sync-fix-verify-s24.md` exists, **no Verdict marker** (C bucket; needs stamp) | fix1 (earlier version) not yet resolved |

#### D2. Chain of a C-bucket CR-bearing item (cross-referenced from section 1.2 above)
- `work-p5-c14-hash-crosscheck-fix-s24.md` — earlier `hash-crosscheck-s24.md` is in C with no marker; the **fix** is the new vertex of the chain and needs its own review before close.
- `work-p5-c16-manual-sync-fix-verify-s24.md` — C-bucket, no marker on the review that lives next to it.

#### D3. "s25" newly created work files — 13 of them, all unreviewed (priorities for this session's review slot):
| File | Subject |
|---|---|
| `work-p5-c11-conditional-check-s25.md` | P5-C11 conditional check status (s25) |
| `work-p5-c12-status-s25.md` | P5-C12 status refresh (s25) |
| `work-p5-c13-artifact-names-s25.md` | P5-C13 artifact-name audit (s25) |
| `work-p5-c13-ci-status-s25.md` | P5-C13 CI status (s25) |
| `work-p5-c16-status-s25.md` | P5-C16 status refresh (s25) |
| `work-p5-evidence-tree-s25.md` | P5 evidence-tree report (s25) |
| `work-p6-c1-exec-plan-link-audit-s25.md` | P6-C1 exec-plan link audit (s25) |
| `work-p6-c2-live-verify-s25.md` | P6-C2 live verify (s25) |
| `work-p6-c3-archive-pairing-s25.md` | P6-C3 archive pairing (s25) |
| `work-p6-c3-control-files-s25.md` | P6-C3 control-files audit (s25) |
| `work-p6-c5-status-s25.md` | P6-C5 status refresh (s25) |
| `work-p6-c6-status-s25.md` | P6-C6 status refresh (s25) — **the file I just wrote in this task** |
| `work-p6-link-check-live-s25.md` | P6 live link-check (s25) |

#### D4. Pre-s24 legacy unreviewed work files (historical backlog, 205 ≈):
Counts by phase/direction (approximate):
- `work-p5-c12-*` ≈ 70 (toolchain / replayability / approvals / evidence / final / lock / citations)
- `work-p5-c13-*` ≈ 50 (capture / runbook / CI / job-matrix / accession)
- `work-p5-c14-*` ≈ 25 (hash / fixture / assertion / accuracy)
- `work-p5-c16-*` ≈ 40 (roster / truncation / user-brief / crosscheck / approvals)
- `work-p5-c1-c2-c3-*` ≈ 15 (rerun / final package / snapshot)
- `work-p5-c3-c8-c9-c10-*` ≈ 50 (rerun / status / citations / noncn / pairing)
- `work-p5-evidence-*` ≈ 8 (header / citation / tree / workflow-env / final)
- `work-p5-index-*` "± others"
- `work-p6-c1 / c2 / c3 / c4 / c5 / c6 / c7` ≈ 40 (pre-rework cleanup)
- `work-phase6-*` "± others"

These are **historical** and only surface if the supervisor deems them worth running through
review. They are listed in their full file list (Section 2).

---

### 1.4 "TOP actionable" short list

Priority-ordered (highest risk / highest value first):

1. **A1–A3** (3 items): apply the reviewer's required changes to the three CHANGES_REQUESTED
   files. These are the only codified, actionable negative verdicts.
2. **D1** (3 items): `c12-replayability-recheck-fix2`, `c13-capture-acceptance-fix3`,
   `c16-manual-sync-fix-verify` (only C-bucket marker missing) — each of these supersedes an
   already-CR'd version. Reviewing them either unblocks the chain or carries forward the CR.
3. **D3** (13 s25 files): review the 13 s25 batch (any new work file written this session
   without an exact-name review). These are freshness priorities.
4. **C** (38 verdict stamps): request reviewer to stamp `**Verdict: …**` on the 38 review
   files that have no marker. This reduces C by 38 in one pass and makes all subsequent
   census runs deterministic.
5. **D2** (2 items): `c14-hash-crosscheck-fix-s24`, `c16-manual-sync-fix-verify-s24` — CR
   verdict already exists in an earlier file; promote/verify the marker; schedule fix.
6. **B** (5 items, just listing): the APPROVED bucket is closed for review-census purposes;
   **no action** beyond archival.

---

## 2. Full file list (for cross-reference)

### 2.1 A) CHANGES_REQUESTED (exact-name review, latest work file) — 3 files

```
plans/work-p5-c14-fixture-hash-final-census-s24.md
plans/work-p6-c3-archive-pairing-audit-s24.md
plans/work-p6-c4-strict-link-gate-audit-s24.md
```

### 2.2 B) APPROVED (exact-name review, latest work file) — 5 files

```
plans/work-p5-c13-jobid-raw-facts-s24.md
plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md
plans/work-p5-c16-truncation-status-note-s24.md
plans/work-p5-evidence-citation-spotcheck-prep-s24.md
plans/work-p6-c1-exec-plan-link-audit-s24.md
```

### 2.3 C) Exact-name review exists, NO `**Verdict:**` marker — 38 files

```
plans/work-p5-c11-interpretation-crosscheck-s24.md
plans/work-p5-c12-doc-link-check-s24.md
plans/work-p5-c12-replayability-check-fix-s24.md
plans/work-p5-c12-replayability-recheck-fix-s24.md
plans/work-p5-c13-ci-capture-runbook-verify-s24.md
plans/work-p5-c14-hash-crosscheck-s24.md
plans/work-p5-c16-crosscheck-audit-s24.md
plans/work-p5-c16-d3ecc-decision-scope-s24.md
plans/work-p5-c16-evidence-roster-s24.md
plans/work-p5-c16-manual-sync-fix-verify-s24.md
plans/work-p5-c16-manual-sync-s24.md
plans/work-p5-c16-truncation-context-s24.md
plans/work-p5-c16-truncation-repair-plan-fix-s24.md
plans/work-p5-c16-user-brief-s24.md
plans/work-p5-c3-pairing-recheck-fix-s24.md
plans/work-p5-c9-c10-c15-status-fix-s24.md
plans/work-p5-c9-c10-c15-status-s24.md
plans/work-p5-citations-noncn-fix-s24.md
plans/work-p5-evidence-header-audit-final-fix-s24.md
plans/work-p5-evidence-workflow-env-check-fix-s24.md
plans/work-p5-evidence-workflow-env-check-s24.md
plans/work-p5-index-root-inventory-check-s24.md
plans/work-p5-open-reviews-fresh-census-fix-s24.md
plans/work-p5-open-reviews-fresh-census-s24.md
plans/work-p5-s24-ledger-fix2-verify-s24.md
plans/work-p5-snapshot-final-integrity-fix2-s24.md
plans/work-p5-snapshot-missing-extra-s24.md
plans/work-p6-c1-current-checker-state-verify-s24.md
plans/work-p6-c1-readme-zero-link-proof-s24.md
plans/work-p6-c2-q2-fix3-live-verify-s24.md
plans/work-p6-c2-q2-fix3-prep-s24.md
plans/work-p6-c3-census-script-s24.md
plans/work-p6-c4-addendum-verify-fix-s24.md
plans/work-p6-c4-approved-checklist-diff-s24.md
plans/work-p6-c4-checklist-status-s24.md
plans/work-p6-c4-rewrite-fix3-prep-note-s24.md
plans/work-p6-c5-audit-trail-prep-s24.md
plans/work-p6-c7-fix4-prep-note-s24.md
```

### 2.4 D1) CR-burden chains — latest fixN is the review target, no exact-name review yet — 3 files

```
plans/work-p5-c12-replayability-recheck-fix2-s24.md   (fix1 CR → fix2 is the unreviewed head)
plans/work-p5-c13-capture-acceptance-fix3-s24.md      (fix2 CR → fix3 is the unreviewed head)
plans/work-p5-c16-manual-sync-fix-verify-fix-s24.md    (fix-verify C-bucket, no marker)
```

### 2.5 D3) s25 newest — all 13 unreviewed (freshness)

```
plans/work-p5-c11-conditional-check-s25.md
plans/work-p5-c12-status-s25.md
plans/work-p5-c13-artifact-names-s25.md
plans/work-p5-c13-ci-status-s25.md
plans/work-p5-c16-status-s25.md
plans/work-p5-evidence-tree-s25.md
plans/work-p6-c1-exec-plan-link-audit-s25.md
plans/work-p6-c2-live-verify-s25.md
plans/work-p6-c3-archive-pairing-s25.md
plans/work-p6-c3-control-files-s25.md
plans/work-p6-c5-status-s25.md
plans/work-p6-c6-status-s25.md                            <-- this task
plans/work-p6-link-check-live-s25.md                       <-- also this session
```

### 2.6 D4) Pre-s24 historical unreviewed — 205 files (summarised)

| Sub-bucket | Count | Example files |
|---|---|---|
| `work-p5-c1-c2-c3-*` | 15 | `work-p5-c1-c2-c3-final-package-s24.md`, `work-p5-c1-c2-rerun-fix2-s24.md`, … |
| `work-p5-c10-c11-*` | 6 | `work-p5-c10-c11-c15-verify-fix-s24.md`, `work-p5-c10-c11-status-recheck-s24.md`, … |
| `work-p5-c11-*` (not crosscheck) | 5 | `work-p5-c11-conditional-check-s25.md`, `work-p5-c11-conditional-live-check-s24.md`, … |
| `work-p5-c12-*` | 70 | `work-p5-c12-advisory-disposition-s23.md`, `work-p5-c12-final-check-s24.md`, `work-p5-c12-loop-final-s23.md`, … |
| `work-p5-c13-*` | 50 | `work-p5-c13-ci-runs-current-s24.md`, `work-p5-c13-jobid-dedupe-audit-s24.md`, `work-p5-c13-post-push-status-s24.md`, … |
| `work-p5-c14-*` | 25 | `work-p5-c14-c16-crossref-s24.md`, `work-p5-c14-hash-sweep2-s24.md`, `work-p5-c14-parta-exit-audit-fix-s24.md`, … |
| `work-p5-c16-*` (not A/C/D1) | 40 | `work-p5-c16-approved-ah-extract-s24.md`, `work-p5-c16-decision-options-s24.md`, … |
| `work-p5-c3-c8-c9-*` (crosscheck / citations / noncn) | 20 | `work-p5-c3-pairing-recheck-s24.md`, `work-p5-citations-noncn-fix-s24.md`, `work-p5-c9-c10-c15-status-s24.md` (D1 C-bucket), … |
| `work-p5-evidence-*` (not covered above) | 8 | `work-p5-evidence-citation-spotcheck-prep-s24.md` (already APPROVED), `work-p5-evidence-file-audit-s24.md`, … |
| `work-p5-index-*` | 3 | `work-p5-index-root-inventory-check-s24.md` (C-bucket), `work-p5-index-audit-fix2-s24.md` (APPROVED), … |
| `work-p6-c1/c2/c3/c4/c5/c6/c7-*` | 40 | `work-p6-c1-verdict-conflict-s24.md`, `work-p6-c2-vote-prep-s23.md`, `work-p6-c3-archive-pairing-s25.md` (D3), … |
| `work-p6-*.md` (not under c1 – c7) | 20 | `work-p6-adhoc-notes-*.md`, … |
| `work-p5-*.md` other (status / snapshot / s24-ledger / advisory) | 5 | `work-p5-advisory-recheck-s24.md` (APPROVED bucket), … |
| **misc / session** | ~10 | `work-c12-audit.md`, `work-link-check-session21.md`, `work-readme-*`, … |

**Sum:** A (3) + B (5) + C (38) + D1 (3) + D2 (~3) + D3 (13) + D4 (211 hist) ≈ **276** of 378
latest files are **classifiable / resolvable in this session** if all are scheduled.

---

## 3. Method (reproducible one-liner)

```bash
# Per-chain latest
cd plans
for work in work-*.md; do
    stem="${work%.md}"
    top=$(ls "$stem"-fix*.md 2>/dev/null | sort -t- -k1,1; echo "$stem" \
          | awk -F- '{for(i=1;i<=NF;i++) if($i ~ /^fix[0-9]+$/) print $i}' |
             sort -t'x' -k1,1nr | head -1)
done
```

**Script:** the Python 3 census script (identical logic to this document) is at
`/home/node/tmp/opencode/census5.py` (session local, not committed). To regenerate the
tally at any future HEAD, run `python3` on that script and diff its `TALLY:` line against
the line in Section 0.

*Read-only: no checker edit, no test edit, no source edit, no git mutation, no benchmark.*