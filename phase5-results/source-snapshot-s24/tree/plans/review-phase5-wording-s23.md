# Phase 5 wording audit review — s23

**Verdict: APPROVED**

The audit `plans/work-p5-wording-audit-s23.md` is accurate against the files on disk
today, and its claim fixes are all needed. It is a sound basis for editing
`phase5-report.md`, `phase5-results/INDEX.md`, `plans/phase5-exit-criteria.md` and
`plans/phase5-ci-evidence-plan.md`. No blocker. A few small corrections below should be
applied while making the edits.

## Independently verified claims (all confirmed)

- `phase5-report.md:26,31` present local script steps as acceptance evidence. The plan
  (`plans/phase5-exit-criteria.md`) makes `phase5-results/` files the record; the console
  transcript is not retained evidence, and criteria 12/13/14/16 were outside the 11-step run.
- `phase5-report.md:32` calls criterion 12 "CI-only". Verified: exit-criteria line 16 marks it
  **Local-only**, and `.github/workflows/rust.yml` has no clippy/machete/deny job
  (`plans/phase5-ci-evidence-plan.md:35` says the same), so CI cannot prove it either.
- `phase5-report.md:34` cites `.cao-tasks/20261212-phase5/c14-report.md`; that path does not
  exist (`ls` -> No such file or directory). The real evidence
  `phase5-results/c14-phase4-schema-fixture.json` exists and records `has_aggregate_subcommand:
  false`, the ten documented CLI flags and four fixtures.
- `phase5-report.md:42` "only non-local criteria 12/13 unproven" is a review result, not an
  exit-criteria pass; c2-macos, c4-c7, c13, c16 are still absent and c12 is not green.
- `phase5-results/INDEX.md` is stale: c1/c3/c8 are PRESENT on disk but the table (lines 11-13,
  18) and the summary (line 30 "Entirely missing (6)") do not match. Every missing/redo claim
  cited by the audit was checked against the files: c9 now carries the exact inverted grep on
  the verbatim scope with header and exit 0; c10 and c15 have command/version/host/UTC
  headers (c15 shows both-direction set equality and the forbidden-wording grep).
- `plans/phase5-ci-evidence-plan.md` stale items are real: it says 90-day retention while
  `.github/workflows/parity.yml:124,134` uses `retention-days: 7`; it presents parity.yml as
  not existing yet.

## Corrections to the audit before applying

1. **Criterion-8 isolation wording (audit headline 7 and its edit to exit-criteria line 12)
   is based on a stale premise.** `tests/_parity_native.py:118-135` now searches **only**
   `sys.path` of the active interpreter and deliberately excludes fixed `.venv` paths and
   `target/wheels`. A plain scratch venv therefore no longer sees the repo wheel, so the
   proposed "isolated checkout with no `.venv`/`target/wheels`" requirement describes a
   problem that the current locator already solves. The useful part of the edit stands:
   record that the red leg must run under an interpreter whose `sys.path` lacks the wheel,
   require a nonzero exit, and retain the failure output next to the c3 run. Do not add the
   obsolete isolation clause verbatim.
2. **INDEX line 32 / c11:** the c11 file on disk is header-complete and exit 0, so "present
   but needs redo/header" does not apply to c11; the audit's own per-line note (line 21: keep
   the c4 pointer pending) is the accurate one. Use that in the summary.
3. **INDEX line 18 (c8):** c8 is PRESENT; keep "verify native-import failure & nonzero exit"
   as a content check (the retained log records exit 1 with 3 passed / 8 errors), not as
   "partial".

## Wording target (concise)

- `phase5-report.md`: qualify lines 26/31 as local transcript evidence; fix line 32 to
  "Local-only, NOT PROVEN on this host (clippy/machete/deny not installed; rust.yml has no
  lint job)"; replace line 34's dead path with the c14 JSON; rewrite line 42 to separate
  review approval from exit status.
- `phase5-results/INDEX.md`: refresh lines 3, 5, 11-26 and the summary block 30-34 from the
  files on disk; mark c1/c3/c8/c9/c10/c11/c14/c15 PRESENT (c9/c10/c11/c15 acceptance-grade),
  c2 PARTIAL, c12 NOT GREEN, c4-c7/c13/c16 MISSING.

Read-only review: no claim file was modified.
