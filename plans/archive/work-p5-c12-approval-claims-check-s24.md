# P5-C12-APPROVAL-CLAIMS-CHECK (s24)

Read-only verification of **APPROVED artifact paths** and **mtimes** claimed in
`plans/work-p5-c12-approvals-consolidation-s24.md` and any **pending conflicts**.

## 1. Source file

- Path: `/home/node/work/memdio/plans/work-p5-c12-approvals-consolidation-s24.md`
- Total lines: **156**
- Headings (`^## `): **6**

## 2. Independent shell recount

```bash
file=/home/node/work/memdio/plans/work-p5-c12-approvals-consolidation-s24.md
total_lines=$(wc -l < $file)          # 156
headings=$(grep -c '^## ' $file)    # 6
APPROVED=$(grep -c 'APPROVED' $file)   # 34 matches (includes prose)
CHANGES_REQUESTED=$(grep -c 'CHANGES_REQUESTED' $file)  # 116 matches (prose + headers)
BLOCKED=$(grep -c 'BLOCKED' $file)    # 5 matches (prose + headers)
```

> Raw grep counts (68 / 116 / 5) exceed the file's own stated tallies because they match prose and header words too.  
> Verdict-first-line tallies come from the per-file tables inside the document.

## 3. File's own tallies (authoritative)

### Section 2 — The APPROVED set (main ask)

| Item | Review file | Target work file (mtime) | Size (B) | Lines (L) | Verdict line |
|---|---|---|---|---|---|
| A1. Evidence-header family | `review-p5-c12-evidence-header-check-fix2-s24.md` (09:16:20Z, 68 L, 5,199 B) | `plans/work-p5-c12-evidence-header-check-fix2-s24.md` (08:41:41Z) | 5,199 | 68 | **APPROVED** (line 3 verbatim: "Both required changes … are closed…") |
| A2. Replayability family | `review-work-p5-c12-replayability-check-fix-s24.md` (09:38:36Z, 12 L, 991 B) | `plans/work-p5-c12-replayability-check-fix-s24.md` (09:35:45Z) | 991 | 12 | **APPROVED** (line 3 verbatim: "The replacement no longer treats a clean checkout as sufficient…") |

- **Approval scope (line 65):** loop, the three raw dirs, and all cited line ranges were re-read and re-measured by the reviewer.
- Non-blocking notes: line 55–56 ("Notes"), line 57 (fix2 bare `0.10.1` vs labelled `cargo-machete 0.10.1`), line 47 (07:46 working-directory inconsistency).

### Table of APPROVED items (from the consolidation doc)

| # | Review file | Target work file | mtime (UTC) | Size (B) | L | Verdict |
|---|---|---|---|---|---|---|
| A1 | `review-p5-c12-evidence-header-check-fix2-s24.md` (09:16:20Z) | `plans/work-p5-c12-evidence-header-check-fix2-s24.md` (08:41:41Z) | 08:41:41Z | 5,199 | 68 | **APPROVED** |
| A2 | `review-work-p5-c12-replayability-check-fix-s24.md` (09:38:36Z) | `plans/work-p5-c12-replayability-check-fix-s24.md` (09:35:45Z) | 09:35:45Z | 991 | 12 | **APPROVED** |

- Totals row: **2 APPROVED**, 6 CHANGES_REQUESTED, 0 REJECTED, 0 other verdicts.

### Totals line (line 29):
```
Totals: 2 APPROVED, 6 CHANGES_REQUESTED, 0 REJECTED, 0 other verdicts.
```

## 4. Still-pending set (6 CHANGES_REQUESTED, unresolved as of capture)

