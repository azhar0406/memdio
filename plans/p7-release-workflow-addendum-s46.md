# P7 addendum — release-cut workflow superseded by current state (s46)

**Task:** close the P7 sibling-review gap for C7 gate 4 without editing P7 itself. Reviewer
`116082cb` (`plans/review-c7-g4-p7-p8-p11-siblings-s46.md:12`) verdicts P7
`plans/release-cut-workflow.md` **NOT CONFIRMED** for current gate-4 use; the stale lines are
reconciled here instead, as a dated addendum.
**Mode:** this file is the only file created. `plans/release-cut-workflow.md` and every other repo
file are preserved unmodified (no edit/commit/push/tag/deletion; no U-item run).
**Measured 2026-12-21T06:51:56Z** · branch `phase6-archive` · HEAD `27f04b5`.

## (a) Status of P7

`plans/release-cut-workflow.md` is preserved as a **dated, superseded early proposal**. Its
candidate/tag commands must **NOT be executed as current**: the Phase-1 release cut it proposed was
already executed (`v0.2.0` exists — see (b)), and its branch baseline predates Phase 4–7 work.
Use this addendum plus `plans/release-readiness-s42.md` §5 for current release ordering.

## (b) Current facts (measured read-only; P7's stale lines corrected)

- Git state (UTC 06:51:56Z): HEAD `27f04b5 docs(c7): gate-3 approval reconciliation + gate-4
  P-input re-verification, reviews approved (s44)`; `ahead 1` of `origin/phase6-archive` =
  `48c3ee3`; annotated tag **`v0.2.0` exists locally and on origin**
  (`git ls-remote origin refs/tags/v0.2.0` → `2e64101f8aee52457fc71c81962aa1258fa443c4 refs/tags/v0.2.0`,
  rc 0). P7 lines 9–14 (baselines `c1c4848`/`62096dd`/`6f7ba48`, "phase0-ci-verify currently
  checked out") are historical; P7 line 55's "Proposed annotated repository tag is `v0.2.0`" and
  the line-67 open-items sentence are **no longer proposals** — `phase-plan-r5.md:6` records the
  release cut DONE and PUSHED (`v0.2.0`).
- Phase approval: `decisions.md:63` — "Phases 1-6 — APPROVED by USER as written in
  `plans/phase-plan-r4.md`" (INFERRED markers retained where marked). P7 line 3's "later-phase
  plan still unapproved" framing is superseded (also per `plans/phase-plan-r4.md:12` /
  `r5:15` s44 status correction).
- E5/E6: P7 lines 18–20 awaited the D-001 ruling and require exit 0 + `gate.passed=true`.
  Current contract: **D-001 CLOSED by USER: ACCEPTED** (`decisions.md:59`); E6 COMPLETE, 4/4 runs
  independently ACCEPTED under the ratified **E3=B contract** (`phase-plan-r5.md:5`, D-007) — a
  two-level acceptance in which the **raw exit 1 of the unfixed checker is preserved** while the
  accepted-contract evaluation is recorded separately. Exit-0-everywhere is therefore **not** the
  current acceptance test.

## (c) User-only gates — this file authorizes nothing

No release action is authorized by this addendum. Still user-only per `NEEDS_USER.md` and
`plans/phase6-user-gated-items.md`: **U1** push, **U2** merge to `main`, **U3** annotated tag,
**U4** GitHub Release, **U5** PyPI, **U6** secret scrub, **U7** mac-rerun-record intent,
**U8** authorized commit scope, **U9** deletions (default archive), **U10** lifecycle cleanup.

## (d) Verification log (all read-only, 2026-12-21T06:51:56Z)

| Check | Command | Result / rc |
|---|---|---|
| UTC | `date -u +%FT%TZ` | `2026-12-21T06:51:56Z` / 0 |
| Branch | `git branch --show-current` | `phase6-archive` / 0 |
| HEAD | `git --no-pager log --format="%h %s" -n1 HEAD` | `27f04b5 …` / 0 |
| Ahead | `git status -sb` | `ahead 1`; origin tip `48c3ee3` / 0 |
| Tag | `git tag -l v0.2.0`; `git ls-remote origin refs/tags/v0.2.0` | tag exists, remote SHA `2e64101f…` / 0 |
| P7 untouched | `git status --short \| rg release-cut-workflow` | no entry / 1 (not modified) |
| Hygiene | `git --no-pager diff --check` | rc 0 |
