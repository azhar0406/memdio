# Work report — Phase 6 link-baseline fix-2 (session 23)

**Task:** `PHASE6-LINK-BASELINE-FIX-2` — address all required changes in
`plans/review-phase6-link-baseline-fix-s23.md` by editing `plans/phase6-link-baseline-s23.md`
only, and write this report.
**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.
**Files changed:** `plans/phase6-link-baseline-s23.md` (edited) and this report (new). No source
file, checker, move, or Git-mutating command was performed.

## Required changes addressed

1. **Exclusion is an unapproved policy exception, gate remains blocked.**
   - `plans/phase6-link-baseline-s23.md` header status, §1 category rows, §1.1, §7 and §10 now state
     that removing missing-target findings changes the gate meaning (zero-broken vs
     zero-unexempted). It requires an explicit named owner decision and an independent
     omitted-findings inventory. Until then the absolute zero-broken gate remains **blocked** at
     `OK=132 WARN=0 FAIL=86`, exit 2.
   - §10 explicitly states the prior claim in `plans/work-phase6-link-baseline-fix-s23.md:75–77`
     that both blockers were fully resolved is incorrect; that old report was not edited (out of
     the allowed edit scope).
2. **Exception bounded to approved identities and anchored root.**
   - The segment-anywhere rule is marked **withdrawn/rejected** in §1.1 and §7.
   - Any later authorized exception must use exact approved identities
     `(source path, line, kind, target)` including approved pre/post-move mapping, anchor targets to
     `<repo-root>/.cao-tasks/20261205-phase0-resume/...`, keep new/altered/lookalike/nested/
     outside-root/`..`/symlink links failing, and report omissions independently. Existing targets
     stay `OK`; simulated exclusion is not counted as repair.
   - §8 negative-control matrix includes all requested cases.
3. **Fail-closed verification and corrected claims/paths.**
   - §8 replaces the old shell block with an executable script that captures and asserts strict exit
     codes (`before`: rc 2; `after`: rc 0), compares the 86-finding **identity multiset** against
     plan §2–§4 tables before execution and approved `exemptions[]` inventory after any authorized
     exception, checks typos with fail-closed `if grep`, and derives the repoint path from the actual
     approved post-move location (`APPROVED_E6_PATH` / `APPROVED_LINUX_PATH`) rather than assuming
     `plans/` or `plans/archive/`. It checks the frozen artifact SHA-256 and occurrence count.
   - §4 qualifies the two repoints as candidate/pending approval, records actual file size/hash/
     provenance commit and content, and notes the vanished originals cannot be directly compared.
     §4.1 limits “no surviving copy” to working tree, index, and local ref history actually checked.
4. **Ownership and audit-trail reconciliation.**
   - §7 C5 row and sequencing mark manifest schema, summary location
     (`plans/archive/CONSOLIDATION-SUMMARY.md` vs `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`),
     C5 assignment, and contents of the untracked summary stub as **pending plan-owner
     reconciliation**.
   - `plans/reference-manifest.txt` remains free of classification rows, but must follow the full
     move schema (every actual move including C1/C2 as applicable, from an approved explicit move
     manifest, with actual dates, not C3-only/static `2026-12-16`). The untracked stub is not
     asserted to already contain C3 move rows.
   - Source-retirement vs identity-scoped checker-exception alternatives are explicitly alternatives
     requiring plan-owner selection and ownership before use.

## Verification performed (read-only)

- Extracted the §8 script from the edited plan to `/tmp/opencode/link_verify_extracted.sh`;
  `bash -n` passed.
- `MODE=before` run from repo root (2026-12-17): strict rc=2, 86 finding identities matched the
  plan §2–§4 tables, and all 12 controls passed:
  `clean`, `existing-target`, `new-typo-in-historical-tree`, `lookalike-dir`, `nested-copy`,
  `outside-root`, `dotdot-escape`, `symlink-escape`, `verification-still-fails`,
  `warning-only-strict`, `warning-only-nonstrict`, `invocation-error`.
- `MODE=after` dry check in `/tmp/opencode/link-after-test` (scratch copy; no repo files moved):
  strict rc=0, repoint derivation verified 2 links to
  `../../docs/releases/phase0/postfix-gate-a37-short.json`, all 12 controls passed.
- Independent read-only strict run during this task scanned 409 Markdown files (time-sensitive)
  with 218 targets, `OK=132 WARN=0 FAIL=86`, exit 2; review reported 399 files at its check time
  with the same finding identities.
- No doc moves, no destructive Git commands, no network. The shared worktree already has many
  pre-existing modified/untracked files; only the two files above were touched by this task.

## Status

Plan document updated for all four review required changes. **Not claiming zero-broken gate is
unblocked**; implementation/execution remains blocked pending plan-owner decisions and approvals.