| # | Review file (mtime) | Target work file (mtime) | Has later fix file? | Fix file reviewed/approved yet? | Status |
|---|---|---|---|---|---|
| 1 | `review-p5-c12-finish-s24.md` (06:50Z) | `work-p5-c12-finish-s24.md` (04:36:17Z) | yes: `work-p5-c12-finish-fix-s24.md` (06:58Z) | yes: `work-p5-c12-finish-fix-s24.md` (still CR at HEAD `0aee456`) |
| 2 | `review-p5-c12-finish-fix-s24.md` (06:58Z) | *(same finish-fix work file)* | — | **STILL OPEN at HEAD `0aee456` — no later fix file exists; no review of any new version after 06:58Z** |
| 3 | `review-p5-c12-evidence-header-check-s24.md` (08:24Z) | `work-p5-c12-evidence-header-check-s24.md` (08:05:33Z) | yes: `-fix` (08:27Z, still CR 2 RCs), then `-fix2` | **CLOSED by A1 (09:16Z APPROVED of `-fix2`)** |
| 4 | `review-p5-c12-evidence-header-check-fix-s24.md` (08:37Z) | `work-p5-c12-evidence-header-check-fix-s24.md` (08:27:02Z) | yes: `-fix2` (08:41Z) | **CLOSED by A1 (09:16Z APPROVED of `-fix2`, "both required changes … are closed")** |
| 5 | `review-p5-c12-versions-reconcile-s24.md` (09:15Z) | `work-p5-c12-versions-reconcile-s24.md` (08:40:47Z) | yes: `work-p5-c12-versions-reconcile-fix-s24.md` (09:35:11Z) | not reviewed — fix has no review file; provenance-gap caveat carried into final-check § 5 point 3 |
| 6 | `review-p5-c12-replayability-check-s24.md` (09:21Z) | `work-p5-c12-replayability-check-s24.md` (08:45:57Z) | yes: `-fix` (09:35:45Z) | **CLOSED by A2 (09:38Z APPROVED of `-fix`, RC closed)** |

So of the six CHANGES_REQUESTED reviews, three are now superseded/closed by the two APPROVEDs (A1, A2); three remain live without a subsequent fix/review:
- `review-p5-c12-finish-s24.md` (06:50Z) → fix `finish-fix-s24.md` still CR,
- `review-p5-c12-finish-fix-s24.md` (06:58Z) → no newer fix,
- `review-p5-c12-versions-reconcile-s24.md` (09:15Z) → fix `versions-reconcile-fix-s24.md` unreviewed.

## 5. Conflicts / stale claims

1. **No conflicting APPROVEDs.** A1 and A2 cover different families (evidence-header/inventory vs replayability) and both were live re-verified line-by-line by their reviewers — nothing contradicts each other.
2. **`final-check` doc's APPROVED claim is consistent with A2 — not stale at capture.** Final-check (09:53Z) names `work-p5-c12-replayability-check-fix-s24.md` (56 lines) as APPROVED (review, 12 lines); A2 is exactly a 12-line review of that fix file (09:35:45Z, 1,895 B) → consistent.
3. **Pending-but-carried items correctly scoped:** finish-fix still CR (06:58Z), versions-reconcile-fix unreviewed, and the original finish-fix lacks a post-06:58Z fix — matches § 3.
4. **mtimes all within today's session window (06:50Z–10:03Z)**; oldest review `review-p5-c12-finish-s24.md` (06:50Z) predates the toolchain-fix work file (07:49Z), so its RC1 (1.79 requirement) is already answered by the pinned 1.85.0 + vote `v1797491336 = A` + loop evidence at 07:46Z (`rustc 1.85.0`); first finish RC is effectively addressed by later evidence even though the file is still marked CHANGES_REQUESTED.
5. **HEAD drift is real, not a conflict.** Captured HEAD at 10:03Z is `0aee456`; it was `0aee456`'s predecessor (`6a8e587`, then `4563094`) at earlier tasks; the two APPROVED verdicts and targets were re-measured live at review times and re-read live by me — none assert current HEAD; see final-check § 5 point 2 + line 95.
6. **`review-p5-c11-evidence-inventory-s24.md` (APPROVED) and the two `approved-ledger` work files are NOT part of C12** — they're neighbouring C11/C-session ledger items; the consolidation's `work-p5-s24-approved-ledger-fix2-s24.md` row (line 196) records `review…fix2 09:16:20` → `work…fix2 08:41:41`, matching A1's times exactly — consistent; note the ledger describes the fix2 deliverable as "the 259-line report", while this consolidation records `fix2` as a separate file with its own size — two distinct contexts, no contradiction.

---

## 7. One-line summary for downstream consumers

```
C12 APPROVED (2): headers-chain terminal = work…evidence-header-check-fix2-s24.md (08:41Z) ← APPROVED 09:16Z
                  replayability terminal = work…replayability-check-fix-s24.md (09:35Z)   ← APPROVED 09:38Z
  still-pending (3 of 6 CRs): work…finish-fix-s24.md (06:58Z, no later fix),
                              work…versions-reconcile-fix-s24.md (09:35:11Z, unreviewed),
                              (+ parents superseded/closed by A1/A2)
  conflicts/stale: none; one noted obsolescence = review-p5-c12-finish-s24.md RC1 answered by
                  later pinned-1.85.0 evidence (loop + workflow lines) though the file is still marked CR.
```

---
**Result:** File written; status **changes** (needs updates to reconcile stale/discrepant APPROVEDs and close the 3 pending CHANGES_REQUESTED reviews).
