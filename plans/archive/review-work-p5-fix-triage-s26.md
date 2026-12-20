# REVIEW — work-p5-fix-triage-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Verified correct

- **Artifact sizes:** all 31 individually cited sizes reproduce exactly (e.g. open-review-census-s25 15,743 B; index-refresh-s25 9,055 B; evidence-tree-s25 5,570 B; c7-status-s25 1,155 B; c12-status-s25 11,286 B; c16-user-brief-status-s25 7,978 B).
- **`phase5-results/INDEX.md`:** 8,095 B, sha256 prefix `d4801f33c4d9` — matches.
- **C12 transcript:** `c12-rust-verification-loop.txt` 6,875 B, `743c2444edc7…` — matches.
- **BLOCKED review identity:** the single BLOCKED review is `review-p5-c11-test-evidence-s24`, and §7's statement that its subject was created later is consistent with its verdict text ("the requested ... does not exist").
- **The one closure:** `review-p5-c13-script-draft-fix-s23` is APPROVED and states it reviewed the updated draft, so treating `review-p5-c13-script-draft-s23` as closed is fair.
- **Time-scoping:** the report scopes all counts to 2026-12-17T13:48–14:05Z on a shared worktree.

## Required changes

1. **Reconcile the open-set counts (§5 vs §7 vs §6).** §0 and §5 state **71 open** (25 s25 + 46 older), but §7 is headed "Full open set (**67**)" and its older list names **41** bullets that expand to 46 CRs only via "(two CRs)/(four CRs)" parentheticals. Three figures for the same set (67 / 71 / 41 bullets) do not reconcile. Pick one canonical count, derive it from the census, and make §5, §6 and §7 agree.

2. **Fix the order numbering (§6).** §6 is titled "order 30+, **46 items**" and the closure arithmetic (§5) assumes 46 rows, but §6's table lists only **21** numbered rows (order 30–50). Orders also skip 1–3 and 29 (waves start at 4). Either enumerate all 46 older rows with contiguous order numbers or state explicitly that §6 is a representative sample and drop the "46 items" header.

## Minor (non-blocking)

- The census totals are point-in-time on a shared worktree: at my check there were 482 reviews / 291 CR / 34 no-verdict vs the report's 411 / 254 / 30 (and 255 P5-named vs 166). The drift is expected and already scoped, but the "Census result: 110 P5 CRs = 38 + 72" split should be marked as a capture-instant figure, not a stable one.
