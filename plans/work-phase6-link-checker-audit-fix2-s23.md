# Work fix-2 report: Phase 6 link-checker audit S23

**Date:** 2026-12-17 UTC
**Task:** Address all required changes in `plans/review-phase6-link-checker-audit-fix-s23.md` by editing
`plans/phase6-link-checker-audit-s23.md` only (plus this report). No source edits, no Git-mutating
commands, no network calls, and no benchmarks were performed.

## Changes to `plans/phase6-link-checker-audit-s23.md`

1. **Strict gate now fails closed (§7).** Replaced the block that saved `strict_rc` and then could
   exit 0 on `grep -c` success with a standalone shell script defining `run_strict_gate`:
   - Redirects checker output to a fresh temp file, captures the real return code, prints the
     output, and prints both `strict exit=$rc` and `finding count=$findings`.
   - Computes the finding count with `grep -c '^  /' "$out" || true` so a clean tree (grep exit 1)
     cannot invert the result and no status is lost.
   - Returns any nonzero checker exit (2 broken/warn under `--strict`, 3 invocation error), and
     additionally rejects an exit-0 result unless the summary matches `^OK=[0-9]+  WARN=0  FAIL=0$`
     and the finding count is 0.
   - The top-level block exits with the captured gate status, so failure can never be masked by the
     last `grep`/`echo`.

2. **Verified gate cases (§7).** Ran the `run_strict_gate` function against offline probes outside
   the repository with the shipped checker:
   - clean (`OK=1 WARN=0 FAIL=0`, 0 finding lines) → gate rc 0;
   - broken link (`FAIL=1`, 1 finding line) → gate rc 2;
   - warning-only link under `--strict` (`WARN=1`, 1 finding line) → gate rc 2 (and noted that
     non-strict would return 0, so the gate must keep `--strict`);
   - missing root or non-directory root (invocation error, no JSON, usage message) → gate rc 3.
   Both warning and broken finding lines start with two spaces and `/`, so the count covers both.

3. **Identity diagnostic hardened and kept separate (§7).** Replaced `|| true` on the checker call
   and the fixed `/tmp/opencode/links-now.json` path with:
   - unique `mktemp` files for both JSON and output; the JSON placeholder is deleted before the run
     so a stale report can never be parsed;
   - captured `diag_rc`, printed output, and an explicit assertion that the checker returned the
     currently expected strict result (exit 2 on the blocked tree; comment states to update only
     after a verified clean run), plus a check that the JSON file was created and is non-empty;
   - JSON parsing only after those checks, asserting `broken`/`warnings` arrays and that their
     lengths match `fail`/`warn`;
   - identity comparison now uses `(path, line, kind, target)` for both `broken` and `warnings`,
     printing distinct/total counts and each identity;
   - text keeps the diagnostic explicitly separate from, and not a substitute for, the strict gate.

4. **Reconciled the skip proposal with exception requirements (§6).** Removed the broad
   `SKIP_TARGET_DIRS`/`is_skip_target` implementation snippet. The document now labels the
   directory-prefix skip concept as **rejected/illustrative only and unsafe** because it would
   exempt new typos/regressions and conflicts with identity-scoped controls. Section 6.1 states the
   unapproved required shape of any future exception: an explicit named owner authorization, scope
   limited to exactly the 85 known `(path, line, kind, target)` identities, a preserved visible
   missing-finding inventory (`skipped[]` with path/line/kind/target), and tests for known links,
   new typos under `.cao-tasks`, existing targets, path boundaries (`plans/.cao-tasks`, `..`), and
   strict-mode clean/warning-only behavior. The existing absolute strict gate remains in force and
   blocked at `FAIL=86`; no exception or checker code is approved or changed.

5. **Corrected baseline arithmetic and recovery wording (§4.1, §5).**
   - `:173` arithmetic corrected to: 18 fewer links and **99 fewer OK** (231 → 132) / **81 more
     FAIL** (5 → 86).
   - §4.1 recovery conclusion restricted to this checkout/index and explicitly checked sources; it
     no longer says artifacts "cannot be restored from this repository". It states the absence
     finding does not rule out backups, other clones, Mac/Agent37 hosts, or reachable/unreachable
     Git refs, and keeps recovery/repointing conditional on locating a source and verifying content
     identity. The §4 classification row and §5 stale-baseline note are consistent with this.
   - Also retained the previously corrected current scan line (`Scanned 390 Markdown files, 218
     relative link(s). OK=132 WARN=0 FAIL=86`, exit 2).

## Validation performed

- Extracted all 4 fenced bash blocks from `plans/phase6-link-checker-audit-s23.md` and ran
  `bash -n` on each; all passed.
- The strict-gate probe and diagnostic test were executed offline with synthetic trees; gate
  results matched the documented clean/broken/warn/invocation-error cases, and the diagnostic ran
  against the current tree (`OK=132 WARN=0 FAIL=86`, exit 2, fresh JSON parsed with kinds and
  warning array).
- Checked the revised document for stale phrasing: no `cannot be restored from this repository`,
  no `81 fewer OK`, no `SKIP=` claims, no broad directory-skip code. The only remaining
  `is_skip_target` mention is the explicit rejected/unsafe description.
- Only `plans/phase6-link-checker-audit-s23.md` was edited in the repo; no source files, Git state,
  evidence files, or other plans were changed by this task.
