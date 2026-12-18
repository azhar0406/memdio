# P5-C15-EVIDENCE-VERIFY-CB-S26 — c15 evidence identity + INDEX row 15, live (10th pass)

**Capture cutoff: 2026-12-17 19:18:21Z** (identity at 19:18:21Z — tenth byte-identical read today; new CR bodies
read immediately after). Read-only: only this file written; no source/plan/evidence edit, no Git mutation, no
benchmark, no re-run of the recorded pair. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Identity — all three requested facts VERIFIED

`phase5-results/c15-parity-doc-set-equality.txt` at 19:18:21Z: **2,342 B** (`stat -c %s`) · **41 L** (`wc -l` =
`awk END{NR}` = 41, fully terminated) · SHA-256 **`5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`**
· tracked (`git ls-files` → 1 path) · `git status --porcelain` empty · `git show HEAD:<path> | sha256sum` = **same
sha** → byte-identical to HEAD · mtime **2026-12-16 18:45:20Z**, frozen since capture. Exit records re-checked:
`:33` `SET EQUALITY: PASS`, `:34` `Exit code 1: 0`, `:38` `Exit code 2: 1 (grep no-match, expected for
forbidden-wording gate)`, `:40` `Verdict: PASS …`.

## 2. INDEX row 15 — STILL stale at 19:18:21Z, now with a review-chore note

`INDEX:25` verbatim: `| 15 | Docs/test filename set equality | c15-parity-doc-set-equality.txt | **PRESENT,
INCOMPLETE HEADER** | Untracked; verify it includes both-direction comm output and forbidden-wording grep.
Missi…` — "INCOMPLETE HEADER" and "Untracked" remain **both false live** (fourth documented capture of this row:
18:26Z, 18:46Z, 19:01Z, now). The fix is queued as work: `review-work-p5-index-c15-row-s26.md` landed at
**19:16:35Z as CHANGES_REQUESTED** — not against the artifact, but against the *row-fix report*, which underlists
the plan-S3 contract: `plans/phase5-ci-evidence-plan.md:73–75` requires **four** header items (exact command +
tool version + host OS + UTC timestamp) and the report listed only three; the reviewer still confirms "the header
is complete" and "the INDEX's specific tool/host/UTC complaint is false".

## 3. Review state — moved twice since the BV capture

20 C15-scoped reviews: **8 APPROVED / 12 CHANGES_REQUESTED** (was 8/10 at 19:01Z). New since then:
**19:12:57 CR `c15-final-approval`** — its one required change is a wording precision fix in that report
(`PARITY.md` lists **six** test filenames overall, **four** parity-glob; rename `in_doc_not_doc` →
`in_doc_not_live`) — and **19:16:35 CR `index-c15-row`** (above). Both explicitly preserve the green
conclusions; neither touches the artifact. Census 19:18:09→cutoff: quiet. The strictly-artifact approvals stand:
18:02:20 lines · 18:37:44 set-check · 18:44:59 ev-c15-identity.

## 4. Verdict

**At 19:18:21Z the artifact verifies exactly as requested for the tenth time — 2,342 B, 41 terminated lines,
`5d62a968…f3df`, tracked, clean, HEAD-identical, PASS-marked with the inverted-grep rationale line intact — and
`INDEX:25` is still the artifact's only false description.** The two 19:12–19:16Z CHANGES_REQUESTED verdicts
concern the *fix-report wording* (count precision, the four-item plan-S3 contract), not the evidence: C15's
green position is unchanged and now has an explicitly APPROVED-then-CR'd path to fixing its INDEX row. Caveat
unchanged: recorded local verdict at capture; the python/grep pair was not re-executed (read-only task).
