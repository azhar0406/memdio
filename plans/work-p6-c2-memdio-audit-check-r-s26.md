# P6-C2-MEMDIO-AUDIT-CHECK-R-S26 — claims in `plans/phase6-c2-mem-dio-issues-ref-audit-s23.md`

**Capture cutoff: 2026-12-17 16:20:38Z.** Read-only run: only this report file written; no source/plan/evidence
edits, no git mutations, no benchmarks. All counts are instant-dependent.

## 1. Target identity and review state

| Property | Value |
|---|---|
| Path | `plans/phase6-c2-mem-dio-issues-ref-audit-s23.md` (note the `mem-dio` split in the filename; the audited file is `memdio-issues.md`) |
| Size / lines | 3,481 B / 61 L |
| mtime | 2026-12-17 **04:01:36Z** |
| Tracked / worktree | tracked, clean |
| Self-dating | `**Date:** 2026-12-17 · **Mode:** READ-ONLY audit` (:3); no HEAD or commit claimed |
| Review coverage | **UNREVIEWED** — no `review-*` file covers this audit (`review-phase6-c2-mem-dio-issues-ref-audit*` = 0 files). It is *cited* by `plans/review-p6-c2-q2-memdio-issues-recheck-s24.md` (08:14:30, APPROVED) at its L14–15, which merely re-reads the audit's own L10–11 numbers rather than re-measuring, and criticised by `plans/review-phase6-c2-q2-memdio-issues-options-s24.md` (07:59:31, CHANGES_REQUESTED) item 1 |
| Successors | Q2 moved on to `phase6-c2-q2-memdio-issues-options-s24 → -fix → -fix2 → -fix3` (fix3 APPROVED 08:54:40); no revision of this audit exists |

## 2. §1 Reference inventory — 14 of 15 per-file rows exact, 1 drifted

Re-ran `git grep -c memdio-issues -- <file>` per row. All 15 named files exist and are tracked.

| §1.1 Active docs | Doc | Live | §1.2 Historical | Doc | Live |
|---|---|---|---|---|---|
| `plans/phase6-execution-plan.md` | 7 | **7** ✓ | `plans/phase-plan-r3.md` | 2 | **2** ✓ |
| `plans/phase6-docs-consolidation-plan.md` | 5 | **5** ✓ | `plans/phase-plan-r4.md` | 1 | **1** ✓ |
| `plans/phase6-docs-merge-map.md` | 2 | **2** ✓ | `plans/phase-plan-r5.md` | 1 | **1** ✓ |
| `plans/phase6-chunk-precheck.md` | 3 | **3** ✓ | `plans/phase6-stale-claims-20261212.md` | 2 | **2** ✓ |
| `plans/phase6-consolidation-dryrun.md` | 3 | **3** ✓ | `plans/review-phase-plan-r4-staleness…` | 2 | **2** ✓ |
| **`status.md`** | **2** | **14** ✗ | `plans/review-phase6-chunk-precheck…` | 1 | **1** ✓ |
| *Subtotal* | 6 / 22 | **6 / 34** | `plans/review-phase6-consolidation…` | 2 | **2** ✓ |
| | | | `plans/review-r11-phase-plan-r3.md` | 1 | **1** ✓ |
| | | | `plans/review-r12-phase-plan-r4.md` | 1 | **1** ✓ |
| | | | *Subtotal* | 9 / 13 | **9 / 13** ✓ |

- §1.2 is **exact on all 9 rows** and its subtotal arithmetic (13) is right. The three rows written with `…`
  (`review-phase-plan-r4-staleness…`, `review-phase6-chunk-precheck…`, `review-phase6-consolidation…`) resolve
  uniquely to the `…-20261212.md` files — no ambiguity, all present.
