# Review: Phase 6 link-checker audit fix-2 (session 23)

**Verdict: APPROVED**

Reviewed `plans/phase6-link-checker-audit-s23.md` (revision) and
`plans/work-phase6-link-checker-audit-fix2-s23.md` against every blocker in
`plans/review-phase6-link-checker-audit-fix-s23.md`. All four fenced bash blocks
were extracted and exercised read-only on 2026-12-17.

## Blocker 1 — strict gate must actually fail closed: RESOLVED

- `run_strict_gate` now redirects checker output to a fresh `mktemp` file, captures
  the real return code, prints the output, `strict exit=$rc` and `finding count`, and
  returns any nonzero checker exit. An exit-0 run is additionally rejected unless the
  summary matches `^OK=[0-9]+  WARN=0  FAIL=0$` and the finding count is 0. The
  top-level block exits with the captured gate status, so a trailing `grep`/`echo`
  cannot mask failure.
- The finding count uses `grep -c '^  /' "$out" || true`, so a clean tree (grep exit 1)
  no longer inverts the result.
- **Independently reproduced** the gate probes with the shipped checker: clean -> rc 0,
  broken -> rc 2, warning-only (strict) -> rc 2, non-directory root -> rc 3,
  missing root -> rc 3. All match the report.
- **Independently ran the gate on the live tree**: `strict exit=2`,
  `finding count=86`, `GATE FAILED: strict checker exit=2`, **process exit 2**.
  The current blocked tree cannot falsely pass.
- The identity diagnostic is separate from the gate: unique `mktemp` JSON/out paths,
  stale JSON deleted before the run, `diag_rc` asserted against the expected strict
  result, JSON existence/non-emptiness checked before parsing, `broken`/`warnings`
  arrays parsed and their lengths checked against `fail`/`warn`, and identities
  compared as `(path, line, kind, target)` for both arrays.

## Blocker 2 — code vs exception conditions: RESOLVED

- The broad `SKIP_TARGET_DIRS`/`is_skip_target` snippet is gone, labelled
  **rejected/illustrative only and unsafe** (§6). §6.1 states the required shape of any
  future exception: named-owner authorization, scope limited to exactly the 85 known
  `(path, line, kind, target)` identities (not a directory prefix), a preserved visible
  `skipped[]` inventory, and a test list (known links, a new typo under `.cao-tasks`,
  existing target, `plans/.cao-tasks`, `..` escape, strict clean/warning-only). The
  absolute strict gate stays in force at `FAIL=86`; no code or exception is approved.
- The skip policy therefore cannot hide a new missing link: any new identity keeps its
  FAIL meaning, and the inventory makes existing skips auditable.

## Blocker 3 — arithmetic and recovery overstatement: RESOLVED

- `:176` now reads 18 fewer links and **99 fewer OK** (231 -> 132) / **81 more FAIL**
  (5 -> 86) — the corrected arithmetic.
- §4.1 restricts the recovery conclusion to this checkout/index and explicitly checked
  sources, and states it does not rule out backups, other clones, Mac/Agent37 hosts, or
  reachable/unreachable git refs; recovery/repointing is conditional on locating a
  source and verifying content identity. The phrase "cannot be restored from this
  repository" is gone.

## Static checks

- `bash -n` on all four fenced blocks: exit 0 each.

## Note (non-blocking)

- The diagnostic pins `EXPECTED_DIAG_RC=2` with a comment to update it only after a
  verified clean run; on a clean tree it fails until updated. That is intentional
  fail-closed behaviour, not a defect, but the operator must remember the manual update.

Read-only review: only this file was written; no destructive git command was run.
