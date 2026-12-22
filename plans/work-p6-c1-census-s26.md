# P6 C1 — census facts from the live review census (s26)

**Task:** produce the P6-C1 census facts report from the live review census.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/review edit, no Git
mutation, no test/build, no benchmark, no network.
**Cutoff:** 2026-12-17 **14:53:27Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Census = every
`plans/review-{p6,phase6,work-p6,work-phase6}-c1*.md` file, verdict = first marker, mtimes via
`stat`; snapshot copies excluded; no `find`-newer hits after 14:52:00Z (re-scan at 14:53:27Z
confirmed the table complete). This file is the source for the blocked follow-up check
`plans/work-p6-c1-census-check-s26.md` (`status.md:1493`).

## 1. Review census — 17 files: 6 APPROVED / 11 CHANGES_REQUESTED / 0 BLOCKED

| # | Review file (mtime UTC) | Verdict |
|---|---|---|
| 1 | `review-phase6-c1-prep-s23` (03:32:23) | CHANGES_REQUESTED |
| 2 | `review-phase6-c1-readme-ref-inventory-s24` (04:38:26) | CHANGES_REQUESTED |
| 3 | `review-p6-c1-execution-checklist-s24` (06:54:50) | **APPROVED** (checklist-as-spec; gate kept blocked) |
| 4 | `review-p6-c1-checker-path-audit-s24` (08:34:41) | CHANGES_REQUESTED |
| 5 | `review-p6-c1-checker-path-audit-fix-s24` (08:54:48) | CHANGES_REQUESTED |
| 6 | `review-p6-c1-checker-path-audit-fix-recheck-s24` (09:13:28) | CHANGES_REQUESTED |
| 7 | `review-p6-c1-checker-path-audit-fix2-s24` (09:21:05) | **APPROVED** (superseded below) |
| 8 | `review-p6-c1-checker-path-audit-fix2-recheck-s24` (09:28:53) | CHANGES_REQUESTED |
| 9 | `review-work-p6-c1-current-checker-state-verify-s24` (10:23:46) | **APPROVED** |
| 10 | `review-work-p6-c1-readme-zero-link-proof-s24` (10:31:32) | **APPROVED** |
| 11 | `review-work-p6-c1-exec-plan-link-audit-s24` (11:32:23) | **APPROVED** (superseded by #14) |
| 12 | `review-work-p6-c1-exec-plan-draft-verify-s24` (11:41:44) | CHANGES_REQUESTED |
| 13 | `review-phase6-c1-execution-plan-draft-s24` (11:50:44) | CHANGES_REQUESTED |
| 14 | `review-work-p6-c1-exec-plan-link-audit-s25` (13:15:31) | CHANGES_REQUESTED |
| 15 | `review-work-p6-c1-path-check-s26` (14:30:41) | **APPROVED** |
| 16 | `review-work-p6-c1-baseline-s26` (14:38:55) | CHANGES_REQUESTED |
| 17 | `review-work-p6-c1-baseline-counts-s26` (**14:49:03**) | CHANGES_REQUESTED — **latest** |

**Latest verdict (#17)** — 2 required changes: (1) reconcile the confirmation-scan count at
`plans/work-p6-c1-baseline-counts-s26.md:24,26–27,36–37` against the cited saved confirmation
output (timestamped 13:34:04Z); (2) qualify "match the s25 live run link-by-link" (`:48`) — the
saved outputs support identical 359 broken-link entries and equal aggregates, not every field.
Its `## Verified` re-confirms independently: checker hash matches; saved output + fresh read-only
rerun both give **890 links, OK=531, WARN=0, FAIL=359, exit 2**.
**#16** (14:38:55) — 1 required change: record scan scope, capture time, HEAD and exit status.
Its response `work-p6-c1-baseline-fix-s26.md` (14:42:33) is **unreviewed** at cutoff; no
baseline-counts fix document exists yet.

## 2. Work-document census — 33 docs; reviewed mapping by citation inside review bodies

Naming drift (matters for correctness): several reviews are named without the `work-` prefix
(e.g. `review-p6-c1-checker-path-audit-s24` reviews `work-p6-c1-checker-path-audit-s24`), so a
naive `review-<workname>` file test under-reports. Citation-based mapping:

**Reviewed (11):** `work-p6-c1-checker-path-audit-s24` → #4 CR; `…-fix-s24` → #5 CR + #6 CR;
`…-fix2-s24` → #7 A + #8 CR; `work-p6-c1-current-checker-state-verify-s24` → #9 A;
`work-p6-c1-readme-zero-link-proof-s24` → #10 A; `work-p6-c1-exec-plan-link-audit-s24` → #11 A;
`work-p6-c1-exec-plan-link-audit-s25` → #14 CR; `work-p6-c1-exec-plan-draft-verify-s24` → #12 CR;
`work-p6-c1-path-check-s26` → #15 A; `work-p6-c1-baseline-s26` → #16 CR;
`work-p6-c1-baseline-counts-s26` → #17 CR. Plus the plan-draft target of #13 and the inventory
target of #2 (`work-phase6-c1-readme-ref-inventory-s23`).

**Unreviewed at cutoff (rest of the 33):** `work-p6-c1-approval-status-s26` (14:19:54),
`work-p6-c1-baseline-fix-s26` (14:42:33), `work-p6-c1-baseline-verify-s26`,
`work-p6-c1-checker-facts-s26`, `work-p6-c1-checker-issue-list-s24`,
`work-p6-c1-checker-path-audit-fix3-s24` (11:44:13 — the CR-chain successor),
`work-p6-c1-current-checker-state-s24`, `work-p6-c1-exec-plan-draft-verify-fix-s24`,
`work-p6-c1-exec-plan-link-audit-fix-s25` (13:11:22) and `…-fix2-s25` (13:21:15 — the two
s25-CR responses), `work-p6-c1-fail-breakdown-s26`, `work-p6-c1-files-s26`,
`work-p6-c1-fix3-verify-s24`, `work-p6-c1-gate-facts-s26`, `work-p6-c1-link-audit-s26`,
`work-p6-c1-link-audit-verify-s26`, `work-p6-c1-link-fail-list-s26`,
`work-p6-c1-verdict-conflict-s24`, `work-phase6-c1-readme-ref-inventory-fix-s24` and
`…-fix2-s24`, `work-p6-c1-census-check-s26` (itself BLOCKED-with-result: source file absent,
`status.md:1493` — this report satisfies it).

## 3. Gate and execution-state facts (context for the verdicts)

- Chunk scope (`plans/phase6-execution-plan.md:80–85`): move the four tracked `docs/history/`
  legacy docs (`IMPLEMENTATION_PLAN.md` ≤2, `MVP_PLAN.md` 3, `mepio-complete-plan.md` **11**,
  `progress-checklist.md` **10** external refs) into `docs/history/legacy-plans/`; create
  `docs/README.md`. Gate (`:132`, `:136`): strict checker **`missing=0`**.
- Naming conflict stands: plan spells `mepio-complete-plan.md` twice (`:59`, `:82`); the live
  tracked file is `memdio-complete-plan.md` (`ls docs/history/` at cutoff).
- **Nothing executed:** `docs/README.md` absent; `docs/history/legacy-plans/` absent; the four
  sources unchanged in place (independently confirmed by the APPROVED path-check #15: 4 sources
  present, all 4 destinations absent).
- Shared strict link gate **red**: `890 links, OK=531 WARN=0 FAIL=359, exit 2` — re-verified
  twice in the C1 record (`status.md:1370`, 13:40Z; breakdown `101 live + 258 snapshot, 0
  outside`, `status.md:1383`, 13:47Z; re-run again inside review #17's Verified section). C1's
  `missing=0` gate cannot pass on the live tree without a green-or-rescoped strict gate.

## 4. Census bottom line

**17 Phase-6-C1 reviews at cutoff: 6 APPROVED, 11 CHANGES_REQUESTED, latest verdict
CHANGES_REQUESTED (14:49:03Z, 2 documentation-level RCs).** The five s24 approvals remain scoped
(checklist-as-spec, checker-audit fix2 — itself superseded by its 09:28:53 recheck CR, two
verification notes, s24 link audit — superseded by the 13:15:31 s25 CR); the single s26 approval
is the path-check fact report (14:30:41Z). Both fix documents answering the live CR queue
(baseline-fix, link-audit fix/fix2, checker fix3, exec-plan draft-verify-fix) are unreviewed.
Execution remains blocked on the red shared gate plus the unresolved `mepio`/`memdio` naming
amendment; no chunk-level approval exists. Counts are capture-bound — the tree shifts under
concurrent authoring; nothing was inferred as a verdict.

## 5. Read-only compliance

Commands: `date`, `git rev-parse`, `stat`, `grep`, `find -newermt`, `sed`, `awk`, `ls`, `wc`.
Only this file written; no edits elsewhere, no Git mutation, no checker run, no benchmark, no
network.
