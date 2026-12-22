# WORK — verification of `plans/work-p6-c3-census-s26.md` (s26)

**Task:** verify the claims in `plans/work-p6-c3-census-s26.md` (P6-C3 top-level plans / archive-pairing
recount) against live files and the cited sources.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no file moved or renamed; no Git-mutating command; no benchmark, test or build.

**Capture:** 2026-12-17T13:24:08Z UTC (recount at 13:24:19Z) · repo `/home/node/work/memdio` ·
branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) — HEAD and
branch match the census report and the s25 capture (`work-p6-c3-archive-pairing-s25.md:5`).

## Verdict

**Substance verified; two citation defects found.** The census is an honest, internally consistent,
time-scoped reading of the preserved algorithm; all durable facts reproduce. Two parenthetical
source citations to `plans/review-work-p6-c3-archive-pairing-s25.md` point to the wrong line and
should be corrected (details in §2). No source file was changed by this verification.

## 1. Claims that VERIFY against live files

- **Method / algorithm:** `plans/work-p6-c3-census-script-s24.md:36–43` defines exactly the 12-name
  `LIVE_SET` reproduced in the report; `:88` defines the substring-core predicate
  (`core == w_core or core in w_core or w_core in core`). The reported method (`os.listdir`,
  `Path.glob('*.md')`, `git ls-files plans/`, `git rev-parse`, `date -u`) is the script's.
- **All 12 `LIVE_SET` files present** at top level (verified by `LIVE_SET & all_md` = 12, missing = 0),
  including `phase6-c3-prep-s23.md`, `phase6-c2-rulings-brief.md`, `phase-plan.md`, `phase-plan-r5.md`.
- **Tracked totals stable:** `git ls-files plans/` = **903** today, matching both the report and s25
  (`work-p6-c3-archive-pairing-s25.md:20`); tracked top-level leaves = **901** and tracked candidates
  = **889**, unchanged. Hence "the tracked figure is identical to s25" holds.
- **Collision check:** `plans/archive/` still contains exactly one entry,
  `CONSOLIDATION-SUMMARY.md`; that basename is not a top-level `.md`, so candidate ∩ archive = **0**.
- **Historical lead set:** all nine files from `work-p6-c3-archive-pairing-audit-s24.md:29–39` are
  present (9/9). `release-cut-workflow.md` retains its C7 Dependency Hold
  (`work-p6-c3-archive-pairing-audit-s24.md:38`; reaffirmed in
  `review-work-p6-c3-archive-pairing-s25.md:9`).
- **Protected controls:** `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`,
  `phase6-user-gated-items.md` are still mechanically in the candidate set and on the strict hold
  list (`work-p6-c3-archive-pairing-s25.md:93–96`;
  `work-p6-c3-prep-final-recheck-fix3-s24.md:335–340`). Selection is not approval, as stated.
- **Self-reference:** `plans/work-p6-c3-census-s26.md` exists, is untracked, and has no paired core —
  exactly the +1 untracked `work-*` candidate / +1 orphan work the report predicts.
- **Disposition:** C3 remains BLOCKED pending a signed per-file candidate artifact and formal
  execution authorization (`phase6-c3-prep-fix-s24.md:475–481`: "Until then C3 is blocked"). The
  report performed no moves — confirmed by zero renames and `git diff --name-only` = `status.md` only.
- **Git state:** the only tracked modification is the pre-existing `M status.md`; no other tracked
  file changed.
- **Internal arithmetic of the captured table:** `1,086 = 1,098 − 12`; `889 + 197 = 1,086`; deltas
  `1,100 − 916 = 1,098 − 914 = 1,086 − 902 = 184`; `404 − 356 = 48`; `535 − 402 = 133`;
  `225 − 183 = 42`; `177 − 172 = 5`; `312 − 222 = 90`. The implied 2 non-Markdown top-level entries
  (`1,100 − 1,098`) match the live hidden `archive/` + `.tmp-d10-plans-state.json`. All consistent.
- **s25 baseline figures** cited in the delta table match `work-p6-c3-archive-pairing-s25.md:16–29`
  (pre-write 914/912/903/900/889/11/0/182/172/222/356/402) and `:109–119` (post-write
  916/914/902/889/13/0/183/172/222).

## 2. Defects found

Two parenthetical citation line numbers to the *same* review file are wrong; the substance they
introduce is correct, so these are citation defects, not factual ones:

1. **§1 "Scope caveats (per `plans/review-work-p6-c3-archive-pairing-s25.md:10–12`)"** — those caveats
   are in **item 2 at line 8** (mechanical superset, recursive `git ls-files`, not-in-index ≠
   ignored, no Git exit-code check, zero collision ≠ authorization, net change ≠ proven additions)
   and the temporal bound in **item 5 at line 11**. Lines 10–12 are item 4 (protected controls),
   item 5, and a blank line. Should read roughly `:8,11`.
2. **§3 "`plans/review-work-p6-c3-archive-pairing-s25.md:10` records that this containment heuristic is
   a rejected stand-in…"** — that statement is in **item 1 at line 7** ("substring matches are not the
   fix3 exact-prefix pairing … Do not mandate the rejected heuristic … or call its 182 distinct
   matched review cores 'paired cores' without qualification"). Line 10 is unrelated (protected
   controls). Should read `:7`.

Both defects are in the census report's citations only; the review's actual text fully supports the
report's claims. This verification did **not** edit the census report (read-only task).

## 3. Time-scoped figures — not reproducible later, and not expected to be

The report's primary (13:18:04Z) and drift-sample (13:18:31Z, 13:19:25Z) counts are snapshots. A
fresh recount using the identical algorithm at 13:24:19Z yields **1,123 entries / 1,121 `.md` leaves
(901 tracked, 220 untracked) / 1,109 candidates (889 tracked, 220 untracked) / 0 collisions / 408
`review-*` / 554 `work-*` / 229 substring paired cores / 177 orphan reviews / 327 orphan works**,
with all 12 `LIVE_SET` files present. This is higher in every untracked dimension and identical in
every tracked dimension — precisely the drift pattern the report documents. These later numbers do
**not** refute the earlier snapshots; they confirm the report's own "counts are time-scoped and the
capture is non-atomic" caveat. The 13:18:31Z and 13:19:25Z sample values cannot be re-derived from
live files (the tree has moved on); their arithmetic is self-consistent (e.g. `1,093 = 1,105 − 12`,
`889 + 204 = 1,093`). Also consistent: the report's "strict equality would yield a smaller paired
set" — exact stem matching now gives **132** pairs versus **229** substring paired cores.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p6-c3-census-verify-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
