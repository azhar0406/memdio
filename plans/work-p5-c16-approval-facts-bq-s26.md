# P5-C16-APPROVAL-FACTS-BQ-S26 — C16 latest review verdicts + evidence state, live

**Capture cutoff: 2026-12-17 18:37:53Z** (evidence identity re-measured 18:37:37Z; identical to reads at
17:34:22 / 17:55:05 / 18:07:15 / 18:24:19). Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Evidence state (18:37:37Z)

`phase5-results/c16-divergence-review.md` — the sole C16 artifact in the evidence dir (`ls | grep -ci c16` = 1):
**15,496 B; `wc -l` 243 / `awk NR` 244** (one unterminated final line); SHA-256
`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; tracked; `git status --porcelain` empty;
mtime **04:28:24Z** — frozen since the s24 capture. Its known shape, re-confirmed in two quote-tasks today:
6 `### D…` headings, **no D1–D5 register, no overall verdict**; a D3/D4-**scoped** verdict exists at L238–240;
L242 opens D5 and the file dies mid-citation at L244 (last byte `[`, and the citation itself carries the
`memdia-rs` typo for `memdio-rs`).

## 2. Latest review verdicts (36 `review-*c16*` files: 14 APPROVED / 22 CHANGES_REQUESTED, 0 BLOCKED)

Tail chronology (UTC): 16:34:04 **AP** latest-state · 17:04:32 CR orig-check · 17:17:21 CR companion-shas
(four byte sizes K-rounded in that report — 2,918 vs live 2,966 etc.; the *hashes* it checked were right) ·
17:22:18 **AP** approval-status · 17:24:44 **AP** latest-facts · **17:53:17 APPROVED
`review-work-p5-c16-latest-check-s26.md` (2,437 B) — newest C16 verdict**. Census 18:37→cutoff: no new C16 review
(only `review-work-p5-c15-set-check-s26.md`). The chain docs carrying the pin are unchanged
(brief 26,766 B/12:58:16Z, fix 10,773 B/13:47:02Z, facts 16,827 B/13:57:20Z, companion-fix 45,572 B/11:38:43Z), and
the brief's five 13:33:58Z CR items never touched the truncated-file pin, which now has four independent
re-measurements plus two byte-exact quote extractions.

## 3. What the reviews cannot fix

* `decisions.md` — `grep -icE 'criterion.?16|divergent shipped'` = **0**. No C16 ruling, no exception id, nothing
  to point the register at. The criterion text itself demands "each deviation with `decisions.md` id" (`INDEX:26`).
* The INDEX still contradicts itself: `:26` = "**PENDING** … Manual review" vs `:50` "Entirely missing (5) … c16".
  Truth = *present-but-truncated*. One revision closes it.
* The completion route already exists and is reviewed: the truncation-companion chain
  (`phase5-c16-truncation-companion-draft-fix-s24.md`, 45,572 B, pins verified) awaits user input per its own
  framing — D5 content, register, overall verdict, and the A/B/C decision the brief offers.

## 4. Verdict

**C16's evidence is byte-frozen and every measurable fact about it is now quadruple-verified, yet the criterion is
no closer to green than at 17:00Z — the newest approvals (17:22:18 / 17:24:44 / 17:53:17Z) bind the *reports about*
C16, not C16 itself.** 14 APPROVED / 22 CR across 36 reviews is the highest review churn in the set and it has
converged on a single conclusion: C16 needs **human** input — the manual divergence review finished (or the
companion adopted), a `decisions.md` entry per deviation, and the INDEX row fixed. Machine re-verification has hit
its ceiling here; nothing further can be measured, only decided.
