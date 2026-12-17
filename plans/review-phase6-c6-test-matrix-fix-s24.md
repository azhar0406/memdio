# Review — Phase 6 C6 test-matrix fix (s24)

**Verdict: APPROVED.** Dev dab7d744's `plans/work-phase6-c6-test-matrix-fix-s24.md` addresses all
four required changes of `plans/review-phase6-c6-test-matrix-s24.md`, and the honest NOT PASS /
C6-BLOCKED disposition is correct (Patch A is unapplied; `is_skipped_target` is absent from the
checker — grep = 0).

## Required change 1 — skip semantics and diagnostics (§1, §3.2)

- **Omitted-not-WARN:** the fix states Patch A `continue`s before `total_targets += 1`, producing no
  Finding/warnings entry, no JSON entry, and no strict-exit-2 contribution; S23's C2 `WARN=1`/exit-2
  expectation and the §3.5 "skipped (warn)" comment are both confirmed present in S23 (lines 37,
  119, 128) and correctly rejected.
- **`is_skipped_target` scope:** only `.cao-tasks` segments; legacy-plans keeps its WARN path via
  `is_warn_dir` / `WARN_DIR_SEGMENTS = ("docs","history","legacy-plans")` (checker L33, L173–178
  verified). The fix's §1.2 distinction matches the code.
- **§3.2 diagnostic repaired:** S23 passed the *source* file `plans/e6-verify-completion.md` to the
  helper (S23 L73 verified) while expecting `.cao-tasks` → True; the fix passes resolved targets
  with an absolute resolved root and five cases (root-level True, post-C3 nested True, legacy False,
  ordinary False, outside-root False via the `ValueError` guard). Segment-membership rationale for
  move-survival (review item 1's nested-shape requirement) is stated and covered by T3/T4.

## Required change 2 — counts and output (§1 frozen table, §3.1, §3.3)

- **133 not 218:** the frozen table reproduces the prep's arithmetic (218 − 85 = 133; 86 = 85 + 1
  typo) with scanned-file count held constant, matching `phase6-c6-checker-fix-prep-s23.md` L22–26
  and the link-baseline capture (218 targets, OK=132/FAIL=86, drift documented).
- **`render_human` output:** the fix correctly states the function prints
  `Scanned N Markdown files, M relative link(s).` + `OK=… WARN=… FAIL=…` and conditional
  `BROKEN:`/`WARN:` sections — no literal `total_targets` field and no `EXIT=` line (checker
  L229–242 verified verbatim). S23's `grep 'total_targets'` and 324/325 scanned-count assertions are
  rejected in favour of "equals the frozen pre-patch value; drifts with the live tree".
- **Skipped identities:** §3.1 requires the exact 85 `(path,line,target)` tuples as the
  pre/post-patch JSON difference, not the bare delta — matching the review's requirement.

## Required change 3 — real test mapping + Patch-A regressions (§2, §4)

- All 15 named existing tests verified present in `tests/test_check_relative_links.py` (25 total,
  `25 passed` reproduced live); the source-side vs target-side skip distinction is called out
  (`test_skipped_directories_are_not_scanned` kept distinct from T1–T4).
- T1–T9 are named, isolated, with exact assertions (total_targets/findings/JSON exclusions,
  outside-root False, legacy WARN + strict unchanged, ordinary missing still FAIL, post-C3 nested
  shape). None exists today — confirmed (all nine absent) — and the fix says so.
- `test_json_output` extension and the "26+ passed (25 + ≥9)" target are stated.

## Required change 4 — isolation and removal of unrelated cases (§3, §5, §6)

- Tmp-path fixtures replace the full-repo C1/C3 negative controls; the typo repair is attributed to
  **C3 (Patch B)** at `plans/phase3-linux-targets.md:320` (verified: the `phase3-wheel极matrix.md`
  typo is on that line), not "until CI creates" an artifact.
- All cargo fmt/clippy/test/machete/deny cases and the erroneous `cargo check_relative_links.py`
  command are removed (S23 lines 27, 41, 99–107, 139 verified as the removed content).
- CLI diagnostics re-verified live: nonexistent root → exit 3 with
  `check_relative_links.py: error: root is not a directory: /nonexistent` (parser.error at L253);
  bare `--json` → exit 3 `argument --json: expected one argument`. The fix's §3.4 matches.
- §5/§6 keep the matrix a **specification**: verdict NOT PASS, C6 BLOCKED until Patch A lands,
  T1–T9 exist and pass, frozen-tree scan is clean, and Patch B is independently verified.

## Notes (non-blocking)

- The fix's §3.5 simulation run on the *current* (unpatched) checker shows `total_targets=2,
  fail=2` because `.cao-tasks/gone.md` is still counted — consistent with "Patch A unapplied"; the
  stated post-patch expectation (`total_targets==1, fail==1`) is what T9 will assert.
- The fix cites the review's own live-baseline numbers (436 targets, FAIL=172) correctly as drift.

*Read-only review; no checker/test edits, no Git mutations; one pytest run (25 passed) and CLI
probes only.*