- The only drift is `status.md` 2 → **14**: it is the append-only session ledger (now 423 KB, dirty ` M`,
  mtime 16:12:39Z vs the doc's 04:01:36Z). Capture-scoped-stale, not an error.
- **Internally consistent:** 6+9 = 15 files and 22+13 = 35 lines match the doc's own headline
  ("Total Unique Files: 15 / Total Line Matches: 35", :10–11) exactly.

## 3. The headline scope, however, is far narrower than the live tree

`Total Unique Files: 15 / Total Line Matches: 35` was true of the 15 files the audit chose to list, but it is not
a whole-tree figure. At cutoff:

| Scope | Files | Lines |
|---|---|---|
| Doc's listed set | 15 | 35 |
| `git grep -l/-n memdio-issues`, all tracked | **249** | **1,138** |
| …excluding `phase5-results` snapshot trees | **111** | **630** |
| Whole on-disk tree (`grep -rIn`, no exclusions) | **316** | **1,409** |

The audit never states which scope it measured, so its §1 title "Reference Inventory" over-promises: 15/35 is
roughly **2 %** of the current live occurrences. The APPROVED recheck did not correct this — it only confirmed
the doc's own numbers at L10–11.

## 4. §2 Findings — one inherited figure, one now-false size, one contradicted premise

| Claim | Live check | Verdict |
|---|---|---|
| "only file other than `GEMINI.md`/`README.md` with a pending disposition ruling (Q2)" | C2 has exactly Q1 (GEMINI), Q2 (memdio-issues), Q5 (README table) per `status.md:850` and the vote-prep docs | **VERIFIED** |
| "All active docs agree: **(A) keep at root** or **(B) move to `docs/history/`**" | `execution-plan:86,198`; `merge-map:48`; `consolidation-plan:36,151,250`; `chunk-precheck:12` — all word it the same way | **VERIFIED** |
| "**~75 references** to this file across the project" (:48, repeated at :58) | The 75 is *quoted from* `plans/phase6-execution-plan.md:72` (`memdio-issues` = **75**), a grep-derived 2026-12-12 figure; live is 630–1,409 lines. `review-phase6-c2-q2-memdio-issues-options-s24.md:8` already ruled the same figure "wrong and unreproducible" | **INHERITED / capture-scoped-stale** — and it is the very defect the successor chain was criticised for |
| "Verified present at root, **approximately 376 bytes**" (:49) | `git cat-file -s HEAD:memdio-issues.md` = **376** ✓ (and 376 at the audited-era commit `64fae9b`). **But the working copy is 680 B / 6 L**, dirty ` M`, mtime **16:03:02Z** | TRUE of the committed blob, **stale for the working tree** |
| "`review-phase6-consolidation…` … Size check (376 B)" | that review's L12: `memdio-issues.md` = 376 B \| `ls -lh` = 376B ✅ \| MATCH | **VERIFIED** (same 376 B era) |
| "`phase-plan-r3` … root `.md` counts (**11 live**)" | `plans/phase-plan-r3.md` contains "11 live" ×2; `review-r12-phase-plan-r4.md:65` "Root has 11 `.md` files; `memdio-issues.md` is untracked" | **VERIFIED** as a quotation; root is now 8 `.md` and `memdio-issues.md` **is tracked** (1 commit, `ad91c42`) |

**Premise contradicted by live data:** §3's recommendation rests on "the file is very small (376 B) and
*primarily lists historical issues*". At cutoff the working copy carries a **new same-day entry** —
`## 2026-12-17 (session 26)` reporting `memdio decode` CRC failures seen by multiple workers — plus the older
open `2026-12-11 (session 4)` CRC follow-up "flagged for a future store-integrity check". The audit mentions
**CRC 0 times** and never opens the file body (its whole §1 is a filename-level grep). A file that received a
live defect report 17 minutes before this capture is an active tracker, which is direct evidence for
**Option A (keep)** — the opposite of the doc's Option-B recommendation.

## 5. §3 Options executability

- **Option A (keep)** — no operation; nothing to verify.
- **Option B** `git mv memdio-issues.md docs/history/memdio-issues.md` — **executable**: `docs/history/` exists,
  the destination name is free, the source is tracked. Its stated cost ("updates to ~75 references") is the
  stale figure above; the honest cost is ~111 tracked files / 630 lines (excl. snapshots).
- **Option C** (merge into `backlog.md`/`decisions.md`) — both files present and tracked.
- "consistent with D-006 'move-not-delete'" ✓ `decisions.md:44` D-006 does say 9 superseded root artifacts were
  *moved, not deleted* — but D-006 is the 2026-12-11 root purge, not a ruling about this file.

## 6. Governance gap

`decisions.md` has 17 entries (D-001…D-017) and **none** records the C2 Q1/Q2/Q5 ruling, so the ruling the audit
is meant to inform is still unrecorded. The Q2 chain reached an APPROVED options doc (`-fix3`, 08:54:40) while
the underlying audit that supplied its inventory remains unreviewed and its two load-bearing numbers (15/35 and
~75) remain uncorrected in the file.

## 7. Verdict

Per-file inventory: **14/15 rows exact, 1 capture-drifted (`status.md`)**; §1.2 arithmetic exact; all cited files
exist. The document is precise where it lists and vague where it summarises: its two headline scopes
(15 files/35 lines and "~75 references") are not reproducible against today's tree (630–1,409 lines), the
376 B size is true only of the committed blob (working copy 680 B), and its Option-B premise ("primarily
historical") is refuted by a same-day CRC entry the audit never read. **Recommend the successor keep this audit
as historical evidence only, not as the inventory of record.**
