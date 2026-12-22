# Review: C7 gate-4 P-input re-verification — s44

## Verdict: CHANGES_REQUESTED

The gate-4 conclusion is correct, but one remaining-action statement repeats a
false freshness claim and must be corrected. No other change is required.

Review UTC: 2026-12-21T05:47:24Z–05:48:05Z. HEAD:
`48c3ee38047c5e2830c54e513fdf9f8ee098e176`. Review was read-only except this
file; no U-item, commit, push, tag, or deletion was performed.

## RC1 — Remove the false “P12 content predates the release cut” claim

`plans/work-p6-c7-gate4-pinput-reverify-s44.md:30` says:

> P12: R8 (CHANGES_REQUESTED) is open and content predates the release cut

That contradicts the report's own correct commit correction at line 20 and the
repository chronology:

```text
git log --format='%h %cI %s' -- plans/evidence-index.md
-> only 753805d, 2026-12-12T14:12:10+05:30

git show -s --format='%cI' b2467ac
-> 2026-12-11T20:54:52+05:30
v0.2.0 tagger date -> 2026-12-11T20:55:03+05:30

git merge-base --is-ancestor b2467ac 753805d -> rc 0
git merge-base --is-ancestor 753805d b2467ac -> rc 1
```

Thus the actual P12 content commit **postdates** the v0.2.0 release cut. The
older `62096dd` commit (2026-12-11T16:30:14+05:30) touched only `.gitignore`, as
`git show --name-status 62096dd` confirms; it never touched P12.

Required correction: at line 30, remove “content predates the release cut.”
Retain the supported remaining action: R8 is CHANGES_REQUESTED/open and P12 has
not had a fresh R8-style integrity re-check at current HEAD `48c3ee3`; decide
whether regeneration plus that re-check is needed. Do not change the accurate
line-20 correction or the gate-4 UNCONFIRMED verdict.

## Independently verified acceptable findings

- `plans/release-cut-workflow.md` (P7), `plans/phase0-risk-register.md` (P8),
  `plans/stale-claims-inventory.md` (P11), and `plans/evidence-index.md` (P12)
  all exist and pass `git ls-files --error-unmatch` (rc 0 each).
- Reported sizes match `stat`: P7 13223 B, P8 26147 B, P11 19496 B, P12 84978 B.
- Last content commits match independent `git log`: P7 `8b052b2`; P8/P11/P12
  `753805d`. P12 history contains only `753805d`.
- `plans/phase6-c7-deferred-plan-fix5-s40.md:78` still says LANDED, REVIEW
  UNCONFIRMED. `plans/release-readiness-s42.md:41` agrees.
- `plans/work-phase6-execution-sequence-fix2-s24.md:347-349` identifies the four
  sibling inputs and says they are not landed/reviewed yet.
- `plans/review-r8-evidence-index.md:3` is CHANGES_REQUESTED. No later approval
  superseding it was found. The cited P7/P8/P11 reviews are presence, other-
  criterion, or cross-reference checks rather than gate-4 sibling approvals.
- Therefore **landed CONFIRMED / reviewed UNCONFIRMED / gate 4 UNCONFIRMED** is
  truthful and should remain unchanged.

The work report is 31 lines/3250 bytes and is the only new file attributable to
the developer. The phase-plan-r4/r5, status.md, and gate3 report entries are
concurrent-task edits expressly disclosed by the developer. `git diff --check
HEAD` returned rc 0 before this review file was written.

## r2 addendum — Verdict: APPROVED

RC1 is resolved. The r1 CHANGES_REQUESTED verdict and evidence above are retained
as history; this r2 approval supersedes only the open required change.

Re-review UTC: 2026-12-21T05:58:11Z. HEAD remained
`48c3ee38047c5e2830c54e513fdf9f8ee098e176`.

- Current report metadata: 31 lines, 3281 bytes, mtime
  2026-12-21T05:53:12.006335014Z.
- Mechanical comparison against the r1 wording found exactly one changed line
  pair, **line 30**; the other 30 lines are byte-identical. Reconstructing the r1
  line restored the exact original 3250-byte size, confirming that no other
  finding was altered. The false phrase “content predates the release cut” is
  absent (`predates_claim_remaining=False`).
- Chronology remains correct: `git log -- plans/evidence-index.md` shows only
  `753805d` at 2026-12-12T14:12:10+05:30; release target `b2467ac` is
  2026-12-11T20:54:52+05:30. `git merge-base --is-ancestor b2467ac 753805d`
  returned rc 0; the reverse returned rc 1. `git show --name-only 62096dd`
  returned only `.gitignore`.
- The replacement line now limits the remaining action to the open R8
  CHANGES_REQUESTED and absence of a fresh R8-style integrity re-check at HEAD
  `48c3ee3`, with regeneration plus re-check left as a decision. This is the RC1
  correction exactly.
- Per-input landed/review evidence and the **gate 4 UNCONFIRMED** conclusion are
  unchanged and remain consistent with fix5-s40:78, release-readiness-s42:41,
  execution-sequence sibling-input language, and `review-r8-evidence-index.md:3`.
- Independent `git diff --check` and `git diff --check HEAD` both returned
  **rc 0**. No commit/push or other repository edit was made; only this review
  addendum was appended.
